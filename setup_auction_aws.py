import csv, io, json, os, sys, time, zipfile

SHOP = os.path.expanduser('~/workspace/canvas_tales_shop')
CSV_PATH = os.path.expanduser('~/workspace/browser_downloads/sess-1270075579/browser-download-20261011T164248.614765851Z-0-hydrotwin-github_accessKeys.csv')

with open(CSV_PATH, newline='', encoding='utf-8-sig') as f:
    row = list(csv.reader(f))[1]
AK, SK = row[0].strip(), row[1].strip()

sys.path.insert(0, os.path.join(SHOP, 'venv', 'lib'))
import boto3
from botocore.exceptions import ClientError

sess = boto3.Session(aws_access_key_id=AK, aws_secret_access_key=SK, region_name='us-east-1')
ddb = sess.client('dynamodb')
iam = sess.client('iam')
lam = sess.client('lambda')
apigw = sess.client('apigatewayv2')
sts = sess.client('sts')
ACCOUNT = sts.get_caller_identity()['Account']
print('account:', ACCOUNT)

# --- SNS bid alerts (non-fatal: site works without it) ---
SNS_TOPIC_ARN = ''
try:
    sns = sess.client('sns')
    topic = sns.create_topic(Name='canvas-tales-bid-alerts')
    SNS_TOPIC_ARN = topic['TopicArn']
    sns.subscribe(TopicArn=SNS_TOPIC_ARN, Protocol='email',
                  Endpoint='123saurabhk@gmail.com')
    print('sns topic + email subscription created (confirmation email must be clicked):', SNS_TOPIC_ARN)
except ClientError as e:
    print('SNS SETUP FAILED:', e.response['Error']['Code'], '- bid alerts off; bids remain readable via GET /state')

TABLE = 'canvas-tales-auctions'
# --- DynamoDB ---
try:
    ddb.create_table(
        TableName=TABLE,
        AttributeDefinitions=[
            {'AttributeName': 'painting_id', 'AttributeType': 'S'},
            {'AttributeName': 'record_id', 'AttributeType': 'S'},
        ],
        KeySchema=[
            {'AttributeName': 'painting_id', 'KeyType': 'HASH'},
            {'AttributeName': 'record_id', 'KeyType': 'RANGE'},
        ],
        BillingMode='PAY_PER_REQUEST',
    )
    print('table creating...')
except ClientError as e:
    if e.response['Error']['Code'] != 'ResourceInUseException':
        raise
    print('table exists')
for _ in range(30):
    if ddb.describe_table(TableName=TABLE)['Table']['TableStatus'] == 'ACTIVE':
        break
    time.sleep(2)
print('table ACTIVE')

# --- IAM role ---
ROLE = 'canvas-tales-auction-lambda-role'
trust = json.dumps({'Version': '2012-10-17', 'Statement': [{
    'Effect': 'Allow',
    'Principal': {'Service': 'lambda.amazonaws.com'},
    'Action': 'sts:AssumeRole'}]})
try:
    iam.create_role(RoleName=ROLE, AssumeRolePolicyDocument=trust,
                    Description='Canvas Tales auction Lambda execution role')
    print('role created')
except ClientError as e:
    if e.response['Error']['Code'] != 'EntityAlreadyExists':
        raise
    print('role exists')
iam.attach_role_policy(RoleName=ROLE, PolicyArn='arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole')
table_arn = f'arn:aws:dynamodb:us-east-1:{ACCOUNT}:table/{TABLE}'
iam.put_role_policy(RoleName=ROLE, PolicyName='DynamoDBAuctions', PolicyDocument=json.dumps({
    'Version': '2012-10-17', 'Statement': [{
        'Effect': 'Allow',
        'Action': ['dynamodb:GetItem', 'dynamodb:PutItem', 'dynamodb:UpdateItem', 'dynamodb:Query'],
        'Resource': [table_arn]}]}))
role_arn = iam.get_role(RoleName=ROLE)['Role']['Arn']
print('role:', role_arn)

