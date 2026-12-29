"""Canvas Tales by S - live auction backend.

Lambda behind API Gateway HTTP API:
  GET  /state  -> all paintings' current high bid, bid count, ends_at, status
  POST /bid    -> {painting_id, name, email, amount}

State and bid records live in one DynamoDB on-demand table
(canvas-tales-auctions). Partition key: painting_id. Sort key: record_id.
The per-painting state record has record_id = "STATE"; each bid is its own
record. Auctions run 7 days from the moment a painting's state record is
first created. Starting bid $5.00, minimum increment $1.00.
"""
import json
import os
import time
import uuid
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation

import boto3
from boto3.dynamodb.conditions import Key

TABLE_NAME = os.environ.get("AUCTIONS_TABLE", "canvas-tales-auctions")
SNS_TOPIC_ARN = os.environ.get("SNS_TOPIC_ARN", "")
STARTING_BID = Decimal("5.00")
MIN_INCREMENT = Decimal("1.00")
BUY_NOW_PRICE = Decimal("25.00")
AUCTION_DAYS = 7
ORIGIN = os.environ.get(
    "ALLOWED_ORIGIN", "https://d2a3bv3695ytim.cloudfront.net"
)

PAINTINGS = ["nl", "beach", "cliff", "aurora", "snowtree"]

_table = None


def table():
    global _table
    if _table is None:
        _table = boto3.resource("dynamodb").Table(TABLE_NAME)
    return _table


def now_utc():
    return datetime.now(timezone.utc)


def iso(dt):
    return dt.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_iso(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


def money(d):
    return float(Decimal(d).quantize(Decimal("0.01")))


def get_state(painting_id, create=True):
    resp = table().get_item(
        Key={"painting_id": painting_id, "record_id": "STATE"}
    )
    item = resp.get("Item")
    if item:
        return item
    if not create:
        return None
    ends = now_utc() + timedelta(days=AUCTION_DAYS)
    item = {
        "painting_id": painting_id,
        "record_id": "STATE",
        "current_high_bid": Decimal("0"),
        "bid_count": 0,
        "ends_at": iso(ends),
        "starting_bid": STARTING_BID,
        "status_flag": "live",
        "winner_name": "",
        "winner_email": "",
    }
    table().put_item(
        Item=item,
        ConditionExpression="attribute_not_exists(painting_id)",
    )
    return item


def recent_bids(painting_id, limit=5):
    resp = table().query(
        KeyConditionExpression=Key("painting_id").eq(painting_id)
        & Key("record_id").begins_with("BID#"),
        ScanIndexForward=False,
        Limit=limit,
    )
    return [
        {
            "name": b.get("bidder_name", ""),
            "amount": money(b.get("amount", 0)),
            "timestamp": b.get("timestamp", ""),
        }
        for b in resp.get("Items", [])
    ]


def notify(subject, message):
    """Email the artist via SNS on every bid / buy-now. Best effort only."""
    if not SNS_TOPIC_ARN:
        return
    try:
        boto3.client("sns").publish(
            TopicArn=SNS_TOPIC_ARN, Subject=subject, Message=message
        )
    except Exception:
        pass


def public_state(item, with_bids=True):
    ends = parse_iso(item["ends_at"])
    sold = item.get("status_flag") == "sold"
    ended = now_utc() >= ends
    high = Decimal(item.get("current_high_bid", 0))
    count = int(item.get("bid_count", 0))
    status = "sold" if sold else ("ended" if ended else "live")
    out = {
        "painting_id": item["painting_id"],
        "starting_bid": money(STARTING_BID),
        "buy_now_price": money(BUY_NOW_PRICE),
        "current_high_bid": money(high) if count else None,
        "bid_count": count,
        "ends_at": item["ends_at"],
        "status": status,
        "min_next_bid": money(high + MIN_INCREMENT) if count else money(STARTING_BID),
        "winner_name": item.get("winner_name", "") if (ended or sold) else "",
    }
    if sold:
        out["sold_price"] = money(item.get("sold_price", BUY_NOW_PRICE))
    if with_bids:
        out["recent_bids"] = recent_bids(item["painting_id"])
    return out


def resp(status, payload):
    return {
        "statusCode": status,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": ORIGIN,
            "Access-Control-Allow-Headers": "Content-Type",
            "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
        },
        "body": json.dumps(payload),
    }


def handle_state():
    paintings = [public_state(get_state(pid)) for pid in PAINTINGS]
    return resp(200, {"paintings": paintings, "server_time": iso(now_utc())})


