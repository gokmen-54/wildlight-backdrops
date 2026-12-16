import os
import json
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_BASE = "https://gokmen-54.github.io/wildlight-backdrops/atelier"
ETSY_SHOP = "https://wildlightbackdrops.etsy.com"

LOGO_SVG = """<svg width="28" height="28" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg" style="vertical-align:middle;margin-right:8px;">
  <rect x="2" y="2" width="28" height="28" rx="7" stroke="#c2410c" stroke-width="2.2"/>
  <path d="M9 10L16 23L23 10" stroke="#1c1917" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="16" cy="9.5" r="2" fill="#c2410c"/>
</svg>"""

PRODUCTS = [
    {
        "id": 1,
        "slug": "minimalist-bauhaus-heavyweight-hoodie",
        "name": "Bauhaus Horizon Heavyweight Hoodie",
        "cat": "apparel-hoodies",
        "cat_label": "Apparel & Hoodies",
        "price": 54.00,
        "img": "design_hoodie_minimalist.jpg",
        "variants": ["S / Sand", "M / Sand", "L / Sand", "XL / Charcoal"],
        "desc": "420gsm organic cotton fleece with subtle tonal architectural embroidery. Tailored relaxed fit.",
        "kw": "minimalist bauhaus heavyweight hoodie, organic cotton streetwear hoodie, aesthetic studio sweatshirt",
        "etsy": ETSY_SHOP,
    },
    {
        "id": 2,
        "slug": "booktok-cozy-reader-washed-tee",
        "name": "Cozy Reader Botanical Washed Tee",
        "cat": "apparel-hoodies",
        "cat_label": "Apparel & Hoodies",
        "price": 32.00,
        "img": "tee_booktok_cozy.jpg",
        "variants": ["S / Washed Charcoal", "M / Washed Charcoal", "L / Washed Charcoal", "XL / Cream"],
        "desc": "Ultra-soft garment-dyed oversized t-shirt featuring fine-line open book & botanical studio art.",
        "kw": "booktok oversized t-shirt, cozy reader botanical tee, minimalist book lover shirt",
        "etsy": "https://www.etsy.com/listing/4542040422/the-introvert-society-png-introvert",
    },
    {
        "id": 3,
        "slug": "automation-engineer-circuit-sweatshirt",
        "name": "Systems & Circuitry Engineer Crewneck",
        "cat": "apparel-hoodies",
        "cat_label": "Apparel & Hoodies",
        "price": 48.00,
        "img": "tee_plc_engineer.jpg",
        "variants": ["M / Deep Navy", "L / Deep Navy", "XL / Black", "2XL / Black"],
        "desc": "Heavyweight 380gsm crewneck sweatshirt with minimalist geometric waveform emblem for engineers & makers.",
        "kw": "plc automation engineer sweatshirt, minimalist tech crewneck, industrial engineer gift apparel",
        "etsy": ETSY_SHOP,
    },
    {
        "id": 4,
        "slug": "architectural-sun-arch-gallery-canvas",
        "name": "Architectural Sun Arch Gallery Canvas",
        "cat": "wall-art-canvas",
        "cat_label": "Wall Art & Canvas",
        "price": 89.00,
        "img": "design_canvas_arch.jpg",
        "variants": ["16x20 in / Walnut Frame", "24x36 in / Walnut Frame", "24x36 in / Gallery Wrap"],
        "desc": "Museum-grade archival matte canvas stretched on kiln-dried pine with solid walnut float frame.",
        "kw": "japandi architectural wall art canvas, minimalist terracotta arch print, framed living room canvas",
        "etsy": ETSY_SHOP,
    },
    {
        "id": 5,
        "slug": "bauhaus-botanical-gold-framed-canvas",
        "name": "Bauhaus Botanical Gold Gallery Print",
        "cat": "wall-art-canvas",
        "cat_label": "Wall Art & Canvas",
        "price": 94.00,
        "img": "canvas_botanical_gold.jpg",
        "variants": ["18x24 in / Walnut Frame", "24x36 in / Walnut Frame", "30x40 in / Oak Frame"],
        "desc": "Warm Scandinavian-inspired geometric & botanical archival print engineered to elevate modern interiors.",
        "kw": "modern bauhaus botanical canvas, scandinavian framed wall art, minimalist credenza decor",
        "etsy": ETSY_SHOP,
    },
    {
        "id": 6,
        "slug": "topographic-contour-extended-desk-mat",
        "name": "Topographic Contour Extended Desk Mat",
        "cat": "desk-mats-tech",
        "cat_label": "Desk Mats & Tech",
        "price": 38.00,
        "img": "design_deskmat_topo.jpg",
        "variants": ["900x400mm / Matte Obsidian", "800x300mm / Matte Obsidian"],
        "desc": "Anti-fray stitched edges, 4mm high-density neoprene base, micro-weave surface for mechanical keyboards.",
        "kw": "topographic extended desk mat, minimalist mechanical keyboard pad, dark academia workspace mat",
        "etsy": ETSY_SHOP,
    },
    {
        "id": 7,
        "slug": "terracotta-stoneware-studio-mug",
        "name": "Atelier Speckled Stoneware Mug (15oz)",
        "cat": "mugs-tote-bags",
        "cat_label": "Mugs & Totes",
        "price": 24.00,
        "img": "mug_ceramic_minimal.jpg",
        "variants": ["15oz / Terracotta Rim", "11oz / Matte Cream"],
        "desc": "Dishwasher-safe matte ceramic stoneware mug crafted for architectural studio desks & slow mornings.",
        "kw": "minimalist ceramic studio mug, matte terracotta stoneware mug, aesthetic architect coffee mug",
        "etsy": ETSY_SHOP,
    },
    {
        "id": 8,
        "slug": "organic-canvas-architectural-tote-bag",
        "name": "Heavyweight Organic Canvas Studio Tote",
        "cat": "mugs-tote-bags",
        "cat_label": "Mugs & Totes",
        "price": 29.00,
        "img": "tote_canvas_editorial.jpg",
        "variants": ["Natural Ecru / 12oz Cotton", "Washed Black / 12oz Cotton"],
        "desc": "Reinforced cross-stitched straps, interior pocket, and crisp architectural arch screen print.",
        "kw": "organic cotton canvas tote bag, minimalist architectural book tote, heavy duty aesthetic tote",
        "etsy": ETSY_SHOP,
    },
]

