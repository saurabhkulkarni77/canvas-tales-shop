
const PRODUCTS = [{"id": "nl", "name": "Winter Northern Lights", "price": 500, "img": "nl.webp", "medium": "Acrylic on canvas", "size": "16 \u00d7 20 in"}, {"id": "beach", "name": "Beach Waves", "price": 500, "img": "beach.webp", "medium": "Acrylic on canvas", "size": "16 \u00d7 20 in"}, {"id": "cliff", "name": "The Cliff Tree", "price": 500, "img": "cliff.webp", "medium": "Oil pastel on paper", "size": "Sketchbook page"}, {"id": "aurora", "name": "Aurora in My Sketchbook", "price": 500, "img": "aurora.webp", "medium": "Acrylic on paper", "size": "Sketchbook page"}];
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
  let rows = cart.map(id => { const p = findP(id); return '<tr><td><img src="'+p.img+'"></td><td>'+p.name+'<div style="color:var(--mut);font-size:.88rem">'+p.medium+' \u00b7 '+p.size+'</div></td><td>'+money(p.price)+'</td><td><button class="remove" onclick="removeFromCart(\''+id+'\')">Remove</button></td></tr>'; }).join('');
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
