import os
OUT = os.path.expanduser('~/workspace/canvas_tales_shop/site')
os.makedirs(OUT, exist_ok=True)
PRODUCTS = [
  dict(id='nl', name='Winter Northern Lights', img='nl.webp', medium='Acrylic on canvas', size='16 × 20 in', cat='Paintings', year='2026',
       desc='Aurora bands of green and violet over snowy pines, reflected in a frozen pond. Painted at a Richardson studio class on December 26, 2026, and filmed from first stroke to last.'),
  dict(id='beach', name='Beach Waves', img='beach.webp', medium='Acrylic on canvas', size='16 × 20 in', cat='Paintings', year='2026',
       desc='Rolling waves and thick sea foam over a teal to deep blue shore. Painted December 28, 2026; the full sitting is on the channel, condensed into a Short.'),
  dict(id='cliff', name='The Cliff Tree', img='cliff.webp', medium='Oil pastel on paper', size='Sketchbook page', cat='Oil Pastel', year='2026',
       desc='A lone tree on a cliff edge under a glowing moon, with one small heart hanging from its lowest branch. Oil pastel, the artist\u2019s first medium, painted December 28, 2026. Ships flat, ready to frame.'),
  dict(id='aurora', name='Aurora in My Sketchbook', img='aurora.webp', medium='Acrylic on paper', size='Sketchbook page', cat='Works on Paper', year='2026',
       desc='Crescent moon, shooting stars and green aurora over snowy mountains and a still lake. A sketchbook study painted December 28, 2026. Ships flat, ready to frame.'),
  dict(id='snowtree', name='The Snow Tree', img='snowtree.webp', medium='Work on paper', size='Two panel page', cat='Works on Paper', year='2026',
       desc='A snow covered tree under a green aurora sky, a tiny cabin at its side, and moonlight running down a still lake. Painted December 29, 2026, and filmed from first stroke to last. Ships flat, ready to frame.'),
]
CSS = """
* { margin:0; padding:0; box-sizing:border-box; }
body { font-family:'Helvetica Neue',Helvetica,Arial,sans-serif; background:#fff; color:#111; -webkit-font-smoothing:antialiased; }
a { color:inherit; }
.announce { background:#111; color:#fff; text-align:center; font-size:.72rem; letter-spacing:.18em; text-transform:uppercase; padding:9px 10px; }
.topbar { display:flex; justify-content:space-between; align-items:center; padding:20px 4vw 16px; border-bottom:1px solid #e6e6e6; }
.brand { font-size:1.5rem; font-weight:700; letter-spacing:.02em; text-decoration:none; }
.brand span { font-weight:300; }
nav a { font-size:.82rem; text-decoration:none; margin-left:24px; color:#111; }
nav a:hover { text-decoration:underline; }
.cats { display:flex; gap:28px; padding:13px 4vw; border-bottom:1px solid #e6e6e6; font-size:.85rem; overflow-x:auto; white-space:nowrap; }
.cats a { text-decoration:none; color:#333; }
.cats a:hover { color:#000; text-decoration:underline; }
.hero { display:grid; grid-template-columns:1fr 1fr; min-height:480px; }
.hero .left { padding:64px 5vw; display:flex; flex-direction:column; justify-content:center; }
.hero .left h1 { font-size:2.9rem; line-height:1.08; font-weight:700; letter-spacing:-.01em; }
.hero .left p { margin-top:18px; font-size:1.05rem; line-height:1.65; color:#444; max-width:44ch; }
.hero .right { background:#f4f1ec; display:flex; align-items:center; justify-content:center; padding:34px; }
.hero .right img { max-width:100%; max-height:520px; object-fit:contain; box-shadow:0 18px 50px rgba(0,0,0,.18); }
.btn { display:inline-block; margin-top:26px; font-size:.85rem; font-weight:600; letter-spacing:.06em; text-decoration:none; border:1px solid #111; padding:14px 30px; background:#fff; cursor:pointer; transition:.15s; border-radius:999px; }
.btn:hover { background:#111; color:#fff; }
.btn.solid { background:#111; color:#fff; }
.btn.solid:hover { background:#333; }
.btn.small { margin-top:12px; padding:10px 20px; font-size:.78rem; }
.trust { display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:18px; padding:30px 4vw; border-bottom:1px solid #e6e6e6; text-align:center; }
.trust b { display:block; font-size:.92rem; margin-bottom:5px; }
.trust span { font-size:.82rem; color:#666; }
.section-head { padding:52px 4vw 4px; max-width:1280px; margin:0 auto; }
.section-head h2 { font-size:1.9rem; font-weight:700; }
.section-head p { color:#666; margin-top:7px; font-size:.98rem; }
.grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(255px,1fr)); gap:44px 26px; max-width:1280px; margin:0 auto; padding:30px 4vw 10px; }
.work img { width:100%; height:320px; object-fit:contain; background:#fafafa; }
.work .title { font-size:1.02rem; font-weight:600; margin-top:14px; }
.work .title a { text-decoration:none; }
.work .artist { font-size:.9rem; color:#111; margin-top:3px; }
.work .meta { font-size:.86rem; color:#777; margin-top:3px; line-height:1.55; }
.auction-box { margin-top:10px; border:1px solid #e6e6e6; padding:12px 14px; background:#fdfdfd; }
.auction-box .bid { font-size:1.05rem; font-weight:700; }
.auction-box .sub { font-size:.84rem; color:#666; margin-top:3px; line-height:1.55; }
.auction-box .count { font-variant-numeric:tabular-nums; font-weight:600; color:#111; }
.tile-row { display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:22px; max-width:1280px; margin:0 auto; padding:30px 4vw; }
.tile { background:#f4f1ec; padding:34px 26px; text-decoration:none; }
.tile h3 { font-size:1.25rem; margin-bottom:8px; }
.tile p { color:#555; font-size:.92rem; line-height:1.6; }
.artist-band { background:#f7f7f7; margin-top:56px; }
.artist-inner { display:grid; grid-template-columns:1fr 1.2fr; gap:4vw; max-width:1280px; margin:0 auto; padding:56px 4vw; align-items:center; }
.artist-inner img { width:100%; max-height:420px; object-fit:contain; }
.artist-inner h2 { font-size:2rem; margin-bottom:14px; }
.artist-inner p { line-height:1.75; color:#333; }
.editorial { max-width:820px; margin:0 auto; padding:56px 4vw; }
.editorial h2 { font-size:1.6rem; margin:26px 0 10px; }
.editorial p { line-height:1.8; color:#333; }
.pwrap { max-width:1280px; margin:0 auto; padding:44px 4vw; display:grid; grid-template-columns:1.1fr .9fr; gap:4vw; }
.pwrap img { width:100%; max-height:640px; object-fit:contain; background:#fafafa; }
.pwrap h1 { font-size:2.2rem; margin-bottom:8px; }
.pwrap .artist { font-size:1rem; margin-bottom:14px; }
.pwrap .meta { color:#666; line-height:1.8; }
.pwrap .story { line-height:1.8; color:#333; margin-top:16px; }
.bidpanel { margin-top:22px; border:1px solid #111; padding:20px 22px; }
.bidpanel .cur { font-size:1.5rem; font-weight:700; }
.bidpanel .sub { color:#666; font-size:.9rem; margin-top:4px; line-height:1.6; }
.bidpanel .count { font-variant-numeric:tabular-nums; font-weight:700; }
.bidpanel form { margin-top:16px; }
.bidmsg { margin-top:12px; font-size:.92rem; line-height:1.6; }
.bidmsg.ok { color:#176b2c; }
.bidmsg.err { color:#b00; }
.pwrap .assure { margin-top:22px; border-top:1px solid #e6e6e6; padding-top:16px; color:#555; font-size:.9rem; line-height:1.9; }
.wrap { max-width:860px; margin:0 auto; padding:20px 4vw 30px; }
input[type=text], input[type=email], input[type=number] { width:100%; padding:11px; border:1px solid #ccc; background:#fff; font-size:.95rem; margin:6px 0 14px; border-radius:4px; }
label { font-size:.72rem; letter-spacing:.16em; text-transform:uppercase; color:#666; }
.note { background:#fdf6e3; border:1px solid #eadfae; padding:16px 20px; font-size:.9rem; line-height:1.7; margin-top:20px; border-radius:4px; }
.center { text-align:center; }
footer { background:#111; color:#ddd; margin-top:64px; padding:44px 4vw 34px; }
footer .cols { display:grid; grid-template-columns:repeat(auto-fit,minmax(180px,1fr)); gap:26px; max-width:1280px; margin:0 auto; }
footer h4 { color:#fff; font-size:.85rem; letter-spacing:.14em; text-transform:uppercase; margin-bottom:12px; }
footer a { display:block; color:#bbb; text-decoration:none; font-size:.9rem; line-height:2; }
footer a:hover { color:#fff; }
footer .fine { max-width:1280px; margin:30px auto 0; padding-top:18px; border-top:1px solid #333; font-size:.8rem; color:#888; display:flex; justify-content:space-between; flex-wrap:wrap; gap:10px; }
@media (max-width:820px){ .hero{grid-template-columns:1fr;} .artist-inner,.pwrap{grid-template-columns:1fr;} nav a{margin-left:13px;} .hero .left h1{font-size:2.1rem;} }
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
<div class="announce">Live auctions · Every painting starts at $5 · Painted on camera</div>
<div class="topbar">
  <a class="brand" href="index.html">CANVAS TALES <span>by S</span></a>
  <nav>
    <a href="shop.html">Auctions</a>
    <a href="artist.html">Artist</a>
    <a href="about.html">About</a>
    <a href="https://www.youtube.com/@canvastalesbys" target="_blank" rel="noopener">YouTube</a>
  </nav>
</div>
<div class="cats">
  <a href="shop.html">All Artworks</a>
  <a href="shop.html#paintings">Paintings</a>
  <a href="shop.html#oilpastel">Oil Pastel</a>
  <a href="shop.html#paper">Works on Paper</a>
  <a href="artist.html">Meet the Artist</a>
</div>
"""
FOOT = """
<footer>
  <div class="cols">
    <div><h4>Auctions</h4><a href="shop.html">All artworks</a><a href="shop.html#paintings">Paintings</a><a href="shop.html#oilpastel">Oil pastel</a><a href="shop.html#paper">Works on paper</a></div>
    <div><h4>About</h4><a href="artist.html">The artist</a><a href="about.html">Our story</a><a href="https://www.youtube.com/@canvastalesbys" target="_blank" rel="noopener">Watch on YouTube</a></div>
    <div><h4>Help</h4><a href="about.html#how">How bidding works</a><a href="mailto:123saurabhk@gmail.com">Contact the artist</a></div>
  </div>
  <div class="fine"><div>© 2026 Canvas Tales by S · Richardson, Texas, United States</div><div>Every artwork is an original and one of a kind</div></div>
</footer>
<script src="auction.js"></script>
</body>
</html>
"""
def auction_box(p):
    return f"""
    <div class="auction-box" data-auction="{p['id']}">
      <div class="bid" data-bid>Starting bid $5.00</div>
      <div class="sub"><span data-bids>No bids yet</span> · Ends in <span class="count" data-count>…</span></div>
    </div>
    <a class="btn small solid" href="product-{p['id']}.html">Place a Bid</a>"""