CATEGORIES = {
    "apparel-hoodies": {
        "title": "Minimalist Heavyweight Hoodies, BookTok Tees & Engineer Crewnecks",
        "h1": "Minimalist Studio Apparel & Heavyweight Hoodies",
        "desc": "Shop heavyweight organic cotton hoodies, oversized BookTok reader t-shirts, and clean geometric engineer sweatshirts. Worldwide Printify fulfillment via Etsy checkout.",
        "kw": "minimalist heavyweight hoodie, booktok oversized t-shirt, engineer crewneck sweatshirt, aesthetic streetwear pod",
        "hero_img": "design_hoodie_minimalist.jpg",
    },
    "wall-art-canvas": {
        "title": "Japandi & Bauhaus Framed Gallery Canvas Wall Art",
        "h1": "Museum-Grade Architectural & Botanical Canvas Prints",
        "desc": "Transform living rooms and executive studios with walnut-framed Japandi, Bauhaus, and minimalist architectural canvas wall art.",
        "kw": "japandi wall art canvas, bauhaus framed canvas print, minimalist living room decor, architectural canvas",
        "hero_img": "canvas_botanical_gold.jpg",
    },
    "desk-mats-tech": {
        "title": "Topographic & Minimalist Extended Mechanical Keyboard Desk Mats",
        "h1": "Extended Topographic Desk Mats for Clean Setups",
        "desc": "Upgrade your desk setup with 900x400mm stitched-edge topographic contour desk mats engineered for mechanical keyboards and productivity.",
        "kw": "extended topographic desk mat, minimalist desk pad 900x400, mechanical keyboard mat, dark workspace setup",
        "hero_img": "design_deskmat_topo.jpg",
    },
    "mugs-tote-bags": {
        "title": "Minimalist Ceramic Studio Mugs & Heavyweight Organic Canvas Tote Bags",
        "h1": "Stoneware Studio Mugs & Organic Canvas Totes",
        "desc": "Everyday architectural lifestyle essentials: 15oz matte stoneware mugs and 12oz organic cotton book totes shipped worldwide.",
        "kw": "minimalist ceramic mug 15oz, stoneware coffee mug, organic canvas book tote bag, aesthetic studio gift",
        "hero_img": "tote_canvas_editorial.jpg",
    },
}


