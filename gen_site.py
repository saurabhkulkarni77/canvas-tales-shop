import os, json
OUT = os.path.expanduser('~/workspace/canvas_tales_shop/site')
os.makedirs(OUT, exist_ok=True)

PRODUCTS = [
  dict(id='nl', name='Winter Northern Lights', img='nl.webp', medium='Acrylic on canvas', size='16 × 20 in', year='2026', price=500,
       desc='Aurora bands of green and violet over snowy pines, reflected in a frozen pond. Painted at a Richardson studio class on December 26, 2026, and filmed from first stroke to last.'),
  dict(id='beach', name='Beach Waves', img='beach.webp', medium='Acrylic on canvas', size='16 × 20 in', year='2026', price=500,
       desc='Rolling waves and thick sea foam over a teal to deep blue shore. Painted December 28, 2026; the full fifty minute sitting is on the channel, condensed into a Short.'),
  dict(id='cliff', name='The Cliff Tree', img='cliff.webp', medium='Oil pastel on paper', size='Sketchbook page', year='2026', price=500,
       desc='A lone tree on a cliff edge under a glowing moon, with one small heart hanging from its lowest branch. Oil pastel, the artist\u2019s first medium, painted December 28, 2026. Ships flat, ready to frame.'),
  dict(id='aurora', name='Aurora in My Sketchbook', img='aurora.webp', medium='Acrylic on paper', size='Sketchbook page', year='2026', price=500,
       desc='Crescent moon, shooting stars and green aurora over snowy mountains and a still lake. A sketchbook study painted December 28, 2026. Ships flat, ready to frame.'),
]

CSS = """
:root { --ink:#1a1a18; --mut:#6f6a61; --line:#ddd8cf; --bg:#faf9f6; --accent:#7a5c2e; }
* { margin:0; padding:0; box-sizing:border-box; }
body { font-family:'Didot','Bodoni MT',Georgia,serif; background:var(--bg); color:var(--ink); -webkit-font-smoothing:antialiased; }
a { color:inherit; }
.topbar { display:flex; justify-content:space-between; align-items:baseline; padding:26px 5vw 18px; border-bottom:1px solid var(--line); }
.brand { font-size:1.35rem; letter-spacing:.35em; text-transform:uppercase; text-decoration:none; }
.brand small { display:block; letter-spacing:.5em; font-size:.6rem; color:var(--mut); margin-top:5px; }
nav a { font-family:Helvetica,Arial,sans-serif; font-size:.72rem; letter-spacing:.22em; text-transform:uppercase; text-decoration:none; margin-left:26px; }
nav a:hover { color:var(--accent); }
.cartlink { border:1px solid var(--ink); padding:8px 14px; }
.section-head { text-align:center; padding:44px 20px 6px; }
.section-head .rule { width:56px; height:1px; background:var(--accent); margin:0 auto 16px; }
.section-head h2 { font-weight:normal; font-size:1.7rem; letter-spacing:.14em; text-transform:uppercase; }
.section-head p { color:var(--mut); font-style:italic; margin-top:8px; }
.grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:52px 36px; max-width:1180px; margin:0 auto; padding:44px 5vw 20px; }
.work { text-align:center; }
.work img { width:100%; height:330px; object-fit:contain; }
.work h3 { font-weight:normal; font-style:italic; font-size:1.2rem; margin-top:18px; }
.work h3 a { text-decoration:none; }
.work .meta { color:var(--mut); font-size:.92rem; line-height:1.75; margin-top:5px; }
.work .price { margin-top:6px; font-size:1.05rem; }
.btn { display:inline-block; margin-top:16px; font-family:Helvetica,Arial,sans-serif; font-size:.75rem; letter-spacing:.25em; text-transform:uppercase; text-decoration:none; border:1px solid var(--ink); padding:12px 26px; background:transparent; cursor:pointer; transition:.2s; }
.btn:hover { background:var(--ink); color:var(--bg); }
.btn.solid { background:var(--ink); color:var(--bg); }
.btn.solid:hover { background:var(--accent); border-color:var(--accent); }
.hero { display:grid; grid-template-columns:1.15fr .85fr; gap:4vw; align-items:center; padding:56px 5vw 64px; max-width:1240px; margin:0 auto; }
.hero img { width:100%; max-height:74vh; object-fit:contain; }
.hero .kicker { font-family:Helvetica,Arial,sans-serif; font-size:.7rem; letter-spacing:.3em; text-transform:uppercase; color:var(--accent); margin-bottom:18px; }
.hero h1 { font-size:2.6rem; font-weight:normal; font-style:italic; line-height:1.15; }
.hero .plate { margin-top:22px; color:var(--mut); line-height:1.9; font-size:1rem; }
.hero .story { margin-top:16px; line-height:1.9; color:#33322e; max-width:46ch; }
.hero .price { font-size:1.5rem; margin-top:14px; }
.wrap { max-width:820px; margin:0 auto; padding:20px 5vw 30px; }
table { width:100%; border-collapse:collapse; margin-top:20px; }
th, td { padding:14px 8px; border-bottom:1px solid var(--line); text-align:left; vertical-align:middle; }
th { font-family:Helvetica,Arial,sans-serif; font-size:.68rem; letter-spacing:.22em; text-transform:uppercase; color:var(--mut); }
td img { width:64px; height:64px; object-fit:cover; }
.totals { margin-top:22px; margin-left:auto; max-width:340px; line-height:2.1; }
.totals .row { display:flex; justify-content:space-between; }
.totals .grand { border-top:1px solid var(--ink); margin-top:8px; padding-top:8px; font-size:1.15rem; }
select, input[type=text], input[type=email] { width:100%; padding:11px; border:1px solid var(--line); background:#fff; font-family:Helvetica,Arial,sans-serif; font-size:.95rem; margin:6px 0 14px; }
label { font-family:Helvetica,Arial,sans-serif; font-size:.7rem; letter-spacing:.2em; text-transform:uppercase; color:var(--mut); }
.remove { font-family:Helvetica,Arial,sans-serif; font-size:.72rem; letter-spacing:.15em; text-transform:uppercase; color:#a33; cursor:pointer; background:none; border:none; }
.empty { text-align:center; color:var(--mut); font-style:italic; padding:50px 0; }
.note { background:#f1ede3; border:1px solid var(--line); padding:16px 20px; font-family:Helvetica,Arial,sans-serif; font-size:.88rem; line-height:1.7; margin-top:20px; }
.about { max-width:680px; margin:0 auto; text-align:center; padding:20px 24px 8px; }
.about p { font-size:1.08rem; line-height:2; color:#33322e; }
footer { border-top:1px solid var(--line); margin-top:56px; padding:30px 5vw 40px; display:flex; justify-content:space-between; flex-wrap:wrap; gap:12px; font-family:Helvetica,Arial,sans-serif; font-size:.75rem; letter-spacing:.14em; text-transform:uppercase; color:var(--mut); }
footer a { text-decoration:none; }
@media (max-width:760px){ .hero{grid-template-columns:1fr; padding-top:36px;} .hero h1{font-size:2rem;} nav a{margin-left:14px;} }
"""

