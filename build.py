# Gera a loja Blue Rose Craft Studio (páginas estáticas). Rodar: python build.py
import json, html, os, hashlib
VER = hashlib.md5(b"".join(open(f,"rb").read() for f in ["style.css","cart.src.js","checkout.js"])).hexdigest()[:8]

BASE = "https://cauacaetano.github.io/blue-rose-craft/"
CLIENT_ID = "BAAFASCi2i08drsaEYR1iikTjhlahTlpMfO1WInTsc5fVSsx_bXqSsqmxo95KaCLVZhd_m3OKHiMi5Etu8"

P = [
  dict(id="wildflower-meadow", cover="floral-1", name="Wildflower Meadow Embroidery Kit", short="Wildflower Meadow<br>Embroidery Kit", price=19.99, img="floral", n=5, cat="Embroidery",
       sub="Little meadows, trees and wildflowers to stitch and frame.",
       pts=["Pre-printed cotton fabric", "20 cm wooden hoop", "Threads and needles included", "Pick your design"],
       opts=("Design", ["Beautiful Berry", "Secret Garden", "Love Life I", "Love Life II"]),
       desc="A cozy embroidery kit with a countryside scene printed on cotton fabric. Follow the printed lines, fill in the colors and finish with a framed piece in the hoop.",
       spec=[("Fabric", "Cotton, pattern pre-printed"), ("Hoop", "20 cm wooden embroidery hoop"), ("Includes", "Threads, needles, hoop, printed fabric"), ("Level", "Beginner")]),
  dict(id="purple-lily", cover="lily-1", name="Purple Lily Embroidery Kit", short="Purple Lily<br>Embroidery Kit", price=20.99, img="lily", n=5, cat="Embroidery",
       sub="Stitch a vase of purple lilies, one calm evening at a time.",
       pts=["Pre-printed 28 × 28 cm cotton fabric", "20 cm wooden hoop included", "Colored threads, needles and guide", "Beginner friendly"],
       desc="Everything you need to stitch a vase of purple lilies: the design is printed on the fabric, so you simply follow the lines with the matching colors. A slow, relaxing project that ends as wall art or a heartfelt gift.",
       spec=[("Fabric", "Cotton, 28 × 28 cm, pattern pre-printed"), ("Hoop", "20 cm wooden embroidery hoop"), ("Includes", "Threads, needles, hoop, printed fabric, instructions"), ("Level", "Beginner to intermediate")]),
  dict(id="animal-embroidery", cover="animal-2", name="Beginner Animal Embroidery Kit", short="Beginner Animal<br>Embroidery Kit", price=24.99, img="animal", n=5, cat="Embroidery",
       sub="Fluffy, textured animals stitched with punch-style loops.",
       pts=["6 designs to choose from", "Wooden hoop included", "Pre-printed fabric and yarn", "Great first project"],
       opts=("Design", ["Horse", "Butterfly", "Mermaid", "Turtle", "Sheep", "Fox"]), optimg=True,
       desc="Choose a butterfly, fox, horse, mermaid, sheep or turtle. The design is printed on the fabric and the colored yarn is included, so a beginner can finish a textured, cheerful piece.",
       spec=[("Designs", "Butterfly, Fox, Horse, Mermaid, Sheep, Turtle"), ("Includes", "Printed fabric, hoop, yarn, tools, instructions"), ("Level", "Beginner")]),
  dict(id="punch-needle", cover="punch-1", name="Punch Needle Starter Kit", short="Punch Needle<br>Starter Kit", price=20.99, img="punch", n=5, cat="Embroidery",
       sub="Adjustable punch needles for fluffy, raised stitching.",
       pts=["Set of punch needles in several sizes", "Threader included", "Clear storage case", "Works with yarn or floss"],
       desc="A starter set of punch needles in different sizes, with a threader and a clear storage case. Create fluffy loops for wall art, pillows and patches.",
       spec=[("Includes", "Punch needles in several sizes, threader, storage case"), ("Use with", "Embroidery floss or thin yarn (not included)"), ("Level", "Beginner")]),
  dict(id="crochet-flower-basket", cover="basket-5", name="Crochet Flower Basket Kit", short="Crochet Flower<br>Basket Kit", price=29.99, img="basket", n=5, cat="Crochet",
       sub="Crochet a hanging flower basket for your room or car.",
       pts=["Yarn in the right colors", "Crochet hook included", "Step-by-step guide", "Hangs anywhere"],
       desc="A complete kit to crochet a small hanging basket full of flowers and leaves. It comes with the yarn, hook and a step-by-step guide.",
       spec=[("Includes", "Yarn, crochet hook, accessories, instructions"), ("Result", "Hanging flower basket"), ("Level", "Beginner to intermediate")]),
  dict(id="crochet-tool-set", cover="tools-4", name="Crochet Tool Set with Case", short="Crochet Tool<br>Set with Case", price=24.99, img="tools", n=4, cat="Crochet",
       sub="Every hook and notion you reach for, in one clear case.",
       pts=["Soft-grip crochet hooks", "Stitch markers and needles", "Scissors and tape measure", "Clear zip case"],
       desc="A full crochet toolkit: soft-grip hooks in many sizes, aluminum hooks, stitch markers, yarn needles, scissors, tape measure and more, all in a clear case.",
       spec=[("Includes", "Soft-grip and aluminum hooks, stitch markers, yarn needles, scissors, tape measure, case"), ("Level", "All levels")]),
  dict(id="gold-crane-scissors", cover="scissors-3", name="Gold Crane Embroidery Scissors", short="Gold Crane<br>Embroidery Scissors", price=19.99, img="scissors", n=4, cat="Tools",
       sub="Sharp, precise snips with the classic crane silhouette.",
       pts=["Sharp, fine tips", "Classic crane design", "Fits any sewing kit", "Lovely gift"],
       desc="Classic crane-shaped embroidery scissors with fine, sharp tips for snipping threads close to the fabric. A small tool that makes every project feel special.",
       spec=[("Finish", "Gold tone"), ("Use", "Embroidery, cross stitch, sewing, crochet")]),
  dict(id="diamond-painting", cover="diamond-1", name="Diamond Painting Kit 20 × 30 cm", short="Diamond Painting<br>Kit (20 × 30 cm)", price=21.99, img="diamond", n=5, cat="Kits",
       sub="A white orchid that sparkles, one drill at a time.",
       pts=["20 × 30 cm canvas", "All drills included", "Pen, tray and wax", "Relaxing, no skills needed"],
       desc="Place colored drills on the numbered canvas to reveal a sparkling white orchid. The pen, tray and wax are included. Calm, satisfying and easy for anyone.",
       spec=[("Canvas", "20 × 30 cm"), ("Includes", "Canvas, drills, pen, tray, wax"), ("Level", "All levels")]),
]
K = [
  dict(id="embroidery-essentials", name="Embroidery Essentials Kit", items=["wildflower-meadow", "gold-crane-scissors"], price=34.99, img=["floral-1", "scissors-3"]),
  dict(id="embroidery-lovers", name="Embroidery Lover's Kit", items=["wildflower-meadow", "purple-lily", "gold-crane-scissors"], price=49.99, img=["floral-1", "lily-1"], best=True),
  dict(id="crochet-starter", name="Crochet Starter Bundle", items=["crochet-flower-basket", "crochet-tool-set"], price=49.99, img=["basket-5", "tools-4"]),
]
BY = {p["id"]: p for p in P}
SHIP = {"@type": "OfferShippingDetails", "shippingRate": {"@type": "MonetaryAmount", "value": "0", "currency": "USD"}, "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "US"},
        "deliveryTime": {"@type": "ShippingDeliveryTime", "handlingTime": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 3, "unitCode": "DAY"}, "transitTime": {"@type": "QuantitativeValue", "minValue": 4, "maxValue": 8, "unitCode": "DAY"}}}