def card(p):
    return f"""
  <div class="work">
    <a href="product-{p['id']}.html"><img src="{p['img']}" alt="{p['name']}"></a>
    <div class="title"><a href="product-{p['id']}.html">{p['name']}</a></div>
    <div class="artist">Saurabh Kulkarni, United States</div>
    <div class="meta">{p['medium']} · {p['size']} · {p['year']}</div>{auction_box(p)}
  </div>"""
feat = PRODUCTS[2]
index = head('Original Art Auctions') + f"""
<section class="hero">
  <div class="left">
    <h1>Original art, sold by auction</h1>
    <p>Every painting in this gallery is an original by Saurabh Kulkarni, filmed from the first stroke to the last. There are no fixed prices any more: every auction starts at $5, and the highest bid when the timer ends takes the painting home.</p>
    <div><a class="btn solid" href="shop.html">Browse Auctions</a> <a class="btn" href="artist.html">Meet the Artist</a></div>
  </div>
  <div class="right"><img src="{feat['img']}" alt="{feat['name']}"></div>
</section>
<div class="trust">
  <div><b>Every auction starts at $5</b><span>Bid what the painting is worth to you</span></div>
  <div><b>Winner pays by secure link</b><span>The winner is emailed a payment link when the auction ends</span></div>
  <div><b>Free shipping</b><span>Via Pirate Ship (USPS or UPS), tracked to your door</span></div>
  <div><b>Certificate of authenticity</b><span>Signed by the artist with every original</span></div>
</div>
<div class="section-head"><h2>Browse by medium</h2><p>Find the piece that belongs on your wall.</p></div>
<div class="tile-row">
  <a class="tile" href="shop.html#paintings"><h3>Paintings</h3><p>Acrylic on canvas: northern lights, seas and night skies.</p></a>
  <a class="tile" href="shop.html#oilpastel"><h3>Oil Pastel</h3><p>The artist\u2019s first medium: soft blends, glowing moons.</p></a>
  <a class="tile" href="shop.html#paper"><h3>Works on Paper</h3><p>Sketchbook originals, shipped flat and ready to frame.</p></a>
</div>
<div class="section-head"><h2>Live auctions</h2><p>All five originals are open for bidding right now. Each auction runs 7 days.</p></div>
<div class="grid">{''.join(card(p) for p in PRODUCTS)}</div>
<div class="artist-band"><div class="artist-inner">
  <img src="cliff.webp" alt="The Cliff Tree">
  <div><h2>Saurabh Kulkarni</h2>
  <p>An artist in Richardson, Texas, painting night skies, moons, seas and solitary trees in acrylic and oil pastel. His channel, Canvas Tales by S, films every painting end to end, and collectors here bid on the very piece they watched being made.</p>
  <a class="btn" href="artist.html">Discover the Artist</a></div>
</div></div>
<div class="editorial">
  <h2>Why bid on an original</h2>
  <p>An original is one of a kind. The painting you see is the painting that ships, brush marks, texture and all, signed by the artist and accompanied by its certificate of authenticity. Because every work is filmed as it is made, its story is documented from blank page to final stroke.</p>
  <h2>How bidding works</h2>
  <p>Pick a painting and place your bid: every auction starts at $5.00 and each new bid must beat the current high bid by at least $1.00. When the 7 day timer ends, the highest bidder wins and is emailed a payment link. Shipping is free: our partner Pirate Ship (USPS or UPS) carries it with tracking, or you can pick it up free in Richardson.</p>
</div>
""" + FOOT
shop = head('Live Art Auctions') + f"""
<div class="section-head"><h2>All artworks — live auctions</h2><p>Original paintings and works on paper by Saurabh Kulkarni. Every auction starts at $5.00 and runs 7 days.</p></div>
<div class="grid">{''.join(card(p) for p in PRODUCTS)}</div>
<div class="section-head" id="paintings"><h2>Paintings</h2></div>
<div class="grid">{''.join(card(p) for p in PRODUCTS if p['cat']=='Paintings')}</div>
<div class="section-head" id="oilpastel"><h2>Oil Pastel</h2></div>
<div class="grid">{''.join(card(p) for p in PRODUCTS if p['cat']=='Oil Pastel')}</div>
<div class="section-head" id="paper"><h2>Works on Paper</h2></div>
<div class="grid">{''.join(card(p) for p in PRODUCTS if p['cat'] in ('Works on Paper','Oil Pastel'))}</div>
""" + FOOT
pages = {'index.html': index, 'shop.html': shop}
for p in PRODUCTS:
    pages[f"product-{p['id']}.html"] = head(p['name']) + f"""
<div class="pwrap">
  <img src="{p['img']}" alt="{p['name']}">
  <div>
    <h1>{p['name']}</h1>
    <div class="artist">Saurabh Kulkarni, United States</div>
    <div class="meta">{p['medium']}<br>{p['size']} · {p['year']}<br>Original artwork, one of a kind</div>
    <p class="story">{p['desc']}</p>
    <div class="bidpanel" data-auction="{p['id']}">
      <div class="cur" data-bid>Starting bid $5.00</div>
      <div class="sub"><span data-bids>No bids yet</span> · <span data-status>Live</span> · Ends in <span class="count" data-count>…</span></div>
      <form data-bidform>
        <label>Your name</label><input type="text" name="name" required autocomplete="name">
        <label>Email</label><input type="email" name="email" required autocomplete="email">
        <label>Your bid (USD)</label><input type="number" name="amount" min="5" step="1" required data-amount>
        <button type="submit" class="btn solid" style="margin-top:4px;">Place Bid</button>
        <div class="bidmsg" data-msg></div>
      </form>
      <div style="border-top:1px solid #e6e6e6; margin-top:18px; padding-top:16px;">
        <div style="font-size:1.05rem; font-weight:700;">or Buy Now — $25.00</div>
        <p style="color:#666; font-size:.88rem; line-height:1.6; margin-top:4px;">Skip the auction: buy it now for $25.00 and this painting's auction ends immediately. A payment link will be emailed to you.</p>
        <form data-buynowform>
          <label>Your name</label><input type="text" name="name" required autocomplete="name">
          <label>Email</label><input type="email" name="email" required autocomplete="email">
          <button type="submit" class="btn" style="margin-top:4px;">Buy Now — $25</button>
          <div class="bidmsg" data-bnmsg></div>
        </form>
      </div>
    </div>
    <a class="btn" href="shop.html">Back to All Auctions</a>
    <div class="assure">✓ Signed by the artist, with certificate of authenticity<br>✓ The winner is emailed a payment link when the auction ends<br>✓ Buy Now at $25 ends the auction instantly; the buyer is emailed a payment link<br>✓ Free shipping via Pirate Ship (USPS or UPS), tracking included<br>✓ Ships flat and protected within 3 business days of payment<br>✓ Free pickup in Richardson, TX</div>
  </div>
</div>
""" + FOOT
pages['artist.html'] = head('Saurabh Kulkarni, Artist') + """
<div class="section-head"><h2>Saurabh Kulkarni</h2><p>Richardson, Texas, United States</p></div>
<div class="artist-inner" style="padding-top:26px;">
  <img src="aurora.webp" alt="Aurora in My Sketchbook">
  <div><h2>Night skies, painted live</h2>
  <p>Saurabh Kulkarni paints night skies, moons, seas and solitary trees. Oil pastel is his first medium, learned over years of practice; acrylic is his newest, and his channel Canvas Tales by S documents the learning in public, one painting at a time.</p>
  <p style="margin-top:14px;">Every work in this gallery was filmed from blank page to final stroke. When you win one at auction, you are winning the exact piece from the video.</p>
  <a class="btn solid" href="shop.html">See the Live Auctions</a></div>
</div>
<div class="section-head"><h2>His artworks</h2></div>
""" + f'<div class="grid">{"".join(card(p) for p in PRODUCTS)}</div>' + FOOT
pages['about.html'] = head('About') + """
<div class="section-head"><h2>About Canvas Tales by S</h2></div>
<div class="wrap">
  <p style="line-height:1.85; color:#333;">Canvas Tales by S is the online gallery of Saurabh Kulkarni, an artist based in Richardson, Texas. The gallery auctions only originals: acrylic paintings, oil pastels and works on paper, each one filmed as it was made and shipped by the artist himself.</p>
  <p style="line-height:1.85; color:#333; margin-top:16px;">For collectors, we offer tracked shipping and a signed certificate of authenticity with every artwork. For the curious, every painting\u2019s making-of video lives on the Canvas Tales by S YouTube channel.</p>
  <h2 id="how" style="font-size:1.4rem; margin:30px 0 10px;">How bidding works</h2>
  <p style="line-height:1.85; color:#333;">Every auction starts at $5.00 and runs for 7 days. Each new bid must beat the current high bid by at least $1.00. When an auction ends, the highest bidder is the winner and is emailed a payment link. Once paid, the painting ships free via our shipping partner Pirate Ship (USPS or UPS) with tracking, or can be picked up free in Richardson, TX.</p>
</div>
""" + FOOT
with open(os.path.join(OUT, 'style.css'), 'w') as f: f.write(CSS)
for name, html in pages.items():
    with open(os.path.join(OUT, name), 'w') as f: f.write(html)
print('pages:', sorted(pages.keys()))