def head(title):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Canvas Tales by S</title>
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="topbar">
  <a class="brand" href="index.html">Canvas Tales<small>by S</small></a>
  <nav>
    <a href="shop.html">Shop</a>
    <a href="about.html">About</a>
    <a href="https://www.youtube.com/@saurabhkulkarni2177" target="_blank" rel="noopener">YouTube</a>
    <a class="cartlink" href="cart.html">Cart (<span id="cartcount">0</span>)</a>
  </nav>
</div>
"""

FOOT = """
<footer>
  <div>© 2026 Canvas Tales by S · Richardson, Texas</div>
  <div><a href="https://www.youtube.com/@saurabhkulkarni2177" target="_blank" rel="noopener">Watch the paintings being made</a></div>
</footer>
<script src="store.js"></script>
</body>
</html>
"""

def money(c): return f"${c/100:.2f}"

def work_card(p):
    return f"""
  <div class="work">
    <a href="product-{p['id']}.html"><img src="{p['img']}" alt="{p['name']}, framed"></a>
    <h3><a href="product-{p['id']}.html">{p['name']}</a></h3>
    <div class="meta">{p['medium']} · {p['size']}<br>{p['year']}</div>
    <div class="price">{money(p['price'])}</div>
    <button class="btn" onclick="addToCart('{p['id']}')">Add to Cart</button>
  </div>"""

# index
feat = PRODUCTS[2]
index = head('Original Paintings') + f"""
<section class="hero">
  <img src="{feat['img']}" alt="{feat['name']}, framed">
  <div>
    <div class="kicker">Featured Work</div>
    <h1>{feat['name']}</h1>
    <div class="plate">{feat['medium']} · {feat['size']}<br>Painted December 28, 2026 · Richardson, Texas</div>
    <div class="price">{money(feat['price'])}</div>
    <button class="btn solid" onclick="addToCart('{feat['id']}')">Add to Cart</button>
    <a class="btn" href="shop.html">View All Works</a>
  </div>