RET = {"@type": "MerchantReturnPolicy", "applicableCountry": "US", "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow", "merchantReturnDays": 30, "returnFees": "https://schema.org/FreeReturn"}
for k in K:
    k["sub"] = " + ".join(BY[i]["name"].replace(" Embroidery Kit", " Kit").replace("Gold Crane Embroidery ", "") for i in k["items"])
    k["full"] = sum(BY[i]["price"] for i in k["items"])

FAQ = [
  ("How long does shipping take?", "Orders are prepared in 1–3 business days. Delivery to the US usually takes 4–8 business days after that; a few orders can take up to 13. You get a tracking number by email."),
  ("Are these kits suitable for beginners?", "Yes. The embroidery kits come with the design printed on the fabric, so you follow the lines. Each kit includes instructions."),
  ("What's included in each kit?", "Each product page lists exactly what comes in the box under Product Details."),
  ("What is the return policy?", "If your order arrives damaged, wrong or doesn't arrive, tell us within 30 days of delivery and we refund or replace it. Just reply to your PayPal receipt."),
  ("How do I pay?", "Checkout is handled by PayPal. You can pay with your PayPal balance or a debit/credit card; we never see your card details."),
]

def e(s): return html.escape(s, quote=True)
def money(v): return f"US$ {v:.2f}"

