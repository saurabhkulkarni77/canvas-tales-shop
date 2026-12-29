# Auction backend (auction.py)

Live bidding for Canvas Tales by S. Replaces the old fixed-price checkout.

Architecture (all AWS free tier):
- DynamoDB on-demand table `canvas-tales-auctions`
  (partition key `painting_id`, sort key `record_id`; the state record has
  record_id `STATE`, every bid is its own record).
- Lambda `canvas-tales-auction` (Python 3.12, handler
  `auction.lambda_handler`, boto3 only) with IAM role
  `canvas-tales-auction-lambda-role` (DynamoDB Get/Put/Update/Query on the
  table + basic Lambda execution).
- API Gateway HTTP API `canvas-tales-auctions-api` with routes
  `GET /state`, `POST /bid` and `POST /buynow`, CORS allowed origin
  `https://d2a3bv3695ytim.cloudfront.net`.
- SNS topic `canvas-tales-bid-alerts` with an email subscription for the
  artist; the Lambda publishes on every bid and buy-now. The subscription
  only starts delivering after the artist clicks the one AWS
  subscription-confirmation email.

Rules: every painting starts at $5.00, minimum increment $1.00, auctions run
7 days from the moment a painting's state record is first created (ends_at is
stored server-side). Bids after ends_at are rejected. Buy Now is $25.00: it
marks the painting SOLD immediately, records the buyer's name and email, and
stops all further bids. The winner's name and email are stored on the state
record; the winner is emailed a payment link when the auction ends (Stripe is
not wired yet). GET /state includes each painting's recent bids, so bids stay
readable even if SNS alerts are unavailable.

## Setup

Run `python setup_auction_aws.py` from the shop root (uses the venv boto3 and
the AWS credentials CSV). It creates the table, role, Lambda and API, prints
the API endpoint and writes it to `api_endpoint.txt`. Then paste that endpoint
into `site/auction.js` as `API_BASE`, regenerate the site with
`gen_site_v5.py`, redeploy to S3 and invalidate CloudFront.

STATUS (Dec 29, 2026): setup is BLOCKED. The IAM user `hydrotwin-github`
(786016560522) is denied `dynamodb:CreateTable` (AccessDeniedException),
`sns:CreateTopic` (AuthorizationError), and Lambda / API Gateway / IAM reads
are denied too. The user currently only has S3 (and CloudFront) access. Grant
that user (or any admin) the permissions to create DynamoDB tables, IAM
roles, Lambda functions, API Gateway HTTP APIs and SNS topics, then run the
setup script — no code changes needed.

# Checkout endpoint (legacy, fixed-price era)

checkout.py is the retired Stripe checkout prototype from the fixed-price
version of the site. Kept for reference only.