</section>
<div class="section-head"><div class="rule"></div><h2>Selected Works</h2><p>Each painting is an original, one of a kind. When it sells, it is gone.</p></div>
<div class="grid">{''.join(work_card(p) for p in PRODUCTS)}</div>
""" + FOOT

# shop
shop = head('Shop') + f"""
<div class="section-head"><div class="rule"></div><h2>Shop</h2><p>Original paintings, shipped flat and protected, or free pickup in Richardson.</p></div>
<div class="grid">{''.join(work_card(p) for p in PRODUCTS)}</div>
""" + FOOT

pages = {'index.html': index, 'shop.html': shop}

# product pages
for p in PRODUCTS:
    pages[f"product-{p['id']}.html"] = head(p['name']) + f"""
<section class="hero">
  <img src="{p['img']}" alt="{p['name']}, framed">
  <div>
    <div class="kicker">Original Painting</div>
    <h1>{p['name']}</h1>
    <div class="plate">{p['medium']} · {p['size']} · {p['year']}</div>
    <p class="story">{p['desc']}</p>
    <div class="price">{money(p['price'])}</div>
    <button class="btn solid" onclick="addToCart('{p['id']}')">Add to Cart</button>
    <a class="btn" href="shop.html">Back to Shop</a>
    <div class="plate" style="margin-top:20px">One of a kind. Ships flat within 3 business days,<br>or free pickup in Richardson, TX.</div>
  </div>
</section>
""" + FOOT

# cart
pages['cart.html'] = head('Your Cart') + """
<div class="section-head"><div class="rule"></div><h2>Your Cart</h2></div>
<div class="wrap">
  <div id="cartbox"></div>
  <div style="text-align:right; margin-top:26px;">
    <a class="btn" href="shop.html">Continue Shopping</a>
    <a class="btn solid" href="checkout.html">Proceed to Checkout</a>
  </div>
</div>
""" + FOOT

# checkout
pages['checkout.html'] = head('Checkout') + """
<div class="section-head"><div class="rule"></div><h2>Checkout</h2><p>Shipping is calculated below. Card payment opens on a secure payment page.</p></div>
<div class="wrap">
  <div id="checkoutbox"></div>
  <form id="shipform" style="margin-top:30px;">
    <label>Full name</label><input type="text" id="f-name" required>
    <label>Email</label><input type="email" id="f-email" required>
    <label>Street address</label><input type="text" id="f-addr" required>
    <label>City</label><input type="text" id="f-city" required>
    <label>State</label><input type="text" id="f-state" required>
    <label>ZIP code</label><input type="text" id="f-zip" required>
    <label>Delivery</label>
    <select id="f-ship">
      <option value="standard">Standard shipping (3 to 5 business days) — $9.99</option>
      <option value="expedited">Expedited shipping (1 to 2 business days) — $24.99</option>
      <option value="pickup">Local pickup in Richardson, TX — Free</option>
    </select>
    <div class="totals" id="checkouttotals"></div>
    <div style="text-align:right; margin-top:14px;">
      <button type="submit" class="btn solid">Pay Securely</button>
    </div>
    <div class="note" id="paynote">Card checkout is being connected. Your cart and shipping are saved in this browser, and the pay button activates the moment the payment account is linked.</div>
  </form>
</div>
""" + FOOT

# success
pages['success.html'] = head('Thank You') + """
<div class="section-head"><div class="rule"></div><h2>Thank You</h2><p>Your order is confirmed. Your painting ships within 3 business days, and a receipt is on its way to your email.</p></div>
<div class="wrap" style="text-align:center;"><a class="btn" href="shop.html">Continue Shopping</a></div>
""" + FOOT

# about
pages['about.html'] = head('About') + """
<div class="section-head"><div class="rule"></div><h2>About the Artist</h2></div>
<div class="about">
  <p>Saurabh Kulkarni paints night skies, moons, seas and solitary trees from Richardson, Texas. Working in acrylic and oil pastel, he films every painting from blank page to final stroke, so each work arrives with its own story of how it came to be.</p>
  <p style="margin-top:18px;">Every painting in this shop is the original. When you order, it is packed flat, protected, and shipped by the artist himself.</p>
  <p style="margin-top:18px; font-style:italic; color:var(--mut);">— Canvas Tales by S</p>