CSS = open(os.path.join(os.path.dirname(__file__), "style.css"), encoding="utf-8").read() if False else None

def head(title, desc, path, img="img/og.jpg", extra=""):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{path}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{BASE}{img}">
<meta property="og:url" content="{BASE}{path}">
<meta name="theme-color" content="#101D32">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline' https://www.paypal.com https://*.paypal.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://*.paypal.com https://*.paypalobjects.com; frame-src https://*.paypal.com; connect-src 'self' https://*.paypal.com; font-src 'self'; form-action 'self' https://*.paypal.com; base-uri 'self'; object-src 'none'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<link rel="icon" href="{'../' if '/' in path else ''}img/favicon.png">
<link rel="stylesheet" href="{'../' if '/' in path else ''}style.css?v={VER}">
{extra}</head>
<body>"""

def nav(r=""):
    return f"""<header class="top"><div class="wrap top-in">
<a class="logo" href="{r}./"><img src="{r}img/logo.webp" alt="" width="46" height="46"><span>Blue Rose — Craft Studio</span></a>
<nav class="menu" id="menu"><a href="{r}./">Home</a><a href="{r}./#products">Products</a><a href="{r}./#kits">Kits &amp; Combos</a><a href="{r}./#faq">FAQ</a></nav>
<a class="cart-btn" href="{r}cart.html" aria-label="Cart"><svg viewBox="0 0 32 32" width="34" height="34" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3 5h4l3 15h15l3-10H9"/><circle cx="12" cy="26" r="1.8"/><circle cx="23" cy="26" r="1.8"/></svg><b id="cartN">0</b></a>
<button class="burger" aria-label="Menu" onclick="document.getElementById('menu').classList.toggle('open')"><i></i><i></i><i></i></button>
</div></header>"""

def foot(r="", after=""):
    return f"""<p class="flinks"><a href="{r}policies.html#shipping">Shipping</a><a href="{r}policies.html#refunds">Refunds</a><a href="{r}policies.html#privacy">Privacy</a><a href="{r}policies.html#terms">Terms</a><a href="{r}policies.html#contact">Contact</a></p>
<footer class="foot"><i class="rule"></i><a href="{r}./"><img src="{r}img/logo.webp" alt="" width="40" height="40"><span>Blue Rose — Craft Studio</span></a><i class="rule r"></i></footer>
<script src="{r}cart.js?v={VER}"></script>
{after}</body></html>"""

TRUST = """<section class="trust"><div class="wrap trust-in">
<div><svg viewBox="0 0 32 32" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M16 3l11 4v8c0 7-5 12-11 14C10 27 5 22 5 15V7z"/><path d="M11 16l4 4 7-8"/></svg><span><em class="dk">Secure checkout by </em>PayPal</span></div>
<div><svg viewBox="0 0 36 32" width="34" height="30" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><path d="M2 8h20v14H2zM22 13h7l5 5v4H22z"/><circle cx="8" cy="24" r="3" fill="#101D32"/><circle cx="28" cy="24" r="3" fill="#101D32"/></svg>Free US shipping</div>
<div><svg viewBox="0 0 32 32" width="30" height="30" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M26 12a11 11 0 0 0-20-2M6 4v6h6M6 20a11 11 0 0 0 20 2M26 28v-6h-6"/></svg>30-day refund</div>
</div></section>"""

def faq_html():
    return "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)

def card(p, r=""):
    return f"""<a class="card" href="{r}p/{p['id']}.html"><span class="ph"><img src="{r}img/p/{p['cover']}.webp" alt="{e(p['name'])}" loading="lazy" width="300" height="300"></span><span class="nm">{p['short']}</span><span class="pr">{money(p['price'])}</span></a>"""

def kit_card(k, r=""):
    return f"""<div class="kit{' best' if k.get('best') else ''}">{'<em>Most chosen</em>' if k.get('best') else ''}