def shared_styles():
    return """
    *{box-sizing:border-box;margin:0;padding:0;}
    body{font-family:'Inter',sans-serif;background:#faf8f5;color:#1c1917;line-height:1.6;}
    .top-bar{background:#1c1917;color:#f5f5f4;font-size:12px;padding:8px 24px;text-align:center;font-weight:600;letter-spacing:0.4px;}
    .nav{background:rgba(250,248,245,0.94);backdrop-filter:blur(10px);border-bottom:1px solid #e7e5e4;position:sticky;top:0;z-index:900;padding:14px 24px;}
    .nav-in{max-width:1240px;margin:0 auto;display:flex;justify-content:space-between;align-items:center;gap:16px;}
    .brand{display:flex;align-items:center;text-decoration:none;color:#1c1917;font-family:'Cormorant Garamond',serif;font-size:24px;font-weight:700;letter-spacing:1.4px;}
    .nav-links{display:flex;gap:22px;align-items:center;flex-wrap:wrap;}
    .nav-links a{color:#57534e;text-decoration:none;font-size:13px;font-weight:600;transition:color .2s;}
    .nav-links a:hover{color:#c2410c;}
    .bag-btn{background:#1c1917;color:#fff;border:none;padding:10px 18px;border-radius:10px;font-size:13px;font-weight:700;cursor:pointer;}
    .wrap{max-width:1240px;margin:0 auto;padding:0 24px;}
    .btn{display:inline-block;background:#c2410c;color:#fff;border:none;padding:13px 24px;border-radius:10px;font-weight:700;font-size:14px;text-decoration:none;cursor:pointer;text-align:center;}
    .btn:hover{background:#9a3412;}
    .grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(275px,1fr));gap:26px;margin:32px 0;}
    .card{background:#fff;border:1px solid #e7e5e4;border-radius:18px;overflow:hidden;display:flex;flex-direction:column;transition:transform .2s,box-shadow .2s;}
    .card:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(0,0,0,0.07);}
    .card img{width:100%;height:260px;object-fit:cover;}
    .c-body{padding:20px;flex:1;display:flex;flex-direction:column;justify-content:space-between;}
    select{width:100%;padding:9px 12px;border-radius:8px;border:1px solid #d6d3d1;background:#fafaf9;font-size:12.5px;margin:10px 0 14px;}
    footer{background:#1c1917;color:#d6d3d1;padding:56px 24px 32px;margin-top:72px;}
    .f-grid{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:36px;}
    footer a{color:#a8a29e;text-decoration:none;font-size:13px;display:block;margin-bottom:8px;}
    footer a:hover{color:#fff;}
    @media(max-width:860px){.nav-links{display:none;}}
    """


def shared_footer(prefix="."):
    return f"""
    <footer>
      <div class="f-grid">
        <div>
          <div style="font-family:'Cormorant Garamond',serif;font-size:22px;font-weight:700;color:#fff;letter-spacing:1.2px;margin-bottom:10px;">VELORA ATELIER</div>
          <p style="font-size:13px;color:#a8a29e;">Original minimalist apparel, archival canvas wall art, and desk accessories crafted for global print-on-demand fulfillment via Etsy &amp; Printify.</p>
        </div>
        <div>
          <div style="font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:#fb923c;margin-bottom:12px;">Shop Collections</div>
          <a href="{prefix}/apparel-hoodies/">Apparel &amp; Heavyweight Hoodies</a>
          <a href="{prefix}/wall-art-canvas/">Architectural Wall Art &amp; Canvas</a>
          <a href="{prefix}/desk-mats-tech/">Topographic Extended Desk Mats</a>
          <a href="{prefix}/mugs-tote-bags/">Stoneware Mugs &amp; Organic Totes</a>
        </div>
        <div>
          <div style="font-size:11.5px;font-weight:700;text-transform:uppercase;letter-spacing:1px;color:#fb923c;margin-bottom:12px;">Trusted Checkout</div>
          <p style="font-size:13px;color:#a8a29e;margin-bottom:12px;">All physical orders are securely processed through our 5.0★ rated Etsy shop and fulfilled worldwide via Printify.</p>
          <a href="{ETSY_SHOP}" target="_blank" style="color:#fbbf24;font-weight:700;">Visit Official Etsy Storefront →</a>
        </div>
      </div>
      <div style="max-width:1240px;margin:32px auto 0;padding-top:20px;border-top:1px solid #292524;display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;font-size:12px;color:#78716c;">
        <span>© 2026 VELORA ATELIER • Global POD Collection</span>
        <a href="{prefix}/../index.html" style="display:inline;color:#38bdf8;">Wildlight Digital Studio →</a>
      </div>
    </footer>"""


