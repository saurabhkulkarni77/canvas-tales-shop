"""Canvas Tales by S - checkout endpoint (AWS Lambda, free tier).

Creates a Stripe Checkout Session for the cart and returns its URL.
Prices are re-read here from PRODUCTS so a tampered browser price never charges.
Set environment variables: STRIPE_SECRET_KEY, SITE_URL (e.g. https://d2a3bv3695ytim.cloudfront.net)
Stripe's python library is bundled via a Lambda layer or vendored beside this file.
"""
import json, os
import stripe

PRODUCTS = {
    "nl":     ("Winter Northern Lights", 500),
    "beach":  ("Beach Waves", 500),
    "cliff":  ("The Cliff Tree", 500),
    "aurora": ("Aurora in My Sketchbook", 500),
}
SHIPPING = {
    "standard":  ("Standard shipping (3 to 5 business days)", 999),
    "expedited": ("Expedited shipping (1 to 2 business days)", 2499),
    "pickup":    ("Local pickup in Richardson, TX", 0),
}

def handler(event, context):
    stripe.api_key = os.environ["STRIPE_SECRET_KEY"]
    site = os.environ.get("SITE_URL", "")
    body = json.loads(event.get("body") or "{}")
    items = [i for i in body.get("items", []) if i in PRODUCTS]
    if not items:
        return {"statusCode": 400, "headers": {"Content-Type": "application/json", "Access-Control-Allow-Origin": "*"}, "body": json.dumps({"error": "empty cart"})}
    ship_name, ship_cost = SHIPPING.get(body.get("shipping", "standard"), SHIPPING["standard"])
    line_items = [{"price_data": {"currency": "usd", "product_data": {"name": PRODUCTS[i][0]}, "unit_amount": PRODUCTS[i][1]}, "quantity": 1} for i in items]
    if ship_cost:
        line_items.append({"price_data": {"currency": "usd", "product_data": {"name": ship_name}, "unit_amount": ship_cost}, "quantity": 1})
    session = stripe.checkout.Session.create(
        mode="payment",
        line_items=line_items,
        customer_email=(body.get("customer") or {}).get("email"),
        shipping_address_collection={"allowed_countries": ["US"]},
        success_url=site + "/success.html",
        cancel_url=site + "/cart.html",
    )
    return {"statusCode": 200, "headers": {"Content-Type": "application/json", "Access-Control-Allow-Origin": "*"}, "body": json.dumps({"url": session.url})}