<div class="kit-im">{''.join(f'<img src="{r}img/p/{i}.webp" alt="" loading="lazy" width="150" height="150">' for i in k['img'])}</div>
<div class="kit-tx"><h3>{e(k['name'])}</h3><p>{e(k['sub'])}</p><b>{money(k['price'])}</b></div>
<a class="kbtn" href="{r}k/{k['id']}.html">View Kit</a></div>"""

def write(path, s):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8", newline="\n").write(s)

# ---------- data for cart.js
data = {p["id"]: dict(n=p["name"], v=p["price"], i=f"img/p/{p['cover']}.webp", o=(p["opts"][1] if p.get("opts") else [])) for p in P}
for k in K:
    data[k["id"]] = dict(n=k["name"] + " (" + k["sub"] + ")", v=k["price"], i=f"img/p/{k['img'][0]}.webp", o=[", ".join(c) for c in __import__("itertools").product(*[BY[i]["opts"][1] for i in k["items"] if BY[i].get("opts")])] if any(BY[i].get("opts") for i in k["items"]) else [])
cartjs = open("cart.src.js", encoding="utf-8").read().replace("/*DATA*/{}", json.dumps(data))
write("cart.js", cartjs)

# ---------- home
hero = BY["purple-lily"]
ld = {"@context": "https://schema.org", "@type": "Store", "name": "Blue Rose — Craft Studio", "url": BASE,
      "image": BASE + "img/og.jpg", "description": "Embroidery, crochet, punch needle and diamond painting kits shipped free to the US."}
home = head("Blue Rose — Craft Studio | Embroidery & Crochet Kits", "Beautiful embroidery, crochet, punch needle and diamond painting kits for all skill levels. Free US shipping, secure checkout by PayPal.", "",
            extra=f'<script type="application/ld+json">{json.dumps(ld)}</script>\n') + nav() + f"""
<main>
<section class="hero"><div class="hero-bg"></div><div class="wrap hero-in">
<p class="eyebrow">CREATIVE KITS &amp; SUPPLIES</p>
<h1>Purple Lily<br>Embroidery Kit</h1>
<p class="sub">A beautiful embroidery project with<br>elegant purple lilies.</p>
<a class="gold" href="p/{hero['id']}.html">Shop Now <svg viewBox="0 0 28 16" width="28" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M2 8h23M18 2l7 6-7 6"/></svg></a>
</div></section>

<section class="coll" id="products"><div class="wrap">
<div class="ttl"><i></i><h2>Explore Our Craft Collection</h2><i></i></div>
<p class="lead">Beautiful kits and tools for embroidery, crochet, punch needle and more.</p>
<div class="grid">{''.join(card(p) for p in P)}</div>
</div></section>
{TRUST}
<section class="lower"><div class="wrap lower-in">
<div id="kits"><h2>Craft Kits &amp; Combos</h2><p class="lead2">Curated sets with better value for your creative projects.</p>
<div class="kits">{''.join(kit_card(k) for k in K)}</div></div>
<div class="faq" id="faq"><h2>FAQ</h2>{faq_html()}</div>
</div></section>
</main>""" + foot()
write("index.html", home)

# ---------- product pages
for p in P:
    r = "../"
    opts = ""
    if p.get("opts"):
        lab, vals = p["opts"]
        opts = f'<div class="opt"><span class="lbl">{lab}</span><div class="chips">' + "".join(
            f'<button type="button" class="chip{" on" if i == 0 else ""}" data-v="{e(v)}">{e(v)}</button>' for i, v in enumerate(vals)) + "</div></div>"
    thumbs = "".join(f'<button type="button" class="th{" on" if i == 1 else ""}" data-src="../img/p/{p["img"]}-{i}.webp"><img src="../img/p/{p["img"]}-{i}.webp" alt="" loading="lazy" width="80" height="80"></button>' for i in range(1, p["n"] + 1))
    pld = {"@context": "https://schema.org", "@type": "Product", "name": p["name"], "description": p["desc"],
           "image": [BASE + f"img/p/{p['img']}-{i}.webp" for i in range(1, p["n"] + 1)],
           "brand": {"@type": "Brand", "name": "Blue Rose"},
           "offers": {"@type": "Offer", "price": f"{p['price']:.2f}", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": BASE + f"p/{p['id']}.html",
                      "shippingDetails": SHIP, "hasMerchantReturnPolicy": RET}, "sku": p["id"]}
    others = [x for x in P if x["id"] != p["id"]][:4]
    s = head(f"{p['name']} | Blue Rose — Craft Studio", f"{p['sub']} {money(p['price'])}, free US shipping.", f"p/{p['id']}.html", img=f"img/p/{p['img']}-1.webp",
             extra=f'<script type="application/ld+json">{json.dumps(pld)}</script>\n') + nav(r) + f"""