def build_product_cards(items, img_prefix="assets"):
    cards = []
    for p in items:
        opts = "".join([f"<option>{v}</option>" for v in p["variants"]])
        cards.append(f"""
        <article class="card" data-cat="{p['cat']}">
          <img src="{img_prefix}/{p['img']}" alt="{p['name']} — {p['kw']}" loading="lazy" />
          <div class="c-body">
            <div>
              <span style="font-size:11px;font-weight:800;text-transform:uppercase;letter-spacing:0.8px;color:#c2410c;">{p['cat_label']}</span>
              <h3 style="font-size:17.5px;margin:4px 0 6px;">{p['name']}</h3>
              <p style="font-size:13px;color:#57534e;">{p['desc']}</p>
            </div>
            <div>
              <select id="var-{p['id']}">{opts}</select>
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
                <strong style="font-size:20px;">${p['price']:.2f}</strong>
                <span style="font-size:11px;color:#15803d;background:#dcfce7;padding:3px 9px;border-radius:999px;font-weight:700;">Global Printify Ship</span>
              </div>
              <div style="display:flex;gap:8px;">
                <button class="btn" style="flex:1;padding:11px 12px;font-size:13px;" onclick="addToBag({p['id']})">Add to Bag</button>
                <a href="{p['etsy']}" target="_blank" rel="noopener" style="padding:11px 14px;border-radius:10px;border:1px solid #d6d3d1;text-decoration:none;color:#1c1917;font-size:12.5px;font-weight:700;">Etsy →</a>
              </div>
            </div>
          </div>
        </article>""")
    return "".join(cards)


def bag_drawer_js(items):
    js_items = json.dumps([{"id": p["id"], "name": p["name"], "price": p["price"], "etsy": p["etsy"]} for p in items])
    return f"""
    <div id="bagBg" onclick="if(event.target===this)toggleBag(false)" style="display:none;position:fixed;inset:0;background:rgba(0,0,0,0.45);z-index:2000;justify-content:flex-end;">
      <div style="width:100%;max-width:400px;background:#fff;height:100%;padding:24px;display:flex;flex-direction:column;">
        <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:1px solid #e7e5e4;">
          <h3 style="font-family:'Cormorant Garamond',serif;font-size:26px;">Your Atelier Bag</h3>
          <button onclick="toggleBag(false)" style="border:none;background:none;font-size:20px;cursor:pointer;">✕</button>
        </div>
        <div id="bagList" style="flex:1;overflow-y:auto;padding:14px 0;"></div>
        <div style="border-top:1px solid #e7e5e4;padding-top:16px;">
          <div style="display:flex;justify-content:space-between;font-weight:800;font-size:18px;margin-bottom:12px;"><span>Subtotal</span><span id="bagSub">$0.00</span></div>
          <a href="{ETSY_SHOP}" target="_blank" rel="noopener" class="btn" style="width:100%;">Complete Secure Checkout on Etsy →</a>
        </div>
      </div>
    </div>
    <script>
    const ATELIER_PRODS = {js_items};
    let bag = [];
    function toggleBag(o){{ document.getElementById('bagBg').style.display = o ? 'flex' : 'none'; }}
    function addToBag(id){{
      const p = ATELIER_PRODS.find(x => x.id === id);
      const sel = document.getElementById('var-' + id);
      const v = sel ? sel.value : 'Standard';
      const ex = bag.find(x => x.id === id && x.v === v);
      if(ex) ex.q++; else bag.push({{...p, v, q:1}});
      renderBag(); toggleBag(true);
    }}
    function renderBag(){{
      const cnt = bag.reduce((s,i)=>s+i.q,0);
      const sub = bag.reduce((s,i)=>s+i.q*i.price,0);
      const cEl = document.getElementById('bagCnt'); if(cEl) cEl.textContent = cnt;
      document.getElementById('bagSub').textContent = '$' + sub.toFixed(2);
      document.getElementById('bagList').innerHTML = bag.map(i => `<div style="display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid #f5f5f4;font-size:13.5px;"><div><strong>${{i.q}}x ${{i.name}}</strong><div style="font-size:11.5px;color:#78716c;">${{i.v}}</div></div><strong>$${{(i.q*i.price).toFixed(2)}}</strong></div>`).join('');
    }}
    </script>"""