</div>
""" + FOOT

STORE_JS = """
const PRODUCTS = %s;
const SHIPPING = { standard: 999, expedited: 2499, pickup: 0 };
const CHECKOUT_API = ""; // set to the checkout endpoint URL once the payment account is connected
function money(c){ return "$" + (c/100).toFixed(2); }
function getCart(){ try { return JSON.parse(localStorage.getItem('ct_cart') || '[]'); } catch(e){ return []; } }
function setCart(c){ localStorage.setItem('ct_cart', JSON.stringify(c)); updateCount(); }
function updateCount(){ const el = document.getElementById('cartcount'); if(el) el.textContent = getCart().length; }
function addToCart(id){
  const cart = getCart();
  if(cart.includes(id)){ window.location = 'cart.html'; return; }
  cart.push(id); setCart(cart);
  window.location = 'cart.html';
}
function removeFromCart(id){ setCart(getCart().filter(x => x !== id)); renderCart(); renderCheckout(); }
function cartSubtotal(){ return getCart().reduce((s,id) => { const p = PRODUCTS.find(x=>x.id===id); return s + (p ? p.price : 0); }, 0); }
function renderCart(){
  const box = document.getElementById('cartbox'); if(!box) return;
  const cart = getCart();
  if(!cart.length){ box.innerHTML = '<div class="empty">Your cart is empty. Every painting is one of a kind, so when it is gone, it is gone.</div>'; return; }
  let rows = cart.map(id => { const p = PRODUCTS.find(x=>x.id===id); return '<tr><td><img src="'+p.img+'"></td><td>'+p.name+'<div style="color:var(--mut);font-size:.88rem">'+p.medium+' · '+p.size+'</div></td><td>'+money(p.price)+'</td><td><button class="remove" onclick="removeFromCart(\\''+id+'\\')">Remove</button></td></tr>'; }).join('');
  box.innerHTML = '<table><tr><th></th><th>Painting</th><th>Price</th><th></th></tr>' + rows + '</table>' +
    '<div class="totals"><div class="row"><span>Subtotal</span><span>'+money(cartSubtotal())+'</span></div><div class="row"><span>Shipping</span><span>Calculated at checkout</span></div></div>';
}
function renderCheckout(){
  const box = document.getElementById('checkoutbox'); if(!box) return;
  const cart = getCart();
  if(!cart.length){ box.innerHTML = '<div class="empty">Your cart is empty.</div>'; return; }
  let rows = cart.map(id => { const p = PRODUCTS.find(x=>x.id===id); return '<tr><td><img src="'+p.img+'"></td><td>'+p.name+'</td><td>'+money(p.price)+'</td></tr>'; }).join('');
  box.innerHTML = '<table><tr><th></th><th>Painting</th><th>Price</th></tr>' + rows + '</table>';
  updateCheckoutTotals();
}
function updateCheckoutTotals(){
  const t = document.getElementById('checkouttotals'); if(!t) return;
  const sel = document.getElementById('f-ship');
  const ship = sel ? SHIPPING[sel.value] : 0;
  const sub = cartSubtotal();
  t.innerHTML = '<div class="row"><span>Subtotal</span><span>'+money(sub)+'</span></div>' +
    '<div class="row"><span>Shipping</span><span>'+(ship===0?'Free':money(ship))+'</span></div>' +
    '<div class="row grand"><span>Total</span><span>'+money(sub+ship)+'</span></div>';
}
document.addEventListener('DOMContentLoaded', () => {
  updateCount(); renderCart(); renderCheckout();
  const sel = document.getElementById('f-ship');
  if(sel) sel.addEventListener('change', updateCheckoutTotals);
  const form = document.getElementById('shipform');
  if(form) form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if(!CHECKOUT_API){ document.getElementById('paynote').scrollIntoView({behavior:'smooth'}); return; }
    const ship = document.getElementById('f-ship').value;
    const customer = { name: v('f-name'), email: v('f-email'), address: v('f-addr'), city: v('f-city'), state: v('f-state'), zip: v('f-zip') };
    const resp = await fetch(CHECKOUT_API, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({ items: getCart(), shipping: ship, customer }) });
    const data = await resp.json();
    if(data.url){ localStorage.removeItem('ct_cart'); window.location = data.url; }
  });
  function v(id){ return document.getElementById(id).value.trim(); }
});
""" % json.dumps({p['id']: {'id': p['id'], 'name': p['name'], 'price': p['price'], 'img': p['img'], 'medium': p['medium'], 'size': p['size']} for p in PRODUCTS})

STORE_JS = STORE_JS.replace('const PRODUCTS = {', 'const PRODUCTS_MAP = {').replace('PRODUCTS.find', 'PRODUCTS_MAP.find ? Object.values(PRODUCTS_MAP).find.bind(Object.values(PRODUCTS_MAP)) : null')
# simpler: keep PRODUCTS as an array
STORE_JS = """
const PRODUCTS = %s;
const SHIPPING = { standard: 999, expedited: 2499, pickup: 0 };
const CHECKOUT_API = "";
function money(c){ return "$" + (c/100).toFixed(2); }
function findP(id){ return PRODUCTS.find(x=>x.id===id); }
function getCart(){ try { return JSON.parse(localStorage.getItem('ct_cart') || '[]'); } catch(e){ return []; } }
function setCart(c){ localStorage.setItem('ct_cart', JSON.stringify(c)); updateCount(); }
function updateCount(){ const el = document.getElementById('cartcount'); if(el) el.textContent = getCart().length; }
function addToCart(id){ const cart = getCart(); if(!cart.includes(id)) cart.push(id); setCart(cart); window.location = 'cart.html'; }
function removeFromCart(id){ setCart(getCart().filter(x => x !== id)); renderCart(); renderCheckout(); }
function cartSubtotal(){ return getCart().reduce((s,id) => { const p = findP(id); return s + (p ? p.price : 0); }, 0); }
function renderCart(){
  const box = document.getElementById('cartbox'); if(!box) return;
  const cart = getCart();
  if(!cart.length){ box.innerHTML = '<div class="empty">Your cart is empty. Every painting is one of a kind, so when it is gone, it is gone.</div>'; return; }
  let rows = cart.map(id => { const p = findP(id); return '<tr><td><img src="'+p.img+'"></td><td>'+p.name+'<div style="color:var(--mut);font-size:.88rem">'+p.medium+' \\u00b7 '+p.size+'</div></td><td>'+money(p.price)+'</td><td><button class="remove" onclick="removeFromCart(\\''+id+'\\')">Remove</button></td></tr>'; }).join('');
  box.innerHTML = '<table><tr><th></th><th>Painting</th><th>Price</th><th></th></tr>' + rows + '</table>' +
    '<div class="totals"><div class="row"><span>Subtotal</span><span>'+money(cartSubtotal())+'</span></div><div class="row"><span>Shipping</span><span>Calculated at checkout</span></div></div>';
}
function renderCheckout(){
  const box = document.getElementById('checkoutbox'); if(!box) return;
  const cart = getCart();
  if(!cart.length){ box.innerHTML = '<div class="empty">Your cart is empty.</div>'; return; }
  let rows = cart.map(id => { const p = findP(id); return '<tr><td><img src="'+p.img+'"></td><td>'+p.name+'</td><td>'+money(p.price)+'</td></tr>'; }).join('');
  box.innerHTML = '<table><tr><th></th><th>Painting</th><th>Price</th></tr>' + rows + '</table>';
  updateCheckoutTotals();
}
function updateCheckoutTotals(){
  const t = document.getElementById('checkouttotals'); if(!t) return;
  const sel = document.getElementById('f-ship');
  const ship = sel ? SHIPPING[sel.value] : 0;
  const sub = cartSubtotal();
  t.innerHTML = '<div class="row"><span>Subtotal</span><span>'+money(sub)+'</span></div>' +
    '<div class="row"><span>Shipping</span><span>'+(ship===0?'Free':money(ship))+'</span></div>' +
    '<div class="row grand"><span>Total</span><span>'+money(sub+ship)+'</span></div>';
}
document.addEventListener('DOMContentLoaded', () => {
  updateCount(); renderCart(); renderCheckout();
  const sel = document.getElementById('f-ship');
  if(sel) sel.addEventListener('change', updateCheckoutTotals);
  const form = document.getElementById('shipform');
  if(form) form.addEventListener('submit', async (e) => {
    e.preventDefault();
    if(!CHECKOUT_API){ document.getElementById('paynote').scrollIntoView({behavior:'smooth'}); return; }
    const g = id => document.getElementById(id).value.trim();
    const customer = { name: g('f-name'), email: g('f-email'), address: g('f-addr'), city: g('f-city'), state: g('f-state'), zip: g('f-zip') };
    const resp = await fetch(CHECKOUT_API, { method:'POST', headers:{'Content-Type':'application/json'}, body: JSON.stringify({ items: getCart(), shipping: document.getElementById('f-ship').value, customer }) });
    const data = await resp.json();
    if(data.url){ localStorage.removeItem('ct_cart'); window.location = data.url; }
  });
});
""" % json.dumps([{'id': p['id'], 'name': p['name'], 'price': p['price'], 'img': p['img'], 'medium': p['medium'], 'size': p['size']} for p in PRODUCTS])

with open(os.path.join(OUT, 'style.css'), 'w') as f: f.write(CSS)
with open(os.path.join(OUT, 'store.js'), 'w') as f: f.write(STORE_JS)
for name, html in pages.items():
    with open(os.path.join(OUT, name), 'w') as f: f.write(html)
print('pages:', sorted(pages.keys()))