<main class="wrap prod">
<p class="crumb"><a href="../">Home</a> / <a href="../#products">{p['cat']}</a> / {e(p['name'])}</p>
<div class="pgrid">
<div class="gal"><div class="big"><img id="big" src="../img/p/{p['img']}-1.webp" alt="{e(p['name'])}" width="700" height="700"></div><div class="thumbs">{thumbs}</div></div>
<div class="info">
<p class="eyebrow">{p['cat'].upper()}</p>
<h1>{e(p['name'])}</h1>
<p class="sub">{e(p['sub'])}</p>
<p class="price">{money(p['price'])} <span>Free US shipping</span></p>
<ul class="pts">{''.join(f'<li>{e(x)}</li>' for x in p['pts'])}</ul>
{opts}
<div class="qty"><span class="lbl">Quantity</span><button type="button" onclick="q(-1)">−</button><b id="qv">1</b><button type="button" onclick="q(1)">+</button></div>
<button class="gold wide" id="add">Add to Cart</button>
<p class="note">Ships in 1–3 business days · Delivery 4–8 business days · 30-day refund</p>
</div></div>
<section class="det"><h2>Product Details</h2><p>{e(p['desc'])}</p><table>{''.join(f'<tr><th>{e(a)}</th><td>{e(b)}</td></tr>' for a, b in p['spec'])}<tr><th>Shipping</th><td>Free to the US, tracking by email</td></tr></table></section>
<section class="more"><div class="ttl"><i></i><h2>You may also like</h2><i></i></div><div class="grid g4">{''.join(card(x, r) for x in others)}</div></section>
</main>
<script>
let qn=1;function q(d){{qn=Math.max(1,Math.min(9,qn+d));document.getElementById('qv').textContent=qn}}
document.querySelectorAll('.th').forEach(b=>b.onclick=()=>{{document.getElementById('big').src=b.dataset.src;document.querySelectorAll('.th').forEach(x=>x.classList.toggle('on',x===b))}});
document.querySelectorAll('.chip').forEach((b,i)=>b.onclick=()=>{{document.querySelectorAll('.chip').forEach(x=>x.classList.toggle('on',x===b));const t=document.querySelectorAll('.th')[i];if({'true' if p.get('optimg') else 'false'}&&t)t.click()}});
document.getElementById('add').onclick=()=>{{const c=document.querySelector('.chip.on');addCart('{p['id']}',c?c.dataset.v:'',qn,true)}};
</script>""" + foot(r)
    write(f"p/{p['id']}.html", s)


# ---------- kit pages
for k in K:
    r = "../"
    its = [BY[i] for i in k["items"]]
    opts = "".join(f'<div class="opt"><span class="lbl">{e(p["name"])} — {p["opts"][0]}</span><div class="chips" data-g="{p["id"]}">' + "".join(f'<button type="button" class="chip{" on" if j == 0 else ""}" data-v="{e(v)}">{e(v)}</button>' for j, v in enumerate(p["opts"][1])) + "</div></div>" for p in its if p.get("opts"))
    s = head(f"{k['name']} | Blue Rose — Craft Studio", f"{k['sub']}. {money(k['price'])} instead of {money(k['full'])}, free US shipping.", f"k/{k['id']}.html", img=f"img/p/{k['img'][0]}.webp") + nav(r) + f"""
