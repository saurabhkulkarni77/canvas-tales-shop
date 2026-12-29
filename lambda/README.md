# Checkout endpoint

Free tier setup (one time):
1. Create a free Stripe account at stripe.com and finish activation.
2. In the Stripe dashboard, copy the secret key (starts with sk_).
3. Create an AWS Lambda function (Python 3.12) from checkout.py, add the Stripe
   library as a layer, and set env vars STRIPE_SECRET_KEY and SITE_URL.
4. Give the Lambda a public Function URL (CORS on, auth NONE).
5. Paste that URL into store.js as CHECKOUT_API and redeploy the site.

Until step 5 is done, the site's cart and shipping work fully in the browser;
the Pay button simply shows a "being connected" note.
