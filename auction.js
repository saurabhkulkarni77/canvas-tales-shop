// Canvas Tales by S — live auction frontend.
// API_BASE is the API Gateway HTTP API endpoint created by
// setup_auction_aws.py (see lambda/README.md). While it is empty the site
// runs in preview mode: it shows the starting state ($5.00, no bids) and
// directs bidders to email the artist.
const API_BASE = "";
const STARTING_BID = 5.00;
const STATE = {}; // painting_id -> {current_high_bid, bid_count, ends_at, status, min_next_bid}

function money(n){ return "$" + Number(n).toFixed(2); }

function fmtCountdown(ms){
  if (ms <= 0) return "ended";
  const s = Math.floor(ms/1000);
  const d = Math.floor(s/86400), h = Math.floor(s%86400/3600),
        m = Math.floor(s%3600/60), sec = s%60;
  if (d > 0) return d + "d " + h + "h " + m + "m";
  if (h > 0) return h + "h " + m + "m " + sec + "s";
  return m + "m " + sec + "s";
}

function renderPainting(id){
  const st = STATE[id];
  document.querySelectorAll('[data-auction="' + id + '"]').forEach(box => {
    const bidEl = box.querySelector('[data-bid]');
    const bidsEl = box.querySelector('[data-bids]');
    const countEl = box.querySelector('[data-count]');
    const statusEl = box.querySelector('[data-status]');
    const amountEl = box.querySelector('[data-amount]');
    if (!st){
      if (bidEl) bidEl.textContent = "Starting bid " + money(STARTING_BID);
      if (bidsEl) bidsEl.textContent = "No bids yet";
      if (countEl) countEl.textContent = "7-day auction";
      return;
    }
    if (bidEl) bidEl.textContent = st.bid_count
      ? "Current bid: " + money(st.current_high_bid)
      : "Starting bid " + money(STARTING_BID) + " — no bids yet";
    if (bidsEl) bidsEl.textContent = st.bid_count
      ? st.bid_count + (st.bid_count === 1 ? " bid" : " bids")
      : "No bids yet";
    if (statusEl) statusEl.textContent = st.status === "ended" ? "Auction ended" : "Live";
    if (countEl && st.ends_at) countEl.textContent = fmtCountdown(new Date(st.ends_at).getTime() - Date.now());
    if (amountEl){
      amountEl.min = st.min_next_bid;
      amountEl.placeholder = "Min " + money(st.min_next_bid);
    }
    if (st.status === "sold"){
      if (bidEl) bidEl.textContent = "Sold for " + money(st.sold_price || 25);
      if (statusEl) statusEl.textContent = "Sold";
      if (countEl) countEl.textContent = "auction ended";
    }
    if (st.status === "ended" || st.status === "sold"){
      const form = box.querySelector('[data-bidform]');
      if (form) form.style.display = "none";
      const bn = box.querySelector('[data-buynowform]');
      if (bn) bn.closest('div').style.display = "none";
    }
  });
}

function tick(){
  Object.keys(STATE).forEach(id => {
    const st = STATE[id];
    if (!st || !st.ends_at) return;
    document.querySelectorAll('[data-auction="' + id + '"] [data-count]').forEach(el => {
      el.textContent = fmtCountdown(new Date(st.ends_at).getTime() - Date.now());
    });
  });
}

async function loadState(){
  if (!API_BASE){
    document.querySelectorAll('[data-auction]').forEach(box => renderPainting(box.dataset.auction));
    return;
  }
  try {
    const r = await fetch(API_BASE + "/state");
    const data = await r.json();
    (data.paintings || []).forEach(p => { STATE[p.painting_id] = p; renderPainting(p.painting_id); });
  } catch(e) {
    document.querySelectorAll('[data-auction]').forEach(box => renderPainting(box.dataset.auction));
  }
}

async function submitBid(form){
  const panel = form.closest('[data-auction]');
  const id = panel.dataset.auction;
  const msg = form.querySelector('[data-msg]');
  const name = form.elements.name.value.trim();
  const email = form.elements.email.value.trim();
  const amount = parseFloat(form.elements.amount.value);
  msg.className = "bidmsg";
  if (!API_BASE){
    msg.classList.add("err");
    msg.innerHTML = 'Online bidding is being activated. To bid now, email the artist at <a href="mailto:123saurabhk@gmail.com?subject=Bid%20' +
      encodeURIComponent(money(amount || STARTING_BID)) + '%20on%20painting%20' + encodeURIComponent(id) + '">123saurabhk@gmail.com</a> with your name and bid amount.';
    return;
  }
  msg.textContent = "Placing your bid…";
  try {
    const r = await fetch(API_BASE + "/bid", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({painting_id: id, name: name, email: email, amount: amount})
    });
    const data = await r.json();
    if (!r.ok) throw new Error(data.error || "Bid failed.");
    STATE[id] = data.painting;
    renderPainting(id);
    msg.classList.add("ok");
    msg.textContent = "You are the highest bidder at " + money(data.painting.current_high_bid) +
      ". If you win, a payment link will be emailed to you when the auction ends.";
    form.elements.amount.value = "";
  } catch(e) {
    msg.classList.add("err");
    msg.textContent = e.message;
    loadState();
  }
}

async function submitBuyNow(form){
  const panel = form.closest('[data-auction]');
  const id = panel.dataset.auction;
  const msg = form.querySelector('[data-bnmsg]');
  const name = form.elements.name.value.trim();
  const email = form.elements.email.value.trim();
  msg.className = "bidmsg";
  if (!API_BASE){
    msg.classList.add("err");
    msg.innerHTML = 'Online checkout is being activated. To buy this painting now for $25, email the artist at <a href="mailto:123saurabhk@gmail.com?subject=Buy%20Now%20%2425%20painting%20' +
      encodeURIComponent(id) + '">123saurabhk@gmail.com</a> with your name.';
    return;
  }
  msg.textContent = "Processing…";
  try {
    const r = await fetch(API_BASE + "/buynow", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({painting_id: id, name: name, email: email})
    });
    const data = await r.json();
    if (!r.ok) throw new Error(data.error || "Buy Now failed.");
    STATE[id] = data.painting;
    renderPainting(id);
    msg.classList.add("ok");
    msg.textContent = "Sold to you for $25.00. A payment link will be emailed to you shortly.";
  } catch(e) {
    msg.classList.add("err");
    msg.textContent = e.message;
    loadState();
  }
}

document.addEventListener('DOMContentLoaded', () => {
  loadState();
  setInterval(tick, 1000);
  setInterval(loadState, 30000);
  document.querySelectorAll('[data-bidform]').forEach(form => {
    form.addEventListener('submit', e => { e.preventDefault(); submitBid(form); });
  });
  document.querySelectorAll('[data-buynowform]').forEach(form => {
    form.addEventListener('submit', e => { e.preventDefault(); submitBuyNow(form); });
  });
});