# --- Lambda ---
buf = io.BytesIO()
with zipfile.ZipFile(buf, 'w', zipfile.ZIP_DEFLATED) as z:
    z.write(os.path.join(SHOP, 'lambda', 'auction.py'), 'auction.py')
code = buf.getvalue()
FUNC = 'canvas-tales-auction'
env = {'Variables': {'AUCTIONS_TABLE': TABLE,
                     'SNS_TOPIC_ARN': SNS_TOPIC_ARN,
                     'ALLOWED_ORIGIN': 'https://d2a3bv3695ytim.cloudfront.net'}}
if SNS_TOPIC_ARN:
    iam.put_role_policy(RoleName=ROLE, PolicyName='SNSPublish', PolicyDocument=json.dumps({
        'Version': '2012-10-17', 'Statement': [{
            'Effect': 'Allow', 'Action': ['sns:Publish'], 'Resource': [SNS_TOPIC_ARN]}]}))
for attempt in range(12):
    try:
        try:
            lam.create_function(
                FunctionName=FUNC, Runtime='python3.12', Role=role_arn,
                Handler='auction.lambda_handler', Code={'ZipFile': code},
                Timeout=15, MemorySize=128, Environment=env,
                Description='Canvas Tales by S auction API (GET /state, POST /bid)')
            print('lambda created')
        except ClientError as e:
            if e.response['Error']['Code'] != 'ResourceConflictException':
                raise
            lam.update_function_code(FunctionName=FUNC, ZipFile=code)
            lam.update_function_configuration(FunctionName=FUNC, Environment=env,
                                              Runtime='python3.12', Handler='auction.lambda_handler')
            print('lambda updated')
        break
    except ClientError as e:
        if 'cannot be assumed by Lambda' in str(e) or 'InvalidParameterValueException' in e.response['Error']['Code']:
            print('waiting for role propagation...'); time.sleep(10); continue
        raise
lam_arn = lam.get_function(FunctionName=FUNC)['Configuration']['FunctionArn']
print('lambda:', lam_arn)

# --- API Gateway HTTP API ---
apis = apigw.get_apis(MaxResults=100)['Items']
api = next((a for a in apis if a['Name'] == 'canvas-tales-auctions-api'), None)
if not api:
    api = apigw.create_api(
        Name='canvas-tales-auctions-api', ProtocolType='HTTP', Target=lam_arn,
        CorsConfiguration={
            'AllowOrigins': ['https://d2a3bv3695ytim.cloudfront.net'],
            'AllowMethods': ['GET', 'POST', 'OPTIONS'],
            'AllowHeaders': ['Content-Type'],
            'MaxAge': 3600})
    print('api created (quick-create with $default route)')
else:
    print('api exists')
api_id = api['ApiId']
endpoint = api['ApiEndpoint']
# Ensure explicit routes exist
routes = apigw.get_routes(ApiId=api_id, MaxResults=100)['Items']
have = {r['RouteKey'] for r in routes}
print('routes:', sorted(have))
integ = apigw.create_integration(
    ApiId=api_id, IntegrationType='AWS_PROXY', IntegrationUri=lam_arn,
    PayloadFormatVersion='2.0')['IntegrationId']
for key in ('GET /state', 'POST /bid', 'POST /buynow'):
    if key not in have:
        apigw.create_route(ApiId=api_id, RouteKey=key, Target=f'integrations/{integ}')
        print('route added:', key)
# Lambda invoke permission for API Gateway
try:
    lam.add_permission(FunctionName=FUNC, StatementId='apigw-invoke',
                       Action='lambda:InvokeFunction', Principal='apigateway.amazonaws.com',
                       SourceArn=f'arn:aws:execute-api:us-east-1:{ACCOUNT}:{api_id}/*')
    print('lambda permission added')
except ClientError as e:
    if e.response['Error']['Code'] != 'ResourceConflictException':
        raise
    print('lambda permission exists')
print('API_ENDPOINT:', endpoint)
with open(os.path.join(SHOP, 'api_endpoint.txt'), 'w') as f:
    f.write(endpoint)