<main class="wrap prod">
<p class="crumb"><a href="../">Home</a> / <a href="../#kits">Kits &amp; Combos</a> / {e(k['name'])}</p>
<div class="pgrid">
<div class="gal kitgal">{''.join(f'<a href="../p/{p["id"]}.html" class="kg"><img src="../img/p/{p["cover"]}.webp" alt="{e(p["name"])}" width="400" height="400"><span>{e(p["name"])}</span></a>' for p in its)}</div>
<div class="info">
<p class="eyebrow">KIT &amp; COMBO</p>
<h1>{e(k['name'])}</h1>
<p class="sub">{e(k['sub'])}</p>
<p class="price">{money(k['price'])} <span>Save {money(k['full'] - k['price'])}</span></p>
<ul class="pts">{''.join(f'<li>{e(p["name"])}</li>' for p in its)}<li>Free US shipping</li></ul>
{opts}
<button class="gold wide" id="add">Add Kit to Cart</button>
<p class="note">Ships in 1–3 business days · Delivery 4–8 business days · 30-day refund</p>
</div></div>
<section class="more"><div class="ttl"><i></i><h2>What's inside</h2><i></i></div><div class="grid g4">{''.join(card(p, r) for p in its)}</div></section>
</main>
<script>
document.querySelectorAll('.chips').forEach(g=>g.querySelectorAll('.chip').forEach(b=>b.onclick=()=>g.querySelectorAll('.chip').forEach(x=>x.classList.toggle('on',x===b))));
document.getElementById('add').onclick=()=>{{const v=[...document.querySelectorAll('.chips')].map(g=>g.querySelector('.chip.on').dataset.v).join(', ');addCart('{k['id']}',v,1,true)}};
</script>""" + foot(r)
    write(f"k/{k['id']}.html", s)

# ---------- cart
cart = head("Your cart | Blue Rose — Craft Studio", "Your cart at Blue Rose — Craft Studio.", "cart.html",
            extra='<meta name="robots" content="noindex">\n') + nav() + f"""