def handle_bid(event):
    try:
        body = json.loads(event.get("body") or "{}")
    except json.JSONDecodeError:
        return resp(400, {"error": "Invalid JSON body."})
    painting_id = str(body.get("painting_id", "")).strip()
    name = str(body.get("name", "")).strip()
    email = str(body.get("email", "")).strip()
    if painting_id not in PAINTINGS:
        return resp(400, {"error": "Unknown painting."})
    if not name:
        return resp(400, {"error": "Please enter your name."})
    if "@" not in email or "." not in email.split("@")[-1]:
        return resp(400, {"error": "Please enter a valid email address."})
    try:
        amount = Decimal(str(body.get("amount"))).quantize(Decimal("0.01"))
    except (InvalidOperation, TypeError, ValueError):
        return resp(400, {"error": "Please enter a valid bid amount."})
    if amount <= 0:
        return resp(400, {"error": "Bid must be a positive amount."})

    state = get_state(painting_id)
    if state.get("status_flag") == "sold":
        return resp(400, {"error": "This painting has been sold."})
    if now_utc() >= parse_iso(state["ends_at"]):
        return resp(400, {"error": "This auction has ended."})
    high = Decimal(state.get("current_high_bid", 0))
    count = int(state.get("bid_count", 0))
    minimum = high + MIN_INCREMENT if count else STARTING_BID
    if amount < minimum:
        return resp(
            400,
            {
                "error": f"Bid too low. Minimum bid is ${money(minimum):.2f}.",
                "min_next_bid": money(minimum),
            },
        )

    ts = iso(now_utc())
    table().put_item(
        Item={
            "painting_id": painting_id,
            "record_id": f"BID#{ts}#{uuid.uuid4().hex[:8]}",
            "bidder_name": name,
            "bidder_email": email,
            "amount": amount,
            "timestamp": ts,
        }
    )
    table().update_item(
        Key={"painting_id": painting_id, "record_id": "STATE"},
        UpdateExpression=(
            "SET current_high_bid = :a, winner_name = :n, "
            "winner_email = :e, bid_count = :c"
        ),
        ExpressionAttributeValues={
            ":a": amount,
            ":n": name,
            ":e": email,
            ":c": count + 1,
        },
    )
    notify(
        f"New bid ${money(amount):.2f} on {painting_id} — Canvas Tales by S",
        f"A new bid was placed on painting '{painting_id}'.\n"
        f"Bidder: {name} ({email})\n"
        f"Bid amount: ${money(amount):.2f}\n"
        f"New current high bid: ${money(amount):.2f}\n"
        f"Total bids on this painting: {count + 1}",
    )
    return resp(200, {"ok": True, "painting": public_state(get_state(painting_id))})


def handle_buynow(event):
    try:
        body = json.loads(event.get("body") or "{}")
    except json.JSONDecodeError:
        return resp(400, {"error": "Invalid JSON body."})
    painting_id = str(body.get("painting_id", "")).strip()
    name = str(body.get("name", "")).strip()
    email = str(body.get("email", "")).strip()
    if painting_id not in PAINTINGS:
        return resp(400, {"error": "Unknown painting."})
    if not name:
        return resp(400, {"error": "Please enter your name."})
    if "@" not in email or "." not in email.split("@")[-1]:
        return resp(400, {"error": "Please enter a valid email address."})
    state = get_state(painting_id)
    if state.get("status_flag") == "sold":
        return resp(400, {"error": "This painting has already been sold."})
    if now_utc() >= parse_iso(state["ends_at"]):
        return resp(400, {"error": "This auction has ended."})
    ts = iso(now_utc())
    table().put_item(
        Item={
            "painting_id": painting_id,
            "record_id": f"BUYNOW#{ts}#{uuid.uuid4().hex[:8]}",
            "bidder_name": name,
            "bidder_email": email,
            "amount": BUY_NOW_PRICE,
            "timestamp": ts,
        }
    )
    table().update_item(
        Key={"painting_id": painting_id, "record_id": "STATE"},
        UpdateExpression=(
            "SET status_flag = :s, sold_price = :p, winner_name = :n, "
            "winner_email = :e"
        ),
        ExpressionAttributeValues={
            ":s": "sold",
            ":p": BUY_NOW_PRICE,
            ":n": name,
            ":e": email,
        },
    )
    notify(
        f"BUY NOW ${money(BUY_NOW_PRICE):.2f} — {painting_id} SOLD — Canvas Tales by S",
        f"Painting '{painting_id}' was bought with Buy Now and is SOLD.\n"
        f"Buyer: {name} ({email})\n"
        f"Sale price: ${money(BUY_NOW_PRICE):.2f}\n"
        f"Email the buyer a payment link to complete the sale.",
    )
    return resp(200, {"ok": True, "painting": public_state(get_state(painting_id))})


def lambda_handler(event, context):
    method = (event.get("requestContext", {}).get("http", {}) or {}).get(
        "method", ""
    ) or event.get("httpMethod", "")
    path = event.get("rawPath", "") or event.get("path", "")
    if method == "OPTIONS":
        return resp(200, {})
    if method == "GET" and path.endswith("/state"):
        return handle_state()
    if method == "POST" and path.endswith("/bid"):
        return handle_bid(event)
    if method == "POST" and path.endswith("/buynow"):
        return handle_buynow(event)
    return resp(404, {"error": "Not found."})