def build_home():
    cards = build_product_cards(PRODUCTS, "assets")
    schema_list = json.dumps({
        "@context": "https://schema.org",
        "@type": "Store",
        "name": "VELORA ATELIER",
        "url": SITE_BASE + "/",
        "description": "Global minimalist apparel, heavyweight hoodies, Japandi canvas wall art, extended topographic desk mats, and stoneware studio mugs.",
        "image": SITE_BASE + "/assets/design_hoodie_minimalist.jpg",
    })
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>VELORA ATELIER | Minimalist Heavyweight Hoodies, Canvas Wall Art &amp; Extended Desk Mats</title>
  <meta name="description" content="Shop original minimalist heavyweight hoodies, BookTok oversized tees, Japandi canvas wall art, topographic desk mats, and stoneware studio mugs. Worldwide Printify fulfillment." />
  <meta name="keywords" content="minimalist heavyweight hoodie, booktok oversized t-shirt, topographic extended desk mat, japandi framed canvas wall art, minimalist stoneware mug, organic canvas tote bag, velora atelier" />
  <link rel="canonical" href="{SITE_BASE}/" />
  <meta property="og:title" content="VELORA ATELIER | Global Minimalist Apparel &amp; Studio Objects" />
  <meta property="og:description" content="Elevated heavyweight hoodies, museum-grade canvas art, topographic desk mats, and ceramic studio goods shipped worldwide." />
  <meta property="og:image" content="{SITE_BASE}/assets/design_hoodie_minimalist.jpg" />
  <meta property="og:url" content="{SITE_BASE}/" />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <script type="application/ld+json">{schema_list}</script>
  <style>{shared_styles()}
    .hero{{background:linear-gradient(120deg,#1c1917 0%,#292524 100%);color:#fff;padding:64px 24px;}}
    .hero-in{{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:1.1fr 0.9fr;gap:44px;align-items:center;}}
    .hero h1{{font-family:'Cormorant Garamond',serif;font-size:clamp(38px,5vw,62px);line-height:1.05;margin:14px 0 18px;}}
    .hero img{{width:100%;height:410px;object-fit:cover;border-radius:20px;box-shadow:0 24px 60px rgba(0,0,0,0.4);}}
    .tabs{{display:flex;gap:10px;flex-wrap:wrap;margin-top:36px;}}
    .tab{{background:#fff;border:1px solid #d6d3d1;padding:9px 18px;border-radius:999px;font-size:13px;font-weight:700;cursor:pointer;}}
    .tab.active{{background:#1c1917;color:#fff;border-color:#1c1917;}}
    @media(max-width:860px){{.hero-in{{grid-template-columns:1fr;}}}}
  </style>
</head>
<body>
  <div class="top-bar">WORLDWIDE PRINTIFY FULFILLMENT • MUSEUM-GRADE MATERIALS • 5.0★ TRUSTED ETSY CHECKOUT</div>
  <nav class="nav"><div class="nav-in">
    <a href="./index.html" class="brand">{LOGO_SVG}VELORA ATELIER</a>
    <div class="nav-links">
      <a href="./apparel-hoodies/">Hoodies &amp; Tees</a>
      <a href="./wall-art-canvas/">Wall Art &amp; Canvas</a>
      <a href="./desk-mats-tech/">Desk Mats</a>
      <a href="./mugs-tote-bags/">Mugs &amp; Totes</a>
    </div>
    <button class="bag-btn" onclick="toggleBag(true)">Bag (<span id="bagCnt">0</span>)</button>
  </div></nav>
  <section class="hero"><div class="hero-in">
    <div>
      <span style="font-size:11.5px;font-weight:800;letter-spacing:1.4px;text-transform:uppercase;color:#fb923c;">ARCHITECTURAL APPAREL &amp; STUDIO OBJECTS</span>
      <h1>Objects &amp; Apparel Shaped by Clean Form.</h1>
      <p style="color:#d6d3d1;font-size:16px;margin-bottom:26px;">Heavyweight organic cotton hoodies, BookTok washed tees, walnut-framed Bauhaus canvas prints, and topographic extended desk mats — printed to order and shipped globally.</p>
      <div style="display:flex;gap:12px;flex-wrap:wrap;">
        <a href="#catalog" class="btn">Shop Collection ↓</a>
        <a href="{ETSY_SHOP}" target="_blank" rel="noopener" style="padding:13px 22px;border-radius:10px;border:1px solid rgba(255,255,255,0.28);color:#fff;text-decoration:none;font-weight:700;font-size:14px;">Etsy Official Store →</a>
      </div>
    </div>
    <img src="assets/canvas_botanical_gold.jpg" alt="VELORA ATELIER Architectural Wall Art and Studio Collection" />
  </div></section>
  <main class="wrap" id="catalog">
    <div class="tabs">
      <button class="tab active" onclick="filterCat('all',this)">All Objects (8)</button>
      <button class="tab" onclick="filterCat('apparel-hoodies',this)">Hoodies &amp; Tees (3)</button>
      <button class="tab" onclick="filterCat('wall-art-canvas',this)">Wall Art &amp; Canvas (2)</button>
      <button class="tab" onclick="filterCat('desk-mats-tech',this)">Desk Mats (1)</button>
      <button class="tab" onclick="filterCat('mugs-tote-bags',this)">Mugs &amp; Totes (2)</button>
    </div>
    <div class="grid" id="pGrid">{cards}</div>
  </main>
  {shared_footer(".")}
  {bag_drawer_js(PRODUCTS)}
  <script>
  function filterCat(c,b){{
    document.querySelectorAll('.tab').forEach(x=>x.classList.remove('active')); b.classList.add('active');
    document.querySelectorAll('#pGrid .card').forEach(card=>{{
      card.style.display = (c==='all' || card.dataset.cat===c) ? 'flex' : 'none';
    }});
  }}
  </script>
</body></html>"""
    with open(os.path.join(BASE_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_category(slug, info):
    cat_dir = os.path.join(BASE_DIR, slug)
    os.makedirs(cat_dir, exist_ok=True)
    items = [p for p in PRODUCTS if p["cat"] == slug]
    cards = build_product_cards(items, "../assets")
    faq_schema = json.dumps({
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": f"How are {info['h1']} printed and shipped?", "acceptedAnswer": {"@type": "Answer", "text": "Every item is printed on demand via Printify's US and EU production partners and shipped directly with tracking via our verified Etsy storefront checkout."}},
        ]
    })
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{info['title']} | VELORA ATELIER</title>
  <meta name="description" content="{info['desc']}" />
  <meta name="keywords" content="{info['kw']}" />
  <link rel="canonical" href="{SITE_BASE}/{slug}/" />
  <meta property="og:title" content="{info['title']}" />
  <meta property="og:description" content="{info['desc']}" />
  <meta property="og:image" content="{SITE_BASE}/assets/{info['hero_img']}" />
  <link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@600;700&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <script type="application/ld+json">{faq_schema}</script>
  <style>{shared_styles()}</style>
</head>
<body>
  <div class="top-bar">WORLDWIDE PRINTIFY FULFILLMENT • 5.0★ TRUSTED ETSY CHECKOUT</div>
  <nav class="nav"><div class="nav-in">
    <a href="../index.html" class="brand">{LOGO_SVG}VELORA ATELIER</a>
    <div class="nav-links">
      <a href="../apparel-hoodies/">Hoodies &amp; Tees</a>
      <a href="../wall-art-canvas/">Wall Art &amp; Canvas</a>
      <a href="../desk-mats-tech/">Desk Mats</a>
      <a href="../mugs-tote-bags/">Mugs &amp; Totes</a>
    </div>
    <button class="bag-btn" onclick="toggleBag(true)">Bag (<span id="bagCnt">0</span>)</button>
  </div></nav>
  <main class="wrap" style="padding-top:48px;">
    <a href="../index.html" style="color:#c2410c;font-size:13px;font-weight:700;text-decoration:none;">← All Velora Atelier Collections</a>
    <h1 style="font-family:'Cormorant Garamond',serif;font-size:clamp(34px,4.5vw,52px);margin:10px 0 12px;">{info['h1']}</h1>
    <p style="color:#57534e;max-width:720px;font-size:15.5px;">{info['desc']}</p>
    <div class="grid">{cards}</div>
  </main>
  {shared_footer("..")}
  {bag_drawer_js(PRODUCTS)}
</body></html>"""
    with open(os.path.join(cat_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


if __name__ == "__main__":
    build_home()
    for s, inf in CATEGORIES.items():
        build_category(s, inf)
    print("Built Velora Atelier home + 4 category SEO pages.")