<main class="wrap cartpg">
<h1>Your Cart</h1>
<div id="lines"></div>
<div class="sum" id="sum"></div>
<div id="pp"></div>
<p class="note" id="ppmsg">Secure checkout by PayPal · pay with PayPal or card · free US shipping</p>
</main>
""" + foot("", f"""<script src="https://www.paypal.com/sdk/js?client-id={CLIENT_ID}&currency=USD&intent=capture&components=buttons"></script>
<script src="checkout.js?v={VER}"></script>
""")
write("cart.html", cart)

# ---------- thanks
thanks = head("Thank you | Blue Rose — Craft Studio", "Order received.", "thanks.html", extra='<meta name="robots" content="noindex">\n') + nav() + """
<main class="wrap thanks"><h1>Thank you for your order</h1>
<p class="sub">Your payment was received by PayPal. A receipt is on its way to your email.</p>
<ol><li>We prepare your order in 1–3 business days.</li><li>Delivery takes 4–8 business days (a few orders up to 13).</li><li>Your tracking number arrives by email as soon as it ships.</li></ol>
<p>Questions? Reply to your PayPal receipt or email <a href="mailto:blueroseexpressoficial@gmail.com">blueroseexpressoficial@gmail.com</a>.</p>
<p><a class="gold" href="./">Back to the store</a></p></main>
""" + foot()
write("thanks.html", thanks)


# ---------- políticas e contato (exigidas pelo Google Merchant Center)
MAIL = "blueroseexpressoficial@gmail.com"
pol = head("Shipping, Refunds & Policies | Blue Rose — Craft Studio", "Shipping, refunds, privacy, terms and contact for Blue Rose — Craft Studio.", "policies.html") + nav() + f"""
<main class="wrap thanks pol"><h1>Store Policies</h1>
<p class="sub">Simple, honest rules for every order. Last updated December 6, 2026.</p>
<h2 id="contact">Contact</h2>
<p>Blue Rose — Craft Studio is an online store run by Blue Rose. Email us at <a href="mailto:{MAIL}">{MAIL}</a> or reply to your PayPal receipt. We answer within 1–2 business days.</p>
<h2 id="shipping">Shipping</h2>
<p>Shipping is free on every order to the United States. We currently ship to US addresses only.</p>
<ul><li>Processing: 1–3 business days.</li><li>Delivery: 4–8 business days after shipping (a few orders may take up to 13).</li><li>Orders ship from our fulfillment partners' warehouses, and you receive a tracking number by email as soon as your order ships.</li></ul>
<h2 id="refunds">Returns &amp; Refunds</h2>
<ul><li>You can request a full refund within 30 days of delivery. Email us with your order number and the reason.</li><li>If your kit arrives damaged, defective, incomplete or is not the item you ordered, we refund or replace it. A photo helps us solve it faster. You do not need to send it back.</li><li>If your order has not arrived 20 business days after purchase, we refund it in full.</li><li>Refunds go back to your original payment method through PayPal, usually within 5 business days after approval.</li></ul>
<h2 id="privacy">Privacy</h2>
<p>We collect only what is needed to deliver your order: your name, shipping address and email, which PayPal shares with us when you pay. We use them to ship your order, send tracking and answer you. We never sell your data. Payments are processed by PayPal; we never see or store your card number. The store keeps your cart only in your own browser (local storage) and uses no advertising or tracking cookies. To see or delete your data, email us.</p>
<h2 id="terms">Terms</h2>
<p>Prices are in US dollars and include shipping to the US. Product photos show the actual kits; colors may vary slightly by screen. By placing an order you agree to these policies. If an item becomes unavailable after you order, we will tell you and refund you in full.</p>
</main>""" + foot()
write("policies.html", pol)

# ---------- 404
nf = head("Page not found | Blue Rose — Craft Studio", "Page not found.", "404.html", extra='<meta name="robots" content="noindex">\n').replace('href="img/','href="/blue-rose-craft/img/').replace('href="style.css?v='+VER+'"','href="/blue-rose-craft/style.css?v='+VER+'"') + nav("/blue-rose-craft/") + """
<main class="wrap thanks"><h1>This page wandered off</h1><p class="sub">The page you are looking for does not exist, but our kits do.</p><p><a class="gold" href="/blue-rose-craft/">Back to the store</a></p></main>""" + foot("/blue-rose-craft/")
write("404.html", nf)

# ---------- sitemap / robots
urls = [BASE, BASE + "policies.html"] + [BASE + f"p/{p['id']}.html" for p in P] + [BASE + f"k/{k['id']}.html" for k in K]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")

# ---------- feed do Google Merchant Center (listagens gratuitas)
from xml.sax.saxutils import escape as X
def item(i, t, d, link, imgs, price, ptype):
    extra = "".join(f"<g:additional_image_link>{X(u)}</g:additional_image_link>" for u in imgs[1:10])
    return (f"<item><g:id>{i}</g:id><title>{X(t)}</title><description>{X(d)}</description><link>{X(link)}</link><g:image_link>{X(imgs[0])}</g:image_link>{extra}"
            f"<g:availability>in_stock</g:availability><g:price>{price:.2f} USD</g:price><g:brand>Blue Rose</g:brand><g:condition>new</g:condition><g:identifier_exists>no</g:identifier_exists>"
            f"<g:google_product_category>Arts &amp; Entertainment &gt; Hobbies &amp; Creative Arts &gt; Arts &amp; Crafts</g:google_product_category><g:product_type>{X(ptype)}</g:product_type>"
            f"<g:shipping><g:country>US</g:country><g:price>0.00 USD</g:price><g:min_handling_time>1</g:min_handling_time><g:max_handling_time>3</g:max_handling_time><g:min_transit_time>4</g:min_transit_time><g:max_transit_time>8</g:max_transit_time></g:shipping></item>\n")
its = [item(p["id"], p["name"], p["desc"], BASE + f"p/{p['id']}.html", [BASE + f"img/p/{p['img']}-{i}.webp" for i in range(1, p["n"] + 1)], p["price"], "Craft Kits > " + p["cat"]) for p in P]
its += [item(k["id"], k["name"], k["name"] + ": " + " + ".join(BY[x]["name"] for x in k["items"]) + ". A craft gift bundle with free US shipping.", BASE + f"k/{k['id']}.html",
             [BASE + f"img/p/{BY[x]['img']}-1.webp" for x in k["items"]], k["price"], "Craft Kits > Bundles") for k in K]
write("feed.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0"><channel><title>Blue Rose — Craft Studio</title><link>' + BASE + '</link><description>Embroidery and crochet kits</description>\n' + "".join(its) + "</channel></rss>\n")
print("ok", len(P), "produtos")
