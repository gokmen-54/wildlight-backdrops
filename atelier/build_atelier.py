import os
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SITE_BASE = "https://gokmen-54.github.io/wildlight-backdrops/atelier"
ETSY_SHOP = "https://wildlightbackdrops.etsy.com"

LOGO_SVG = """<svg width="30" height="30" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg" style="vertical-align:middle;margin-right:8px;">
  <rect x="2" y="2" width="28" height="28" rx="8" fill="#ff6000"/>
  <path d="M9 10L16 23L23 10" stroke="#ffffff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="16" cy="9.5" r="2" fill="#fde047"/>
</svg>"""

PRODUCTS = [
    {"id": 49, "slug": "electrical-plc-engineering-excel-calculator", "name": "Electrical & PLC Engineering Excel Pro Calculator Suite", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 11.99, "old_price": 19.99, "rating": 5.0, "reviews": 48, "sold": "Instant XLSX", "badge": "Q1 #1 PRO PICK", "img": "https://i.etsystatic.com/21583097/r/il/590151/9060230953/il_794xN.9060230953_2a4k.jpg", "variants": ["Pro Excel Suite / Instant"], "desc": "Automated cable sizing, voltage drop, kVAR harmonic compensation, and PLC I/O engineering workbook.", "kw": "electrical engineering excel calculator, plc panel design spreadsheet, voltage drop tool", "etsy": "https://www.etsy.com/listing/4636452728/electrical-plc-engineering-excel"},
    {"id": 14, "slug": "executive-office-zoom-backgrounds-pack", "name": "Executive Office Zoom & Teams Virtual Background Pack", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 9.5, "old_price": 14.6, "rating": 5.0, "reviews": 28, "sold": "8+ Etsy sales", "badge": "REMOTE WORK", "img": "assets/minimal_concrete.jpg", "variants": ["16:9 HD Pack / Instant Download"], "desc": "Architectural home office & boardroom virtual backgrounds for Zoom, Teams, and Google Meet.", "kw": "office zoom virtual background, professional teams backdrop, luxury home office zoom", "etsy": "https://www.etsy.com/listing/4300878794/office-digital-backdrops-premium-office"},
    {"id": 46, "slug": "bookstagram-aesthetic-reels-bundle", "name": "Bookstagram & BookTok Faceless Aesthetic Reels Bundle", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 9.5, "old_price": 14.6, "rating": 5.0, "reviews": 33, "sold": "Instant Access", "badge": "Q1 CREATOR HIT", "img": "https://i.etsystatic.com/21583097/r/il/cc04a6/7155085144/il_794xN.7155085144_kvwi.jpg", "variants": ["4K Vertical Video Pack"], "desc": "Cozy coffee, candles, and reading nook vertical reels for Bookstagram & BookTok creators.", "kw": "bookstagram reels bundle, booktok faceless videos, aesthetic reader content", "etsy": "https://www.etsy.com/listing/4360870364/bookstagram-reels-aesthetic-book-reels"},
    {"id": 51, "slug": "basketball-sports-arena-backdrops", "name": "Basketball Arena Spotlight Sports Photography Backdrops", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 8.9, "old_price": 13.7, "rating": 4.9, "reviews": 38, "sold": "Instant ZIP", "badge": "IN-SEASON SPORTS", "img": "https://i.etsystatic.com/21583097/r/il/8c7bf0/6837538220/il_794xN.6837538220_bu68.jpg", "variants": ["8K Sports Composite Pack"], "desc": "Dramatic stadium spotlight and smoky court basketball athlete portrait composite backgrounds.", "kw": "basketball digital backdrop, sports photography composite background", "etsy": "https://www.etsy.com/listing/4300523061/basketball-digital-backdrops-for-sports"},
    {"id": 50, "slug": "50-angel-wings-maternity-backdrops", "name": "50 Angel Wings Fine Art Maternity Digital Backdrops", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 9.5, "old_price": 14.6, "rating": 5.0, "reviews": 53, "sold": "50 Scenes", "badge": "50 SCENES • <$10", "img": "https://i.etsystatic.com/21583097/r/il/338bfa/6837594542/il_794xN.6837594542_os16.jpg", "variants": ["50 High-Res Backdrops"], "desc": "Ethereal angel wings fine-art maternity and portrait composite bundle in 300 DPI.", "kw": "angel wings digital backdrop, maternity fine art photoshop background", "etsy": "https://www.etsy.com/listing/4300532142/50-angel-wings-backdrops-digital"},
    {"id": 15, "slug": "old-master-maternity-fine-art-backdrops", "name": "Old Master Fine Art Maternity & Portrait Backdrop Vault", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 8.9, "old_price": 13.7, "rating": 5.0, "reviews": 41, "sold": "9+ Etsy sales", "badge": "FINE ART", "img": "assets/renaissance_canvas.jpg", "variants": ["300 DPI Studio Pack"], "desc": "Painterly Renaissance canvas textures for maternity, newborn, bridal, and graduation portraits.", "kw": "old master maternity digital backdrop, fine art portrait background, newborn backdrop", "etsy": "https://www.etsy.com/listing/4300972172/old-master-backdrop-maternity-digital"},
    {"id": 48, "slug": "25-floral-staircase-digital-backdrops", "name": "25 Grand Floral Staircase Studio Backdrop Collection", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 9.9, "old_price": 15.2, "rating": 5.0, "reviews": 42, "sold": "25 Scenes", "badge": "25 SCENES • <$10", "img": "https://i.etsystatic.com/21583097/r/il/a44932/6838099282/il_794xN.6838099282_146s.jpg", "variants": ["25 High-Res JPEGs"], "desc": "25 grand architectural floral staircase scenes for prom, quinceanera, bridal, and maternity edits.", "kw": "floral staircase digital backdrop, quinceanera photoshop background", "etsy": "https://www.etsy.com/listing/4300632604/25-floral-staircase-backdrop-digital"},
    {"id": 47, "slug": "floral-decoration-wedding-backdrop", "name": "Romantic Floral Arch Wedding & Portrait Backdrop", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 8.5, "old_price": 13.0, "rating": 4.9, "reviews": 25, "sold": "Instant ZIP", "badge": "SPRING BRIDAL", "img": "https://i.etsystatic.com/21583097/r/il/6b19cc/7116856561/il_794xN.7116856561_ftx6.jpg", "variants": ["300 DPI Studio Pack"], "desc": "Lush floral decoration photography backdrop ideal for bridal, maternity, and spring sessions.", "kw": "floral decoration digital backdrop, wedding portrait photoshop background", "etsy": "https://www.etsy.com/listing/4344319284/floral-decoration-backdrop-maternity"},
    {"id": 52, "slug": "stadium-podium-sports-backdrop", "name": "Championship Stadium Podium Sports Composite Backdrop", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 8.9, "old_price": 13.7, "rating": 5.0, "reviews": 31, "sold": "Instant ZIP", "badge": "IN-SEASON SPORTS", "img": "https://i.etsystatic.com/21583097/r/il/d23157/6837484760/il_794xN.6837484760_e7m9.jpg", "variants": ["8K Stadium Pack"], "desc": "Epic floodlit stadium tunnel and championship podium backdrop for youth & senior athlete portraits.", "kw": "stadium sports digital backdrop, athlete portrait composite background", "etsy": "https://www.etsy.com/listing/4300511693/podium-stadium-backdrop-firework-themed"},
    {"id": 5, "slug": "booked-and-unbothered-booktok-tee", "name": "Booked & Unbothered BookTok Cozy Reading Tee", "cat": "apparel-hoodies", "cat_label": "T-Shirts", "price": 4.99, "old_price": 8.9, "rating": 4.9, "reviews": 46, "sold": "190+ sold", "badge": "INSTANT DTF • BOOKTOK", "img": "https://i.etsystatic.com/21583097/r/il/37e8fc/8331235501/il_794xN.8331235501_6iue.jpg", "variants": ["S / Cream", "M / Cream", "L / Sand", "Instant DTF PNG"], "desc": "Aesthetic BookTok reading graphic t-shirt & ready-to-press 300 DPI sublimation transfer.", "kw": "booked and unbothered shirt, booktok reading t-shirt, book lover gift tee", "etsy": "https://www.etsy.com/listing/4542011988/booked-and-unbothered-png-book-lover"},
    {"id": 21, "slug": "introvert-society-booktok-tee", "name": "The Introvert Society Cozy Reader Graphic Tee", "cat": "apparel-hoodies", "cat_label": "T-Shirts", "price": 5.49, "old_price": 9.5, "rating": 5.0, "reviews": 52, "sold": "220+ sold", "badge": "INSTANT DTF • BOOKTOK", "img": "https://i.etsystatic.com/21583097/r/il/5ff06a/8331439327/il_794xN.8331439327_f4cq.jpg", "variants": ["S / Cream", "M / Cream", "L / Sand", "Instant DTF PNG"], "desc": "Trending BookTok introvert reader t-shirt and 300 DPI ready-to-press DTF sublimation transfer.", "kw": "introvert society shirt, booktok reader tee, introvert book lover gift", "etsy": "https://www.etsy.com/listing/4542040422/the-introvert-society-png-introvert"},
    {"id": 10, "slug": "topographic-contour-extended-desk-mat", "name": "Topographic Contour Extended Desk Mat (900x400mm)", "cat": "desk-mats-tech", "cat_label": "Desk Mats & Tech", "price": 34.9, "old_price": 58.0, "rating": 4.9, "reviews": 205, "sold": "1.1k+ sold", "badge": "FLASH DEAL", "img": "assets/topographic-contour-extended-desk-mat.jpg", "variants": ["900x400mm / Matte Obsidian", "800x300mm / Matte Obsidian"], "desc": "Anti-fray stitched edges, 4mm high-density neoprene base, micro-weave surface for mechanical keyboards.", "kw": "topographic extended desk mat, minimalist mechanical keyboard pad, dark workspace desk mat", "etsy": ETSY_SHOP},
    {"id": 31, "slug": "japanese-wave-extended-desk-mat", "name": "Japanese Great Wave Indigo Extended Desk Mat (900x400mm)", "cat": "desk-mats-tech", "cat_label": "Desk Mats & Tech", "price": 34.9, "old_price": 60.0, "rating": 5.0, "reviews": 184, "sold": "920+ sold", "badge": "BESTSELLER", "img": "assets/japanese-wave-extended-desk-mat.jpg", "variants": ["900x400mm / Indigo Wave", "800x300mm / Indigo Wave"], "desc": "4mm plush neoprene, stitched anti-fray edges, crisp indigo Japanese wave artwork for mechanical keyboards.", "kw": "japanese wave extended desk mat, 900x400mm keyboard pad, indigo desk mat", "etsy": ETSY_SHOP},
    {"id": 32, "slug": "sage-botanical-linen-desk-mat", "name": "Sage Botanical Minimalist Linen Desk Mat (900x400mm)", "cat": "desk-mats-tech", "cat_label": "Desk Mats & Tech", "price": 34.9, "old_price": 55.0, "rating": 4.9, "reviews": 129, "sold": "610+ sold", "badge": "COZY SETUP", "img": "assets/sage-botanical-linen-desk-mat.jpg", "variants": ["900x400mm / Sage Linen", "800x300mm / Sage Linen"], "desc": "Soft sage green botanical line-art extended desk mat engineered for calm, sunlit oak workspaces.", "kw": "sage green desk mat, botanical minimalist keyboard mat, aesthetic office desk pad", "etsy": ETSY_SHOP},
    {"id": 33, "slug": "cyberpunk-synthwave-grid-desk-mat", "name": "Cyberpunk Synthwave Neon Grid Coding Desk Mat (900x400mm)", "cat": "desk-mats-tech", "cat_label": "Desk Mats & Tech", "price": 34.9, "old_price": 63.0, "rating": 4.9, "reviews": 147, "sold": "730+ sold", "badge": "GAMER & DEV", "img": "assets/cyberpunk-synthwave-grid-desk-mat.jpg", "variants": ["900x400mm / Neon Wireframe", "800x300mm / Neon Wireframe"], "desc": "Dark charcoal synthwave cyan and amber wireframe desk pad with smooth low-friction mouse glide.", "kw": "cyberpunk grid desk mat, synthwave gaming mouse pad, developer setup desk mat", "etsy": ETSY_SHOP},
    {"id": 38, "slug": "one-more-chapter-booktok-mug", "name": "One More Chapter Warm Oat BookTok Ceramic Mug (15oz)", "cat": "mugs-tote-bags", "cat_label": "Mugs & Drinkware", "price": 21.9, "old_price": 35.0, "rating": 5.0, "reviews": 134, "sold": "670+ sold", "badge": "READER FAV", "img": "assets/one-more-chapter-booktok-mug.jpg", "variants": ["15oz / Warm Oat", "11oz / Warm Oat"], "desc": "Cozy speckled oatmeal stoneware mug with minimalist serif 'One More Chapter' typography.", "kw": "one more chapter mug, booktok reader coffee mug, cozy book lover gift", "etsy": ETSY_SHOP},
    {"id": 35, "slug": "sage-botanical-stoneware-mug", "name": "Sage Speckled Botanical Etched Stoneware Mug (15oz)", "cat": "mugs-tote-bags", "cat_label": "Mugs & Drinkware", "price": 21.9, "old_price": 37.0, "rating": 5.0, "reviews": 112, "sold": "540+ sold", "badge": "PINTEREST HIT", "img": "assets/sage-botanical-stoneware-mug.jpg", "variants": ["15oz / Matte Sage", "11oz / Matte Sage"], "desc": "Earthy matte sage ceramic mug with delicate botanical fern etching, dishwasher & microwave safe.", "kw": "sage green ceramic mug, minimalist botanical stoneware mug, aesthetic coffee cup", "etsy": ETSY_SHOP},
    {"id": 37, "slug": "obsidian-waveform-engineer-mug", "name": "Matte Obsidian Schematic Waveform Engineer Mug (15oz)", "cat": "mugs-tote-bags", "cat_label": "Mugs & Drinkware", "price": 21.9, "old_price": 40.0, "rating": 5.0, "reviews": 97, "sold": "450+ sold", "badge": "ENGINEER GIFT", "img": "assets/obsidian-waveform-engineer-mug.jpg", "variants": ["15oz / Matte Obsidian", "11oz / Matte Obsidian"], "desc": "Sleek matte black stoneware mug featuring crisp white signal waveform schematic art.", "kw": "engineer matte black mug, electrical waveform coffee mug, developer desk mug", "etsy": ETSY_SHOP},
    {"id": 36, "slug": "cobalt-bauhaus-geometric-mug", "name": "Cobalt Blue Bauhaus Geometric Studio Mug (15oz)", "cat": "mugs-tote-bags", "cat_label": "Mugs & Drinkware", "price": 21.9, "old_price": 38.0, "rating": 4.9, "reviews": 84, "sold": "390+ sold", "badge": "DESIGNER PICK", "img": "assets/cobalt-bauhaus-geometric-mug.jpg", "variants": ["15oz / Cobalt & Cream", "11oz / Cobalt & Cream"], "desc": "Bold architectural cobalt and cream Bauhaus ceramic mug crafted for creative studios.", "kw": "bauhaus ceramic mug, cobalt blue coffee mug, architect designer gift mug", "etsy": ETSY_SHOP},
    {"id": 11, "slug": "terracotta-stoneware-studio-mug", "name": "Atelier Speckled Stoneware Ceramic Mug (15oz)", "cat": "mugs-tote-bags", "cat_label": "Mugs & Drinkware", "price": 21.9, "old_price": 36.0, "rating": 4.8, "reviews": 156, "sold": "740+ sold", "badge": "GIFT PICK", "img": "assets/matte-terracotta-stoneware-studio-mug.jpg", "variants": ["15oz / Terracotta Rim", "11oz / Matte Cream"], "desc": "Dishwasher & microwave safe matte ceramic stoneware mug crafted for modern studio desks.", "kw": "minimalist ceramic studio mug, matte terracotta stoneware mug, aesthetic coffee mug", "etsy": ETSY_SHOP},
    {"id": 17, "slug": "sage-botanical-organic-hoodie", "name": "Sage Botanical Line-Art Heavyweight Hoodie (420gsm)", "cat": "apparel-hoodies", "cat_label": "Hoodies & Sweatshirts", "price": 56.0, "old_price": 86.0, "rating": 5.0, "reviews": 74, "sold": "310+ sold", "badge": "PINTEREST PICK", "img": "assets/sage-botanical-organic-hoodie.jpg", "variants": ["S / Sage Green", "M / Sage Green", "L / Sage Green", "XL / Sage Green"], "desc": "420gsm organic cotton fleece hoodie featuring cream fine-line botanical embroidery on chest.", "kw": "sage green botanical hoodie, minimalist aesthetic hoodie, organic streetwear", "etsy": ETSY_SHOP},
    {"id": 18, "slug": "espresso-vintage-atelier-crewneck", "name": "Washed Espresso Atelier Studio 04 Oversized Crewneck", "cat": "apparel-hoodies", "cat_label": "Hoodies & Sweatshirts", "price": 49.0, "old_price": 75.0, "rating": 4.9, "reviews": 89, "sold": "380+ sold", "badge": "BESTSELLER", "img": "assets/espresso-vintage-atelier-crewneck.jpg", "variants": ["S / Espresso", "M / Espresso", "L / Espresso", "XL / Espresso"], "desc": "Garment-washed espresso brown heavyweight crewneck with clean architectural studio typography.", "kw": "espresso brown crewneck sweatshirt, vintage oversized sweatshirt, minimalist streetwear", "etsy": ETSY_SHOP},
    {"id": 19, "slug": "charcoal-alpine-topographic-hoodie", "name": "Acid-Washed Charcoal Alpine Topographic Hoodie", "cat": "apparel-hoodies", "cat_label": "Hoodies & Sweatshirts", "price": 58.0, "old_price": 89.0, "rating": 5.0, "reviews": 63, "sold": "240+ sold", "badge": "NEW DROP", "img": "assets/charcoal-alpine-topographic-hoodie.jpg", "variants": ["S / Washed Charcoal", "M / Charcoal", "L / Charcoal", "XL / Charcoal"], "desc": "Heavyweight acid-washed charcoal hoodie with crisp alpine contour embroidery and relaxed drop-shoulder fit.", "kw": "charcoal topographic hoodie, outdoor minimalist hoodie, acid wash streetwear", "etsy": ETSY_SHOP},
    {"id": 20, "slug": "oatmeal-slow-mornings-matcha-tee", "name": "Slow Mornings Matcha Club Boxy Oversized Tee", "cat": "apparel-hoodies", "cat_label": "T-Shirts", "price": 32.0, "old_price": 49.0, "rating": 4.9, "reviews": 108, "sold": "490+ sold", "badge": "TRENDING", "img": "assets/oatmeal-slow-mornings-matcha-tee.jpg", "variants": ["S / Oatmeal Cream", "M / Oatmeal Cream", "L / Oatmeal Cream", "XL / Cream"], "desc": "260gsm heavyweight boxy cotton tee with retro-minimalist matcha botanical editorial print.", "kw": "matcha club oversized t-shirt, slow mornings aesthetic tee, pinterest graphic tee", "etsy": ETSY_SHOP},
    {"id": 1, "slug": "minimalist-bauhaus-heavyweight-hoodie", "name": "Bauhaus Horizon Heavyweight Hoodie (420gsm Organic Cotton)", "cat": "apparel-hoodies", "cat_label": "Hoodies & Sweatshirts", "price": 54.0, "old_price": 83.0, "rating": 4.9, "reviews": 142, "sold": "680+ sold", "badge": "BESTSELLER", "img": "assets/minimalist-bauhaus-heavyweight-hoodie.jpg", "variants": ["S / Warm Sand", "M / Warm Sand", "L / Warm Sand", "XL / Charcoal"], "desc": "420gsm brushed organic cotton fleece with tonal architectural embroidery and double-lined hood.", "kw": "minimalist bauhaus heavyweight hoodie, organic cotton streetwear hoodie, aesthetic hoodie", "etsy": ETSY_SHOP},
    {"id": 2, "slug": "minimalist-oversized-olive-hoodie", "name": "Washed Olive Architectural Oversized Streetwear Hoodie", "cat": "apparel-hoodies", "cat_label": "Hoodies & Sweatshirts", "price": 56.0, "old_price": 86.0, "rating": 5.0, "reviews": 58, "sold": "210+ sold", "badge": "NEW DROP", "img": "assets/minimalist-oversized-olive-hoodie.jpg", "variants": ["S / Washed Olive", "M / Washed Olive", "L / Washed Olive", "XL / Washed Olive"], "desc": "Heavyweight garment-washed olive fleece hoodie with tonal geometric chest stitch and dropped shoulders.", "kw": "oversized olive streetwear hoodie, heavyweight washed hoodie, minimalist mens womens hoodie", "etsy": ETSY_SHOP},
    {"id": 3, "slug": "booktok-cozy-reader-washed-tee", "name": "Cozy Reader Botanical Oversized Washed Tee", "cat": "apparel-hoodies", "cat_label": "T-Shirts", "price": 32.0, "old_price": 49.0, "rating": 5.0, "reviews": 94, "sold": "420+ sold", "badge": "MADE TO ORDER", "img": "assets/booktok-cozy-reader-washed-tee.jpg", "variants": ["S / Washed Charcoal", "M / Washed Charcoal", "L / Washed Charcoal", "XL / Cream"], "desc": "Garment-dyed 260gsm heavyweight tee featuring fine-line open book & botanical studio art.", "kw": "booktok oversized t-shirt, cozy reader botanical tee, introvert book lover shirt", "etsy": ETSY_SHOP},
    {"id": 4, "slug": "automation-engineer-circuit-sweatshirt", "name": "Systems & Circuitry Engineer Heavyweight Crewneck", "cat": "apparel-hoodies", "cat_label": "Hoodies & Sweatshirts", "price": 48.0, "old_price": 74.0, "rating": 4.9, "reviews": 67, "sold": "310+ sold", "badge": "TOP RATED", "img": "assets/automation-engineer-circuit-sweatshirt.jpg", "variants": ["M / Deep Navy", "L / Deep Navy", "XL / Black", "2XL / Black"], "desc": "380gsm heavyweight crewneck sweatshirt with minimalist geometric waveform emblem for engineers.", "kw": "plc automation engineer sweatshirt, minimalist tech crewneck, electrical engineer gift", "etsy": ETSY_SHOP},
    {"id": 22, "slug": "wabi-sabi-plaster-relief-canvas", "name": "Wabi-Sabi Textured Beige Plaster Relief Gallery Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 98.0, "old_price": 150.0, "rating": 5.0, "reviews": 91, "sold": "340+ sold", "badge": "ARCHITECT PICK", "img": "assets/wabi-sabi-plaster-relief-canvas.jpg", "variants": ["24x36 in / Slim Oak Frame", "30x40 in / Slim Oak Frame"], "desc": "Organic sculptural Wabi-Sabi beige plaster relief artwork printed on museum-grade matte canvas.", "kw": "wabi sabi plaster wall art, minimalist beige textured canvas, modern oak framed art", "etsy": ETSY_SHOP},
    {"id": 23, "slug": "midcentury-burnt-orange-arch-canvas", "name": "Mid-Century Burnt Orange & Ochre Geometric Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 88.0, "old_price": 135.0, "rating": 4.9, "reviews": 77, "sold": "280+ sold", "badge": "HOT TREND", "img": "assets/midcentury-burnt-orange-arch-canvas.jpg", "variants": ["18x24 in / Walnut Frame", "24x36 in / Walnut Frame"], "desc": "Warm terracotta, ochre, and deep navy mid-century modernist arch print in solid walnut frame.", "kw": "mid century modern wall art, burnt orange geometric canvas, walnut framed loft art", "etsy": ETSY_SHOP},
    {"id": 24, "slug": "japanese-indigo-wave-oak-canvas", "name": "Japanese Indigo & Cream Ink-Wash Wave Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 92.0, "old_price": 142.0, "rating": 5.0, "reviews": 115, "sold": "460+ sold", "badge": "BESTSELLER", "img": "assets/japanese-indigo-wave-oak-canvas.jpg", "variants": ["18x24 in / Natural Oak", "24x36 in / Natural Oak"], "desc": "Serene Japanese sumi-e ink-wash ocean wave fine art canvas framed in warm natural oak.", "kw": "japanese indigo wave wall art, minimalist japandi ocean canvas, oak frame wall print", "etsy": ETSY_SHOP},
    {"id": 6, "slug": "japandi-architectural-sun-arch-canvas", "name": "Architectural Sun Arch Walnut-Framed Gallery Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 89.0, "old_price": 136.0, "rating": 5.0, "reviews": 118, "sold": "510+ sold", "badge": "MUSEUM GRADE", "img": "assets/japandi-architectural-sun-arch-canvas.jpg", "variants": ["16x20 in / Walnut Frame", "24x36 in / Walnut Frame", "24x36 in / Gallery Wrap"], "desc": "Archival matte cotton canvas stretched on kiln-dried pine with solid walnut float frame.", "kw": "japandi architectural wall art canvas, minimalist terracotta arch print, framed living room canvas", "etsy": ETSY_SHOP},
    {"id": 7, "slug": "bauhaus-botanical-gold-framed-canvas", "name": "Bauhaus Botanical Gold Framed Living Room Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 94.0, "old_price": 145.0, "rating": 4.9, "reviews": 83, "sold": "290+ sold", "badge": "NEW ARRIVAL", "img": "assets/bauhaus-botanical-gold-framed-canvas.jpg", "variants": ["18x24 in / Walnut Frame", "24x36 in / Walnut Frame", "30x40 in / Oak Frame"], "desc": "Warm Scandinavian-inspired geometric & botanical archival print engineered for modern interiors.", "kw": "modern bauhaus botanical canvas, scandinavian framed wall art, minimalist credenza decor", "etsy": ETSY_SHOP},
    {"id": 8, "slug": "boho-neutral-arch-gallery-wall-print", "name": "Bohemian Neutral Arch & Textured Plaster Wall Art Print", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 79.0, "old_price": 122.0, "rating": 4.9, "reviews": 62, "sold": "180+ sold", "badge": "HOME DECOR", "img": "assets/boho_studio.jpg", "variants": ["16x20 in / Gallery Canvas", "24x36 in / Oak Frame"], "desc": "Neutral warm plaster and pampas-toned architectural print designed for calm bedrooms and living spaces.", "kw": "boho neutral wall art canvas, minimalist beige arch print, bedroom wall decor", "etsy": ETSY_SHOP},
    {"id": 9, "slug": "enchanted-woodland-nursery-canvas-art", "name": "Enchanted Woodland Fine Art Nursery Gallery Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 84.0, "old_price": 129.0, "rating": 5.0, "reviews": 49, "sold": "150+ sold", "badge": "MADE TO ORDER", "img": "assets/enchanted_forest.jpg", "variants": ["16x20 in / Gallery Wrap", "24x36 in / Walnut Frame"], "desc": "Lush painterly woodland forest canvas print bringing serene storybook depth to nurseries and studios.", "kw": "enchanted forest nursery canvas, woodland fine art wall print, kids room wall art", "etsy": ETSY_SHOP},
    {"id": 12, "slug": "organic-canvas-architectural-tote-bag", "name": "Heavyweight 12oz Organic Canvas Book & Studio Tote", "cat": "mugs-tote-bags", "cat_label": "Tote Bags", "price": 29.0, "old_price": 44.0, "rating": 4.9, "reviews": 112, "sold": "530+ sold", "badge": "ECO CHOICE", "img": "assets/organic-canvas-architectural-tote-bag.jpg", "variants": ["Natural Ecru / 12oz Cotton", "Washed Black / 12oz Cotton"], "desc": "Reinforced cross-stitched straps, interior pocket, and crisp architectural arch screen print.", "kw": "organic cotton canvas tote bag, minimalist architectural book tote, heavy duty tote bag", "etsy": ETSY_SHOP},
    {"id": 25, "slug": "french-baroque-palace-gallery-canvas", "name": "French Gilded Baroque Architecture Gallery Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 96.0, "old_price": 148.0, "rating": 4.9, "reviews": 44, "sold": "160+ sold", "badge": "CLASSICAL", "img": "assets/french-baroque-palace-gallery-canvas.jpg", "variants": ["24x36 in / Gallery Wrap", "30x40 in / Walnut Frame"], "desc": "Classical Parisian gilded moulding architectural wall art print for luxury studies and salons.", "kw": "french baroque wall art canvas, classical architecture print, luxury salon canvas", "etsy": ETSY_SHOP},
    {"id": 26, "slug": "pastel-wisteria-garden-canvas-print", "name": "Romantic Pastel Wisteria Botanical Garden Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 82.0, "old_price": 126.0, "rating": 4.9, "reviews": 58, "sold": "195+ sold", "badge": "SPRING PICK", "img": "assets/pastel-wisteria-garden-canvas-print.jpg", "variants": ["16x20 in / Gallery Canvas", "24x36 in / Oak Frame"], "desc": "Soft blooming wisteria floral botanical print bringing gentle romantic color to bedrooms and studios.", "kw": "wisteria floral canvas print, pastel botanical wall art, bedroom floral canvas", "etsy": ETSY_SHOP},
    {"id": 27, "slug": "tuscan-golden-hour-landscape-canvas", "name": "Tuscan Golden Hour Sunlit Vineyard Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 86.0, "old_price": 132.0, "rating": 5.0, "reviews": 49, "sold": "170+ sold", "badge": "WARM TONES", "img": "assets/tuscan-golden-hour-landscape-canvas.jpg", "variants": ["18x24 in / Oak Frame", "24x36 in / Walnut Frame"], "desc": "Golden sunset Tuscan hills and warm autumn harvest fine-art landscape canvas.", "kw": "tuscan golden hour canvas, warm landscape wall art, dining room framed print", "etsy": ETSY_SHOP},
    {"id": 28, "slug": "emerald-botanical-glasshouse-canvas", "name": "Moody Emerald Botanical Conservatory Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 90.0, "old_price": 138.0, "rating": 4.9, "reviews": 67, "sold": "230+ sold", "badge": "DARK ACADEMIA", "img": "assets/emerald-botanical-glasshouse-canvas.jpg", "variants": ["18x24 in / Matte Black Frame", "24x36 in / Walnut Frame"], "desc": "Deep moody emerald glasshouse foliage print ideal for dark academia offices and reading nooks.", "kw": "dark academia botanical canvas, moody emerald glasshouse print, study wall decor", "etsy": ETSY_SHOP},
    {"id": 29, "slug": "celestial-crescent-moon-nursery-canvas", "name": "Dreamy Celestial Crescent Moon Nursery Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 76.0, "old_price": 118.0, "rating": 5.0, "reviews": 81, "sold": "310+ sold", "badge": "NURSERY GIFT", "img": "assets/celestial-crescent-moon-nursery-canvas.jpg", "variants": ["16x20 in / Gallery Wrap", "24x36 in / Oak Frame"], "desc": "Soft pastel clouds and crescent moon fine art print crafted for serene baby nurseries.", "kw": "celestial moon nursery canvas, pastel cloud wall art, baby room gallery print", "etsy": ETSY_SHOP},
    {"id": 30, "slug": "terracotta-pampas-arch-minimal-canvas", "name": "Terracotta & Pampas Architectural Arch Canvas", "cat": "wall-art-canvas", "cat_label": "Wall Art & Canvas", "price": 84.0, "old_price": 129.0, "rating": 4.9, "reviews": 55, "sold": "205+ sold", "badge": "MINIMALIST", "img": "assets/terracotta-pampas-arch-minimal-canvas.jpg", "variants": ["16x20 in / Oak Frame", "24x36 in / Walnut Frame"], "desc": "Warm earthy terracotta arch with dried pampas textures for sunlit modern living rooms.", "kw": "terracotta pampas wall art, warm boho minimalist canvas, living room arch print", "etsy": ETSY_SHOP},
    {"id": 34, "slug": "neon-rain-city-extended-desk-mat", "name": "Neon Tokyo Rain Bokeh Extended Desk Mat (900x400mm)", "cat": "desk-mats-tech", "cat_label": "Desk Mats & Tech", "price": 34.9, "old_price": 60.0, "rating": 4.8, "reviews": 92, "sold": "410+ sold", "badge": "NIGHT SETUP", "img": "assets/neon-rain-city-extended-desk-mat.jpg", "variants": ["900x400mm / Neon Rain", "800x300mm / Neon Rain"], "desc": "Atmospheric rain-slicked neon city bokeh extended desk mat with non-slip rubber base.", "kw": "neon city desk mat, cyberpunk bokeh keyboard pad, dark gaming desk mat", "etsy": ETSY_SHOP},
    {"id": 43, "slug": "dreamy-cloud-nine-newborn-backdrop", "name": "Dreamy Cloud Nine Pastel Newborn Digital Backdrop", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 8.5, "old_price": 13.0, "rating": 5.0, "reviews": 46, "sold": "Instant ZIP", "badge": "NEWBORN", "img": "assets/dreamy-cloud-nine-newborn-backdrop.jpg", "variants": ["300 DPI Newborn Composite"], "desc": "Soft pastel cloud nine newborn photography composite background for studio retouchers.", "kw": "newborn cloud digital backdrop, pastel baby portrait photoshop background", "etsy": ETSY_SHOP},
    {"id": 44, "slug": "4k-falling-snow-photoshop-overlay", "name": "4K Realistic Falling Snow Photoshop Overlay Pack", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 5.9, "old_price": 9.9, "rating": 5.0, "reviews": 62, "sold": "Instant ZIP", "badge": "OVERLAY PACK", "img": "assets/4k-falling-snow-photoshop-overlay.jpg", "variants": ["4K Transparent PNGs"], "desc": "Realistic depth-of-field falling snow overlays for winter & holiday portrait composites.", "kw": "4k falling snow overlay png, winter photoshop snow overlay, photo retouch pack", "etsy": ETSY_SHOP},
    {"id": 13, "slug": "back-to-school-digital-backdrop-bundle", "name": "Back to School Studio Backdrop Bundle (40 High-Res Scenes)", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 9.5, "old_price": 14.6, "rating": 5.0, "reviews": 37, "sold": "17+ Etsy sales", "badge": "#1 ETSY PICK", "img": "assets/back-to-school-digital-backdrop.jpg", "variants": ["40 Images / 300 DPI Instant ZIP"], "desc": "Kids classroom photo background & school portrait Photoshop overlay (5376x8064 px, 300 DPI).", "kw": "back to school digital backdrop, school portrait photoshop overlay, kids classroom background", "etsy": "https://www.etsy.com/listing/4324086389/back-to-school-digital-backdrop-kids"},
    {"id": 39, "slug": "emerald-velvet-christmas-backdrop", "name": "Luxury Emerald Velvet & Gold Hearth Studio Backdrop", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 7.9, "old_price": 12.2, "rating": 5.0, "reviews": 39, "sold": "Instant ZIP", "badge": "STUDIO PRO", "img": "assets/emerald-velvet-christmas-backdrop.jpg", "variants": ["8K Studio JPEG / 300 DPI"], "desc": "Editorial emerald velvet armchair and glowing fireplace digital studio background.", "kw": "emerald velvet christmas backdrop, luxury holiday studio background, 8k photoshop backdrop", "etsy": ETSY_SHOP},
    {"id": 40, "slug": "gingerbread-cottage-holiday-backdrop", "name": "Whimsical Gingerbread Bakery Kids Studio Backdrop", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 7.5, "old_price": 11.5, "rating": 5.0, "reviews": 31, "sold": "Instant ZIP", "badge": "KIDS MINIS", "img": "assets/gingerbread-cottage-holiday-backdrop.jpg", "variants": ["8K High-Res / 300 DPI"], "desc": "Warm storybook gingerbread cottage & candy cane photography composite backdrop.", "kw": "gingerbread bakery digital backdrop, kids christmas mini session background", "etsy": ETSY_SHOP},
    {"id": 41, "slug": "scandi-frosted-fireplace-backdrop", "name": "Nordic Scandi Frosted Cedar Fireplace Studio Backdrop", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 7.9, "old_price": 12.2, "rating": 4.9, "reviews": 27, "sold": "Instant ZIP", "badge": "SCANDI CHIC", "img": "assets/scandi-frosted-fireplace-backdrop.jpg", "variants": ["8K Studio JPEG / 300 DPI"], "desc": "Minimalist Scandinavian white fireplace with frosted cedar garland for family portraits.", "kw": "scandi fireplace digital backdrop, nordic minimalist winter background", "etsy": ETSY_SHOP},
    {"id": 42, "slug": "victorian-firelit-hearth-backdrop", "name": "Victorian Firelit Holiday Hearth Portrait Backdrop", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 7.5, "old_price": 11.5, "rating": 5.0, "reviews": 34, "sold": "Instant ZIP", "badge": "CLASSIC", "img": "assets/victorian-firelit-hearth-backdrop.jpg", "variants": ["8K Studio JPEG / 300 DPI"], "desc": "Rich warm firelit Victorian hearth composite backdrop for timeless holiday portraits.", "kw": "victorian hearth digital backdrop, classic christmas fireplace photography", "etsy": ETSY_SHOP},
    {"id": 45, "slug": "holiday-mini-session-vertical-vault", "name": "Vertical Holiday Portrait Studio Backdrop Vault", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 8.9, "old_price": 13.7, "rating": 5.0, "reviews": 29, "sold": "Instant ZIP", "badge": "PORTRAIT 4:5", "img": "assets/holiday-mini-session-vertical-vault.jpg", "variants": ["Vertical 8K / 300 DPI"], "desc": "Vertical-cropped luxury holiday mini-session backgrounds tailored for full-body studio shots.", "kw": "vertical holiday digital backdrop, full body christmas studio background", "etsy": ETSY_SHOP},
    {"id": 16, "slug": "christmas-holiday-mega-backdrop-vault", "name": "8K Christmas & Holiday Mini-Session Mega Bundle + Snow PNG", "cat": "digital-studio", "cat_label": "Digital Studio", "price": 6.9, "old_price": 10.6, "rating": 5.0, "reviews": 24, "sold": "Holiday Sale", "badge": "35% OFF", "img": "assets/mega_holiday_bundle_cover.jpg", "variants": ["8x 8K Backdrops + 3x Snow PNGs"], "desc": "Gingerbread bakery, emerald velvet hearth, Scandi fireplace, and falling snow overlays.", "kw": "christmas digital backdrop bundle, holiday mini session background, winter photoshop prop", "etsy": "https://www.etsy.com/listing/4300075285/christmas-digital-backdrop-bundle-8k"},
    {"id": 53, "slug": "bauhaus-terracotta-architect-crew-socks", "name": "VELORA SOCKS — Bauhaus Terracotta & Navy Ribbed Crew Socks", "cat": "socks", "cat_label": "VELORA SOCKS", "price": 15.9, "old_price": 24.0, "rating": 5.0, "reviews": 64, "sold": "New Brand Drop", "badge": "BRAND SIGNATURE", "img": "assets/sock-bauhaus-terracotta.jpg", "variants": ["Crew Cut (EU 37-44)", "Mid-Length Short Cut (EU 37-44)", "3-Pair Studio Gift Box"], "desc": "Cushioned crew & mid-length socks featuring bold Bauhaus geometric color blocks in burnt terracotta, ochre, and deep navy. Printify worldwide fulfillment.", "kw": "bauhaus geometric crew socks, mid length bauhaus socks, designer aesthetic socks, terracotta patterned socks gift", "etsy": ETSY_SHOP},
    {"id": 54, "slug": "japanese-indigo-wave-crew-socks", "name": "VELORA SOCKS — Japanese Great Wave Indigo Art Crew Socks", "cat": "socks", "cat_label": "VELORA SOCKS", "price": 15.9, "old_price": 24.0, "rating": 5.0, "reviews": 78, "sold": "Bestseller Drop", "badge": "ART SERIES", "img": "assets/sock-japanese-wave.jpg", "variants": ["Crew Cut (EU 37-44)", "Mid-Length Short Cut (EU 37-44)", "3-Pair Studio Gift Box"], "desc": "Crisp indigo and cream Japanese Great Wave woodblock-inspired crew & mid-length socks crafted for everyday comfort and statement style.", "kw": "japanese wave crew socks, mid length indigo art socks, ukiyo-e gift socks", "etsy": ETSY_SHOP},
    {"id": 55, "slug": "booktok-cozy-library-crew-socks", "name": "VELORA SOCKS — BookTok Cozy Library & Coffee Crew Socks", "cat": "socks", "cat_label": "VELORA SOCKS", "price": 14.9, "old_price": 22.5, "rating": 5.0, "reviews": 92, "sold": "Reader Favorite", "badge": "BOOKTOK GIFT", "img": "assets/sock-booktok-library.jpg", "variants": ["Crew Cut (EU 37-44)", "Mid-Length Short Cut (EU 37-44)", "3-Pair Reader Bundle"], "desc": "Warm oat cream crew & mid-length socks patterned with tiny vintage books, espresso cups, and botanical leaves — the ultimate BookTok reader gift.", "kw": "booktok reader socks, mid length book socks, book lover gift crew socks, cozy library socks", "etsy": ETSY_SHOP},
    {"id": 56, "slug": "matcha-club-sage-botanical-socks", "name": "VELORA SOCKS — Slow Mornings Matcha & Sage Crew Socks", "cat": "socks", "cat_label": "VELORA SOCKS", "price": 14.9, "old_price": 22.5, "rating": 4.9, "reviews": 53, "sold": "New Drop", "badge": "COZY AESTHETIC", "img": "assets/sock-matcha-sage.jpg", "variants": ["Crew Cut (EU 37-44)", "Mid-Length Short Cut (EU 37-44)", "3-Pair Studio Gift Box"], "desc": "Soft sage green and cream cushioned crew & mid-length socks with minimalist matcha whisk & botanical leaf line-art.", "kw": "matcha sage green socks, mid length botanical socks, pinterest gift socks", "etsy": ETSY_SHOP},
    {"id": 57, "slug": "obsidian-circuit-waveform-socks", "name": "VELORA SOCKS — Matte Obsidian Circuit & Waveform Crew Socks", "cat": "socks", "cat_label": "VELORA SOCKS", "price": 15.9, "old_price": 24.0, "rating": 5.0, "reviews": 47, "sold": "Engineer Pick", "badge": "TECHWEAR", "img": "assets/sock-obsidian-circuit.jpg", "variants": ["Crew Cut (EU 37-44)", "Mid-Length Short Cut (EU 37-44)", "3-Pair Tech Gift Box"], "desc": "Sleek matte black crew & mid-length socks featuring silver-white geometric signal waveform and circuit-line cuff accents for engineers and developers.", "kw": "engineer circuit socks, matte black mid length socks, developer gift socks", "etsy": ETSY_SHOP},
    {"id": 58, "slug": "midnight-celestial-constellation-socks", "name": "VELORA SOCKS — Midnight Celestial Gold & Moon Crew Socks", "cat": "socks", "cat_label": "VELORA SOCKS", "price": 15.9, "old_price": 24.0, "rating": 5.0, "reviews": 71, "sold": "Gift Bestseller", "badge": "GIFT EDITION", "img": "assets/sock-celestial-moon.jpg", "variants": ["Crew Cut (EU 37-44)", "Mid-Length Short Cut (EU 37-44)", "3-Pair Celestial Box"], "desc": "Deep midnight navy crew & mid-length socks adorned with gold-toned crescent moons, stars, and fine-line celestial constellations.", "kw": "celestial moon crew socks, mid length star socks, valentine gift socks", "etsy": ETSY_SHOP},
    {"id": 59, "slug": "velora-essential-solid-black-crew-socks", "name": "VELORA SOCKS — Essential Solid Obsidian Black Monogram Crew Socks", "cat": "socks", "cat_label": "VELORA SOCKS", "price": 14.9, "old_price": 22.0, "rating": 5.0, "reviews": 88, "sold": "Brand Essential", "badge": "MONOGRAM SOLID", "img": "assets/sock-solid-black.jpg", "variants": ["Crew Cut (EU 37-44)", "Mid-Length Short Cut (EU 37-44)", "3-Pair Essential Pack"], "desc": "Clean matte obsidian black ribbed crew & mid-length socks finished solely with our signature terracotta woven 'V' monogram cuff emblem.", "kw": "plain black crew socks monogram, mid length solid black socks, velora essential socks", "etsy": ETSY_SHOP},
    {"id": 60, "slug": "velora-essential-solid-cream-crew-socks", "name": "VELORA SOCKS — Essential Solid Warm Oat Cream Monogram Crew Socks", "cat": "socks", "cat_label": "VELORA SOCKS", "price": 14.9, "old_price": 22.0, "rating": 5.0, "reviews": 79, "sold": "Brand Essential", "badge": "MONOGRAM SOLID", "img": "assets/sock-solid-cream.jpg", "variants": ["Crew Cut (EU 37-44)", "Mid-Length Short Cut (EU 37-44)", "3-Pair Essential Pack"], "desc": "Warm oat cream ribbed crew & mid-length socks with a minimal obsidian navy woven 'V' monogram at the cuff — effortless daily luxury.", "kw": "plain cream crew socks, mid length oat solid socks, velora socks essential", "etsy": ETSY_SHOP},
    {"id": 61, "slug": "velora-essential-heavyweight-obsidian-tee", "name": "VELORA ESSENTIALS — 260gsm Solid Obsidian Black Monogram Tee", "cat": "apparel-hoodies", "cat_label": "T-Shirts", "price": 32.0, "old_price": 48.0, "rating": 5.0, "reviews": 114, "sold": "Signature Blank", "badge": "260GSM ESSENTIAL", "img": "assets/tee-solid-black.jpg", "variants": ["S / Matte Obsidian", "M / Matte Obsidian", "L / Matte Obsidian", "XL / Matte Obsidian"], "desc": "Plain heavyweight 260gsm boxy cotton t-shirt finished with a subtle cream embroidered 'V' monogram crest on the left chest.", "kw": "plain heavyweight black t-shirt, minimalist embroidered logo tee, 260gsm boxy tee", "etsy": ETSY_SHOP},
    {"id": 62, "slug": "velora-essential-heavyweight-cream-tee", "name": "VELORA ESSENTIALS — 260gsm Solid Warm Oat Cream Monogram Tee", "cat": "apparel-hoodies", "cat_label": "T-Shirts", "price": 32.0, "old_price": 48.0, "rating": 5.0, "reviews": 103, "sold": "Signature Blank", "badge": "260GSM ESSENTIAL", "img": "assets/tee-solid-cream.jpg", "variants": ["S / Warm Oat Cream", "M / Warm Oat Cream", "L / Warm Oat Cream", "XL / Warm Oat Cream"], "desc": "Clean warm oat cream 260gsm heavyweight boxy cotton t-shirt with our signature burnt terracotta 'V' chest emblem.", "kw": "plain cream heavyweight t-shirt, minimalist monogram chest tee, comfort colors style tee", "etsy": ETSY_SHOP},
    {"id": 63, "slug": "velora-essential-heavyweight-sage-tee", "name": "VELORA ESSENTIALS — 260gsm Garment-Washed Sage Monogram Tee", "cat": "apparel-hoodies", "cat_label": "T-Shirts", "price": 32.0, "old_price": 48.0, "rating": 4.9, "reviews": 91, "sold": "Signature Blank", "badge": "260GSM ESSENTIAL", "img": "assets/tee-solid-sage.jpg", "variants": ["S / Washed Sage", "M / Washed Sage", "L / Washed Sage", "XL / Washed Sage"], "desc": "Soft garment-washed sage green 260gsm boxy t-shirt featuring a minimal cream embroidered 'V' monogram on the chest.", "kw": "plain sage green heavyweight tee, minimalist washed t-shirt, velora essentials tee", "etsy": ETSY_SHOP},
]

CATEGORIES = {
    "apparel-hoodies": {
        "title": "Minimalist Heavyweight Hoodies, Plain Monogram Tees & BookTok Apparel",
        "h1": "Minimalist Studio Apparel, Plain 260gsm Tees & Heavyweight Hoodies",
        "desc": "Shop plain 260gsm embroidered monogram tees, heavyweight organic cotton hoodies, and BookTok graphics. Worldwide Printify fulfillment via Etsy checkout.",
        "kw": "plain heavyweight t-shirt, minimalist monogram tee, minimalist heavyweight hoodie, booktok oversized t-shirt",
        "hero_img": "assets/tee-solid-black.jpg",
        "video_file": "assets/velora-essentials-lookbook.mp4",
    },
    "wall-art-canvas": {
        "title": "Japandi & Bauhaus Framed Gallery Canvas Wall Art",
        "h1": "Museum-Grade Architectural & Botanical Canvas Prints",
        "desc": "Transform living rooms and executive studios with walnut-framed Japandi, Bauhaus, and minimalist architectural canvas wall art.",
        "kw": "japandi wall art canvas, bauhaus framed canvas print, minimalist living room decor",
        "hero_img": "assets/bauhaus-botanical-gold-framed-canvas.jpg",
    },
    "desk-mats-tech": {
        "title": "Topographic & Minimalist Extended Mechanical Keyboard Desk Mats",
        "h1": "Extended Topographic Desk Mats for Clean Setups",
        "desc": "Upgrade your desk setup with 900x400mm stitched-edge topographic contour desk mats engineered for mechanical keyboards and productivity.",
        "kw": "extended topographic desk mat, minimalist desk pad 900x400, mechanical keyboard mat",
        "hero_img": "assets/topographic-contour-extended-desk-mat.jpg",
    },
    "mugs-tote-bags": {
        "title": "Minimalist Ceramic Studio Mugs & Heavyweight Organic Canvas Tote Bags",
        "h1": "Stoneware Studio Mugs & Organic Canvas Totes",
        "desc": "Everyday architectural lifestyle essentials: 15oz matte stoneware mugs and 12oz organic cotton book totes shipped worldwide.",
        "kw": "minimalist ceramic mug 15oz, stoneware coffee mug, organic canvas book tote bag",
        "hero_img": "assets/organic-canvas-architectural-tote-bag.jpg",
    },
    "socks": {
        "title": "VELORA SOCKS — Designer & Plain Monogram Crew Socks Brand",
        "h1": "VELORA SOCKS — Designer & Plain Monogram Crew Socks",
        "desc": "Meet VELORA SOCKS: essential solid monogram socks alongside art-woven Bauhaus, Japanese Wave, BookTok, and celestial crew socks. Worldwide Printify shipping.",
        "kw": "velora socks, plain monogram crew socks, designer crew socks, bauhaus socks, booktok socks, japanese wave socks",
        "hero_img": "assets/velora-socks-hero.jpg",
        "logo_img": "assets/velora-socks-logo.jpg",
        "video_file": "assets/velora-socks-lookbook.mp4",
    },
    "digital-studio": {
        "title": "8K Digital Photography Backdrops, Photoshop Overlays & Engineering Excel Suites",
        "h1": "8K Studio Digital Backdrops, BookTok Reels & Excel Toolkits",
        "desc": "Instant 300 DPI digital photography backdrops, falling snow overlays, Bookstagram reels, and electrical/PLC Excel calculator suites via verified Etsy checkout.",
        "kw": "digital photography backdrops, 8k christmas backdrop, sports photography backdrop, maternity photoshop background, plc excel calculator",
        "hero_img": "assets/mega_holiday_bundle_cover.jpg",
    },
}


def marketplace_css():
    return """
    *{box-sizing:border-box;margin:0;padding:0;}
    body{font-family:'Inter',sans-serif;background:#f4f5f7;color:#111827;line-height:1.5;}
    .promo-strip{background:#111827;color:#f9fafb;font-size:12px;padding:7px 20px;display:flex;justify-content:center;gap:24px;flex-wrap:wrap;font-weight:600;}
    .promo-strip span b{color:#fb923c;}
    .m-header{background:#ffffff;border-bottom:1px solid #e5e7eb;position:sticky;top:0;z-index:900;box-shadow:0 2px 10px rgba(0,0,0,0.04);}
    .m-head-in{max-width:1360px;margin:0 auto;padding:12px 20px;display:flex;align-items:center;gap:18px;flex-wrap:wrap;}
    .brand{display:flex;align-items:center;text-decoration:none;color:#111827;font-weight:900;font-size:20px;letter-spacing:-0.4px;white-space:nowrap;}
    .search-box{flex:1;min-width:240px;display:flex;background:#f3f4f6;border:1.5px solid #e5e7eb;border-radius:10px;overflow:hidden;}
    .search-box:focus-within{border-color:#ff6000;background:#fff;}
    .search-box input{flex:1;border:none;background:transparent;padding:10px 14px;font-size:13.5px;outline:none;color:#111827;}
    .search-box button{background:#ff6000;color:#fff;border:none;padding:0 18px;font-weight:700;font-size:13px;cursor:pointer;}
    .head-actions{display:flex;align-items:center;gap:10px;}
    .curr-sel{padding:8px 10px;border:1px solid #d1d5db;border-radius:8px;font-size:12.5px;font-weight:700;background:#fff;cursor:pointer;}
    .icon-btn{background:#f3f4f6;border:1px solid #e5e7eb;padding:8px 14px;border-radius:8px;font-size:13px;font-weight:700;cursor:pointer;display:flex;align-items:center;gap:6px;color:#111827;}
    .cart-btn{background:#ff6000;color:#fff;border:none;padding:9px 16px;border-radius:8px;font-size:13px;font-weight:800;cursor:pointer;display:flex;align-items:center;gap:6px;}
    .cat-bar{background:#ffffff;border-bottom:1px solid #e5e7eb;}
    .cat-bar-in{max-width:1360px;margin:0 auto;padding:10px 20px;display:flex;gap:10px;overflow-x:auto;scrollbar-width:none;}
    .cat-pill{white-space:nowrap;padding:7px 15px;border-radius:999px;font-size:12.5px;font-weight:700;background:#f3f4f6;color:#374151;border:1px solid transparent;cursor:pointer;text-decoration:none;transition:all .15s;}
    .cat-pill:hover,.cat-pill.active{background:#fff7ed;color:#c2410c;border-color:#fdba74;}
    .wrap{max-width:1360px;margin:0 auto;padding:20px;}
    .hero-mp{display:grid;grid-template-columns:1.6fr 0.85fr;gap:18px;margin-bottom:24px;}
    .hero-main{background:linear-gradient(105deg,#18181b 0%,#27272a 60%,#3f2e21 100%);border-radius:16px;padding:36px;color:#fff;display:grid;grid-template-columns:1.1fr 0.9fr;gap:24px;align-items:center;position:relative;overflow:hidden;}
    .hero-main img{width:100%;height:280px;object-fit:cover;border-radius:14px;box-shadow:0 18px 40px rgba(0,0,0,0.4);}
    .hero-side{display:grid;gap:14px;}
    .deal-box{background:#fff;border:1px solid #e5e7eb;border-radius:14px;padding:18px;display:flex;gap:14px;align-items:center;text-decoration:none;color:#111827;transition:border-color .15s;}
    .deal-box:hover{border-color:#ff6000;}
    .deal-box img{width:84px;height:84px;object-fit:cover;border-radius:10px;flex-shrink:0;}
    .mp-layout{display:grid;grid-template-columns:250px 1fr;gap:22px;align-items:start;}
    .sidebar{background:#fff;border:1px solid #e5e7eb;border-radius:14px;padding:18px;position:sticky;top:86px;}
    .s-group{padding-bottom:16px;margin-bottom:16px;border-bottom:1px solid #f3f4f6;}
    .s-title{font-size:12.5px;font-weight:800;text-transform:uppercase;color:#374151;margin-bottom:10px;letter-spacing:0.5px;}
    .s-opt{display:flex;align-items:center;gap:8px;font-size:13px;color:#4b5563;margin-bottom:7px;cursor:pointer;}
    .sort-bar{background:#fff;border:1px solid #e5e7eb;border-radius:12px;padding:12px 18px;margin-bottom:18px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;}
    .p-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:16px;}
    .p-card{background:#fff;border:1px solid #e5e7eb;border-radius:14px;overflow:hidden;display:flex;flex-direction:column;transition:box-shadow .2s,transform .2s;position:relative;}
    .p-card:hover{box-shadow:0 12px 28px rgba(0,0,0,0.08);transform:translateY(-2px);}
    .p-img-wrap{position:relative;height:220px;background:#f9fafb;overflow:hidden;cursor:pointer;}
    .p-img-wrap img{width:100%;height:100%;object-fit:cover;transition:transform .3s;}
    .p-card:hover .p-img-wrap img{transform:scale(1.04);}
    .p-badge{position:absolute;top:10px;left:10px;background:#ff6000;color:#fff;font-size:10px;font-weight:800;padding:4px 8px;border-radius:6px;letter-spacing:0.4px;}
    .wish-btn{position:absolute;top:10px;right:10px;width:32px;height:32px;border-radius:50%;background:rgba(255,255,255,0.92);border:1px solid #e5e7eb;display:flex;align-items:center;justify-content:center;cursor:pointer;font-size:15px;}
    .p-body{padding:14px;flex:1;display:flex;flex-direction:column;justify-content:space-between;}
    .p-title{font-size:14px;font-weight:700;color:#111827;line-height:1.35;margin-bottom:6px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;text-decoration:none;}
    .p-title:hover{color:#ff6000;}
    .p-rating{font-size:12px;color:#f59e0b;font-weight:700;margin-bottom:8px;}
    .p-rating span{color:#6b7280;font-weight:500;}
    .p-var{width:100%;padding:7px 9px;border:1px solid #e5e7eb;border-radius:7px;font-size:12px;background:#f9fafb;margin-bottom:10px;}
    .add-btn{width:100%;background:#ff6000;color:#fff;border:none;padding:10px;border-radius:8px;font-weight:800;font-size:13px;cursor:pointer;transition:background .15s;}
    .add-btn:hover{background:#ea580c;}
    .trust-strip{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;margin:28px 0;background:#fff;border:1px solid #e5e7eb;border-radius:14px;padding:20px;}
    .trust-item{display:flex;align-items:center;gap:12px;font-size:13px;}
    footer{background:#111827;color:#d1d5db;padding:48px 20px 28px;margin-top:48px;}
    .f-grid{max-width:1360px;margin:0 auto;display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:32px;}
    footer a{color:#9ca3af;text-decoration:none;font-size:13px;display:block;margin-bottom:7px;}
    footer a:hover{color:#fff;}
    @media(max-width:980px){.hero-mp,.mp-layout,.hero-main{grid-template-columns:1fr;}.sidebar{display:none;}.trust-strip{grid-template-columns:repeat(2,1fr);}}
    """


def render_marketplace_js(products):
    js_prods = json.dumps(products)
    return f"""
    <!-- Quick View Modal -->
    <div id="qvModal" onclick="if(event.target===this)closeQV()" style="display:none;position:fixed;inset:0;background:rgba(0,0,0,0.6);z-index:2200;align-items:center;justify-content:center;padding:16px;">
      <div style="background:#fff;border-radius:18px;max-width:780px;width:100%;overflow:hidden;display:grid;grid-template-columns:1fr 1fr;gap:0;">
        <img id="qvImg" src="" style="width:100%;height:100%;min-height:320px;object-fit:cover;" alt="VELORA ATELIER product preview"/>
        <div style="padding:26px;display:flex;flex-direction:column;justify-content:space-between;">
          <div>
            <div style="display:flex;justify-content:space-between;align-items:start;">
              <span id="qvCat" style="font-size:11px;font-weight:800;color:#ff6000;text-transform:uppercase;"></span>
              <button onclick="closeQV()" style="border:none;background:none;font-size:20px;cursor:pointer;">✕</button>
            </div>
            <h3 id="qvTitle" style="font-size:20px;font-weight:800;margin:6px 0 8px;"></h3>
            <div id="qvRating" style="font-size:13px;color:#f59e0b;font-weight:700;margin-bottom:12px;"></div>
            <p id="qvDesc" style="font-size:13.5px;color:#4b5563;margin-bottom:16px;"></p>
            <div style="font-size:12px;color:#059669;font-weight:700;margin-bottom:14px;">✓ Ships Worldwide via Printify / Instant Digital Delivery</div>
          </div>
          <div>
            <div id="qvPrice" style="font-size:24px;font-weight:900;margin-bottom:12px;"></div>
            <div style="display:flex;gap:10px;">
              <button id="qvAdd" class="add-btn" style="flex:1;padding:12px;">Add to Cart</button>
              <a id="qvPage" href="#" style="padding:12px 14px;border:1px solid #d1d5db;border-radius:8px;text-decoration:none;color:#111827;font-weight:700;font-size:12.5px;">Full Details</a>
              <a id="qvEtsy" href="#" target="_blank" onclick="veloraTrack('etsy_click', document.getElementById('qvTitle').textContent)" style="padding:12px 14px;background:#111827;border-radius:8px;text-decoration:none;color:#fff;font-weight:700;font-size:12.5px;">Etsy →</a>
            </div>
          </div>
        </div>
      </div>
    </div>

    <!-- Slide-out Cart Drawer -->
    <div id="bagBg" onclick="if(event.target===this)toggleBag(false)" style="display:none;position:fixed;inset:0;background:rgba(0,0,0,0.5);z-index:2100;justify-content:flex-end;">
      <div style="width:100%;max-width:420px;background:#fff;height:100%;padding:24px;display:flex;flex-direction:column;">
        <div style="display:flex;justify-content:space-between;align-items:center;padding-bottom:14px;border-bottom:1px solid #e5e7eb;">
          <h3 style="font-size:18px;font-weight:800;">Shopping Cart (<span id="bagCnt2">0</span>)</h3>
          <button onclick="toggleBag(false)" style="border:none;background:none;font-size:20px;cursor:pointer;">✕</button>
        </div>
        <div id="bagList" style="flex:1;overflow-y:auto;padding:12px 0;"></div>
        <div style="border-top:1px solid #e5e7eb;padding-top:16px;">
          <div style="display:flex;justify-content:space-between;font-weight:800;font-size:18px;margin-bottom:12px;"><span>Subtotal</span><span id="bagSub">$0.00</span></div>
          <a href="{ETSY_SHOP}" target="_blank" rel="noopener" onclick="veloraTrack('etsy_checkout', 'cart_total')" class="add-btn" style="display:block;text-align:center;text-decoration:none;padding:13px;">Proceed to Verified Etsy Checkout →</a>
        </div>
      </div>
    </div>

    <!-- Visitor Analytics Drawer (open with ?stats=1 or footer link) -->
    <div id="statsModal" onclick="if(event.target===this)this.style.display='none'" style="display:none;position:fixed;inset:0;background:rgba(0,0,0,0.65);z-index:2300;align-items:center;justify-content:center;padding:16px;">
      <div style="background:#fff;border-radius:16px;max-width:540px;width:100%;padding:24px;">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px;">
          <h3 style="font-size:18px;font-weight:800;">📊 Velora Atelier Visitor Telemetry</h3>
          <button onclick="document.getElementById('statsModal').style.display='none'" style="border:none;background:none;font-size:18px;cursor:pointer;">✕</button>
        </div>
        <div id="statsBody" style="font-size:13px;color:#374151;line-height:1.7;"></div>
      </div>
    </div>

    <script>
    const ALL_PRODS = {js_prods};
    const RATES = {{ USD: {{ sym: '$', mul: 1 }}, EUR: {{ sym: '€', mul: 0.92 }}, GBP: {{ sym: '£', mul: 0.79 }} }};
    let curr = 'USD', activeCat = 'all', maxPrice = 150, sortBy = 'featured', query = '', bag = [], wishes = new Set();

    function veloraTrack(ev, label){{
      try {{
        const key = 'velora_telemetry_v1';
        const d = JSON.parse(localStorage.getItem(key) || '{{"views":0,"searches":{{}},"clicks":{{}},"carts":0,"etsy":0}}');
        if(ev==='view') d.views++;
        if(ev==='search' && label) d.searches[label] = (d.searches[label]||0)+1;
        if(ev==='quick_view' && label) d.clicks[label] = (d.clicks[label]||0)+1;
        if(ev==='add_cart') d.carts++;
        if(ev==='etsy_click' || ev==='etsy_checkout') d.etsy++;
        localStorage.setItem(key, JSON.stringify(d));
      }} catch(e){{}}
    }}
    function showStats(){{
      const d = JSON.parse(localStorage.getItem('velora_telemetry_v1') || '{{"views":1,"searches":{{}},"clicks":{{}},"carts":0,"etsy":0}}');
      document.getElementById('statsBody').innerHTML = `
        <div><b>Session Views:</b> ${{d.views}}</div>
        <div><b>Add to Cart Events:</b> ${{d.carts}}</div>
        <div><b>Etsy Checkout Redirects:</b> ${{d.etsy}}</div>
        <div style="margin-top:8px;"><b>Top Clicked Products:</b> ${{Object.entries(d.clicks).map(x=>x[0]+' ('+x[1]+')').join(', ') || 'None yet'}}</div>
        <div style="margin-top:6px;"><b>Recent Searches:</b> ${{Object.keys(d.searches).slice(-6).join(', ') || 'None yet'}}</div>`;
      document.getElementById('statsModal').style.display = 'flex';
    }}
    veloraTrack('view', location.pathname);
    if(location.search.includes('stats=1')) setTimeout(showStats, 300);

    function fmt(usd){{ const r = RATES[curr]; return r.sym + (usd * r.mul).toFixed(2); }}
    function setCurr(c){{ curr = c; renderGrid(); renderBag(); }}
    function setCat(c, el){{
      activeCat = c;
      document.querySelectorAll('.cat-pill').forEach(x=>x.classList.remove('active'));
      if(el) el.classList.add('active');
      renderGrid();
    }}
    function toggleWish(id){{ if(wishes.has(id)) wishes.delete(id); else wishes.add(id); document.getElementById('wishCnt').textContent = wishes.size; renderGrid(); }}
    function toggleBag(o){{ document.getElementById('bagBg').style.display = o ? 'flex' : 'none'; }}
    function addToBag(id){{
      const p = ALL_PRODS.find(x=>x.id===id);
      const s = document.getElementById('var-'+id);
      const v = s ? s.value : p.variants[0];
      const ex = bag.find(x=>x.id===id && x.v===v);
      if(ex) ex.q++; else bag.push({{...p, v, q:1}});
      veloraTrack('add_cart', p.name);
      renderBag(); toggleBag(true);
    }}
    function renderBag(){{
      const cnt = bag.reduce((s,i)=>s+i.q,0);
      const sub = bag.reduce((s,i)=>s+i.q*i.price,0);
      document.getElementById('bagCnt').textContent = cnt;
      document.getElementById('bagCnt2').textContent = cnt;
      document.getElementById('bagSub').textContent = fmt(sub);
      document.getElementById('bagList').innerHTML = bag.length ? bag.map(i=>`<div style="display:flex;justify-content:space-between;align-items:center;padding:10px 0;border-bottom:1px solid #f3f4f6;font-size:13px;"><div><strong>${{i.q}}x ${{i.name}}</strong><div style="font-size:11.5px;color:#6b7280;">${{i.v}}</div></div><strong>${{fmt(i.q*i.price)}}</strong></div>`).join('') : '<p style="color:#6b7280;font-size:13px;text-align:center;margin-top:40px;">Your cart is empty.</p>';
    }}
    function openQV(id){{
      const p = ALL_PRODS.find(x=>x.id===id);
      veloraTrack('quick_view', p.name);
      document.getElementById('qvImg').src = p.img;
      document.getElementById('qvCat').textContent = p.cat_label;
      document.getElementById('qvTitle').textContent = p.name;
      document.getElementById('qvRating').innerHTML = '★★★★★ ' + p.rating + ' <span>(' + p.reviews + ' verified reviews • ' + p.sold + ')</span>';
      document.getElementById('qvDesc').textContent = p.desc;
      document.getElementById('qvPrice').innerHTML = fmt(p.price) + ' <span style="font-size:14px;color:#9ca3af;text-decoration:line-through;font-weight:500;">' + fmt(p.old_price) + '</span>';
      document.getElementById('qvAdd').onclick = function(){{ addToBag(p.id); closeQV(); }};
      document.getElementById('qvPage').href = './product/' + p.slug + '/';
      document.getElementById('qvEtsy').href = p.etsy;
      document.getElementById('qvModal').style.display = 'flex';
    }}
    function closeQV(){{ document.getElementById('qvModal').style.display = 'none'; }}
    function renderGrid(){{
      if(query.length > 2) veloraTrack('search', query);
      let list = ALL_PRODS.filter(p => (activeCat==='all' || p.cat===activeCat) && p.price <= maxPrice && (!query || (p.name+' '+p.desc+' '+p.kw).toLowerCase().includes(query)));
      if(sortBy==='low') list.sort((a,b)=>a.price-b.price);
      else if(sortBy==='high') list.sort((a,b)=>b.price-a.price);
      else if(sortBy==='rating') list.sort((a,b)=>b.reviews-a.reviews);
      document.getElementById('resCount').textContent = 'Showing ' + list.length + ' products';
      document.getElementById('pGrid').innerHTML = list.map(p => {{
        const disc = Math.round((1 - p.price/p.old_price)*100);
        const opts = p.variants.map(v=>`<option>${{v}}</option>`).join('');
        const liked = wishes.has(p.id);
        return `<article class="p-card">
          <div class="p-img-wrap" onclick="openQV(${{p.id}})">
            <span class="p-badge">${{p.badge}} • -${{disc}}%</span>
            <button class="wish-btn" onclick="event.stopPropagation();toggleWish(${{p.id}})">${{liked ? '❤️' : '🤍'}}</button>
            <img src="${{p.img}}" alt="${{p.name}} — ${{p.kw}}" loading="eager"/>
          </div>
          <div class="p-body">
            <div>
              <div style="font-size:11px;font-weight:700;color:#6b7280;margin-bottom:3px;">${{p.cat_label}} • <span style="color:#059669;">${{p.sold}}</span></div>
              <a class="p-title" href="./product/${{p.slug}}/">${{p.name}}</a>
              <div class="p-rating">★★★★★ ${{p.rating}} <span>(${{p.reviews}})</span></div>
            </div>
            <div>
              <select class="p-var" id="var-${{p.id}}">${{opts}}</select>
              <div style="display:flex;align-items:baseline;gap:8px;margin-bottom:10px;">
                <strong style="font-size:18px;color:#111827;">${{fmt(p.price)}}</strong>
                <span style="font-size:12px;color:#9ca3af;text-decoration:line-through;">${{fmt(p.old_price)}}</span>
              </div>
              <button class="add-btn" onclick="addToBag(${{p.id}})">Add to Cart</button>
            </div>
          </div>
        </article>`;
      }}).join('');
    }}
    renderGrid(); renderBag();
    </script>"""


def build_home():
    video_schema = json.dumps([
        {
            "@context": "https://schema.org",
            "@type": "VideoObject",
            "name": "VELORA SOCKS — Designer & Plain Monogram Crew Socks Lookbook",
            "description": "Lookbook showcase of VELORA SOCKS cushioned crew and mid-length monogram socks.",
            "thumbnailUrl": f"{SITE_BASE}/assets/velora-socks-hero.jpg",
            "contentUrl": f"{SITE_BASE}/assets/velora-socks-lookbook.mp4",
            "uploadDate": "2026-12-22T18:30:00Z",
            "duration": "PT11S",
        },
        {
            "@context": "https://schema.org",
            "@type": "VideoObject",
            "name": "VELORA ESSENTIALS — 260gsm Plain Monogram Tees & Socks Lookbook",
            "description": "Minimalist 260gsm heavyweight boxy cotton tees and monogram socks lookbook.",
            "thumbnailUrl": f"{SITE_BASE}/assets/tee-solid-black.jpg",
            "contentUrl": f"{SITE_BASE}/assets/velora-essentials-lookbook.mp4",
            "uploadDate": "2026-12-22T18:30:00Z",
            "duration": "PT10S",
        },
    ])
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>VELORA ATELIER | Desk Mats, Designer Socks &amp; Canvas Art</title>
  <meta name="description" content="Shop VELORA ATELIER: 900x400mm topographic desk mats, VELORA SOCKS crew &amp; mid-length socks, 260gsm monogram tees, and framed canvas art. Worldwide shipping." />
  <meta name="keywords" content="minimalist heavyweight hoodie, booktok oversized t-shirt, topographic extended desk mat, velora socks, japandi framed canvas wall art" />
  <link rel="icon" href="{SITE_BASE}/favicon.ico" sizes="any" />
  <link rel="icon" type="image/png" sizes="192x192" href="{SITE_BASE}/assets/favicon-192.png" />
  <link rel="icon" type="image/png" sizes="48x48" href="{SITE_BASE}/assets/favicon-48.png" />
  <link rel="canonical" href="{SITE_BASE}/" />
  <meta property="og:type" content="website" />
  <meta property="og:title" content="VELORA ATELIER | Desk Mats, Designer Socks &amp; Canvas Art" />
  <meta property="og:description" content="Shop 900x400mm topographic desk mats, VELORA SOCKS, 260gsm plain monogram tees, and framed canvas wall art." />
  <meta property="og:url" content="{SITE_BASE}/" />
  <meta property="og:image" content="{SITE_BASE}/assets/velora-socks-hero.jpg" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:image" content="{SITE_BASE}/assets/velora-socks-hero.jpg" />
  <script type="application/ld+json">{video_schema}</script>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet" />
  <style>{marketplace_css()}</style>
</head>
<body>
  <div class="promo-strip">
    <span>⚡ <b>35% OFF STOREWIDE</b> — Holiday Season Event</span>
    <span>🌍 <b>Worldwide Printify Fulfillment</b> (US, EU, UK)</span>
    <span>🛡️ <b>5.0★ Verified Etsy Checkout</b> (54+ Completed Orders)</span>
  </div>
  <header class="m-header">
    <div class="m-head-in">
      <a href="./index.html" class="brand">{LOGO_SVG}VELORA <span style="color:#ff6000;margin-left:4px;">ATELIER</span></a>
      <div class="search-box">
        <input id="sInput" placeholder="Search hoodies, canvas art, desk mats, mugs, BookTok tees..." oninput="query=this.value.toLowerCase();renderGrid();" />
        <button onclick="renderGrid()">Search</button>
      </div>
      <div class="head-actions">
        <select class="curr-sel" onchange="setCurr(this.value)">
          <option value="USD">USD ($)</option>
          <option value="EUR">EUR (€)</option>
          <option value="GBP">GBP (£)</option>
        </select>
        <button class="icon-btn">🤍 <span id="wishCnt">0</span></button>
        <button class="cart-btn" onclick="toggleBag(true)">🛒 Cart (<span id="bagCnt">0</span>)</button>
      </div>
    </div>
    <div class="cat-bar"><div class="cat-bar-in">
      <button class="cat-pill active" onclick="setCat('all',this)">All Products (63)</button>
      <a class="cat-pill" href="./socks/" style="background:#fff7ed;color:#c2410c;border-color:#fdba74;">🧦 VELORA SOCKS Brand (8) →</a>
      <button class="cat-pill" onclick="setCat('socks',this)">Designer &amp; Plain Socks (8)</button>
      <button class="cat-pill" onclick="setCat('apparel-hoodies',this)">Hoodies &amp; Plain Tees (13)</button>
      <button class="cat-pill" onclick="setCat('wall-art-canvas',this)">Wall Art &amp; Canvas (13)</button>
      <button class="cat-pill" onclick="setCat('desk-mats-tech',this)">Extended Desk Mats (5)</button>
      <button class="cat-pill" onclick="setCat('mugs-tote-bags',this)">Mugs &amp; Tote Bags (6)</button>
      <button class="cat-pill" onclick="setCat('digital-studio',this)">Digital Studio Vault (18)</button>
      <a class="cat-pill" href="./apparel-hoodies/">Apparel Guide →</a>
      <a class="cat-pill" href="./wall-art-canvas/">Canvas Guide →</a>
      <a class="cat-pill" href="./digital-studio/">Digital Studio →</a>
      <a class="cat-pill" href="./size-guide/" style="background:#eff6ff;color:#1d4ed8;border-color:#93c5fd;">📐 Size &amp; Fit Guide →</a>
    </div></div>
  </header>

  <main class="wrap">
    <section class="hero-mp">
      <div class="hero-main">
        <div>
          <span style="display:inline-block;background:#ff6000;color:#fff;font-size:11px;font-weight:800;padding:4px 10px;border-radius:6px;margin-bottom:12px;">NEW YEAR STUDIO RESET • 52 CURATED DESIGNS</span>
          <h1 style="font-size:clamp(26px,3.4vw,40px);font-weight:900;line-height:1.12;margin-bottom:12px;">Global Minimalist Apparel, Canvas Art &amp; Desk Gear.</h1>
          <p style="color:#d1d5db;font-size:14px;margin-bottom:20px;">Curated heavyweight hoodies, framed Bauhaus gallery canvases, 900x400mm desk mats, and 300 DPI studio digital downloads.</p>
          <a href="#marketplace" style="display:inline-block;background:#ff6000;color:#fff;padding:12px 24px;border-radius:8px;text-decoration:none;font-weight:800;font-size:14px;">Shop Flash Deals ↓</a>
        </div>
        <img src="assets/bauhaus-botanical-gold-framed-canvas.jpg" alt="VELORA ATELIER Living Room Canvas Collection" />
      </div>
      <div class="hero-side">
        <a href="./socks/" class="deal-box" style="border-color:#fdba74;background:linear-gradient(135deg,#fff7ed,#ffffff);">
          <img src="assets/velora-socks-logo.jpg" alt="VELORA SOCKS Brand Logo" />
          <div><span style="font-size:10.5px;font-weight:800;color:#c2410c;">NEW BOUTIQUE LINE • 8 DESIGNS</span><h3 style="font-size:15px;font-weight:900;margin:3px 0;">VELORA SOCKS Brand</h3><strong style="font-size:15px;color:#111827;">From $14.90</strong> <span style="font-size:12px;color:#059669;font-weight:700;">Explore Line →</span></div>
        </a>
        <a href="./product/topographic-contour-extended-desk-mat/" class="deal-box">
          <img src="assets/topographic-contour-extended-desk-mat.jpg" alt="Topographic Desk Mat" />
          <div><span style="font-size:10.5px;font-weight:800;color:#ff6000;">FLASH DEAL • 1.1k+ SOLD</span><h3 style="font-size:15px;font-weight:800;margin:3px 0;">Topographic Extended Desk Mat</h3><strong style="font-size:16px;">$34.90</strong> <span style="font-size:12px;color:#9ca3af;text-decoration:line-through;">$58.00</span></div>
        </a>
      </div>
    </section>

    <section style="display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:18px;margin-bottom:24px;">
      <div style="background:#0f172a;border-radius:16px;overflow:hidden;border:1px solid #1e293b;color:#fff;">
        <video src="assets/velora-socks-lookbook.mp4" poster="assets/velora-socks-hero.jpg" autoplay muted loop playsinline controls style="width:100%;height:240px;object-fit:cover;display:block;"></video>
        <div style="padding:14px 18px;display:flex;justify-content:space-between;align-items:center;gap:12px;">
          <div><span style="font-size:10.5px;font-weight:800;color:#fb923c;letter-spacing:0.5px;">BRAND FILM • VELORA SOCKS</span><div style="font-size:15px;font-weight:800;margin-top:2px;">Plain Monogram &amp; Art-Woven Crew Socks</div></div>
          <a href="./socks/" style="background:#ff6000;color:#fff;padding:8px 14px;border-radius:8px;text-decoration:none;font-weight:800;font-size:12.5px;white-space:nowrap;">Shop Socks →</a>
        </div>
      </div>
      <div style="background:#0f172a;border-radius:16px;overflow:hidden;border:1px solid #1e293b;color:#fff;">
        <video src="assets/velora-essentials-lookbook.mp4" poster="assets/tee-solid-black.jpg" autoplay muted loop playsinline controls style="width:100%;height:240px;object-fit:cover;display:block;"></video>
        <div style="padding:14px 18px;display:flex;justify-content:space-between;align-items:center;gap:12px;">
          <div><span style="font-size:10.5px;font-weight:800;color:#34d399;letter-spacing:0.5px;">BRAND FILM • VELORA ESSENTIALS</span><div style="font-size:15px;font-weight:800;margin-top:2px;">260gsm Plain Monogram Tees &amp; Socks</div></div>
          <a href="./apparel-hoodies/" style="background:#10b981;color:#fff;padding:8px 14px;border-radius:8px;text-decoration:none;font-weight:800;font-size:12.5px;white-space:nowrap;">Shop Tees →</a>
        </div>
      </div>
    </section>

    <section class="mp-layout" id="marketplace">
      <aside class="sidebar">
        <div class="s-group">
          <div class="s-title">Categories</div>
          <label class="s-opt"><input type="radio" name="scat" checked onchange="setCat('all')"/> All Categories (63)</label>
          <label class="s-opt"><input type="radio" name="scat" onchange="setCat('socks')"/> 🧦 VELORA SOCKS (8)</label>
          <label class="s-opt"><input type="radio" name="scat" onchange="setCat('apparel-hoodies')"/> Hoodies &amp; Plain Tees (13)</label>
          <label class="s-opt"><input type="radio" name="scat" onchange="setCat('wall-art-canvas')"/> Wall Art &amp; Canvas (13)</label>
          <label class="s-opt"><input type="radio" name="scat" onchange="setCat('desk-mats-tech')"/> Extended Desk Mats (5)</label>
          <label class="s-opt"><input type="radio" name="scat" onchange="setCat('mugs-tote-bags')"/> Ceramic Mugs &amp; Totes (6)</label>
          <label class="s-opt"><input type="radio" name="scat" onchange="setCat('digital-studio')"/> Digital Studio Vault (18)</label>
        </div>
        <div class="s-group">
          <div class="s-title">Max Price</div>
          <input type="range" min="10" max="150" value="150" oninput="maxPrice=+this.value;document.getElementById('pVal').textContent=fmt(maxPrice);renderGrid();" style="width:100%;accent-color:#ff6000;" />
          <div style="font-size:12.5px;font-weight:700;color:#374151;margin-top:4px;">Up to <span id="pVal">$150.00</span></div>
        </div>
        <div>
          <div class="s-title">Verified Trust</div>
          <p style="font-size:12px;color:#6b7280;line-height:1.5;">5.0★ rated fulfillment via Etsy + Printify US/EU print partners with global tracking.</p>
        </div>
      </aside>
      <div>
        <div class="sort-bar">
          <strong id="resCount" style="font-size:14px;">Showing 16 products</strong>
          <div style="display:flex;align-items:center;gap:8px;font-size:13px;">
            <span>Sort by:</span>
            <select onchange="sortBy=this.value;renderGrid();" style="padding:7px 10px;border:1px solid #d1d5db;border-radius:8px;font-weight:600;">
              <option value="featured">Featured &amp; Best Selling</option>
              <option value="rating">Top Rated Reviews</option>
              <option value="low">Price: Low to High</option>
              <option value="high">Price: High to Low</option>
            </select>
          </div>
        </div>
        <div class="p-grid" id="pGrid"></div>
      </div>
    </section>

    <section class="trust-strip">
      <div class="trust-item"><span style="font-size:24px;">🚚</span><div><strong>Global Printify Shipping</strong><div style="font-size:12px;color:#6b7280;">Printed in US, UK &amp; EU near you</div></div></div>
      <div class="trust-item"><span style="font-size:24px;">🔒</span><div><strong>Verified Etsy Checkout</strong><div style="font-size:12px;color:#6b7280;">Buyer protection &amp; instant receipts</div></div></div>
      <div class="trust-item"><span style="font-size:24px;">⭐</span><div><strong>5.0★ Shop Rating</strong><div style="font-size:12px;color:#6b7280;">54+ completed orders worldwide</div></div></div>
      <div class="trust-item"><span style="font-size:24px;">⚡</span><div><strong>Instant Digital Vault</strong><div style="font-size:12px;color:#6b7280;">300 DPI downloads in seconds</div></div></div>
    </section>
  </main>

  <footer>
    <div class="f-grid">
      <div><strong style="color:#fff;font-size:17px;">VELORA ATELIER</strong><p style="font-size:13px;color:#9ca3af;margin-top:8px;">Global minimalist apparel, archival wall art, extended desk mats, and digital studio props.</p><a href="#" onclick="event.preventDefault();showStats();" style="margin-top:10px;color:#fb923c;">📊 Live Visitor Analytics</a></div>
      <div><strong style="color:#fff;font-size:13px;">Departments</strong><a href="./apparel-hoodies/">Hoodies &amp; T-Shirts</a><a href="./wall-art-canvas/">Wall Art &amp; Canvas</a><a href="./desk-mats-tech/">Extended Desk Mats</a><a href="./mugs-tote-bags/">Mugs &amp; Tote Bags</a></div>
      <div><strong style="color:#fff;font-size:13px;">Digital &amp; Studio</strong><a href="../back-to-school-digital-backdrop/">Back to School Backdrops</a><a href="../office-zoom-virtual-backgrounds/">Office Zoom Backgrounds</a><a href="../dtf-sublimation-png-shirt-designs/">DTF &amp; Sublimation PNGs</a></div>
      <div><strong style="color:#fff;font-size:13px;">Official Storefront &amp; Legal</strong><a href="{ETSY_SHOP}" target="_blank">WildlightBackdrops on Etsy →</a><a href="../index.html">Wildlight Studio Home →</a><a href="./legal/">Privacy, Terms &amp; Checkout Policy →</a></div>
    </div>
  </footer>
  {render_marketplace_js(PRODUCTS)}
</body></html>"""
    with open(os.path.join(BASE_DIR, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_category(slug, info):
    cat_dir = os.path.join(BASE_DIR, slug)
    os.makedirs(cat_dir, exist_ok=True)
    items = [p for p in PRODUCTS if p["cat"] == slug]
    cards = "".join([f"""
      <article class="p-card">
        <a href="../product/{p['slug']}/" class="p-img-wrap" style="display:block;"><span class="p-badge">{p['badge']}</span><img src="../{p['img']}" alt="{p['name']} — {p['kw']}"/></a>
        <div class="p-body">
          <div><div style="font-size:11px;font-weight:700;color:#6b7280;">{p['cat_label']} • <span style="color:#059669;">{p['sold']}</span></div>
          <a href="../product/{p['slug']}/" class="p-title">{p['name']}</a><div class="p-rating">★★★★★ {p['rating']} <span>({p['reviews']})</span></div>
          <p style="font-size:12.5px;color:#4b5563;margin-bottom:10px;">{p['desc']}</p></div>
          <div><strong style="font-size:18px;display:block;margin-bottom:10px;">${p['price']:.2f} <span style="font-size:12px;color:#9ca3af;text-decoration:line-through;">${p['old_price']:.2f}</span></strong>
          <a href="../product/{p['slug']}/" class="add-btn" style="display:block;text-align:center;text-decoration:none;">View Product &amp; Buy →</a></div>
        </div>
      </article>""" for p in items])
    cat_schema = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "VELORA ATELIER", "item": f"{SITE_BASE}/"},
                    {"@type": "ListItem", "position": 2, "name": info["title"], "item": f"{SITE_BASE}/{slug}/"}
                ]
            },
            {
                "@type": "CollectionPage",
                "name": f"{info['title']} | VELORA ATELIER",
                "description": info["desc"],
                "url": f"{SITE_BASE}/{slug}/",
                "publisher": {
                    "@type": "Organization",
                    "name": "VELORA ATELIER",
                    "url": f"{SITE_BASE}/",
                    "sameAs": [
                        "https://www.etsy.com/shop/WildlightBackdrops",
                        "https://github.com/gokmen-54",
                        "https://dev.to/mustafa_gkmen_d2f5ffd402",
                        "https://medium.com/@mgokmen842"
                    ]
                }
            }
        ]
    })
    brand_banner = ""
    if info.get("logo_img"):
        brand_banner = f"""
      <section style="background:linear-gradient(115deg,#0f172a 0%,#1e293b 55%,#7c2d12 100%);border-radius:18px;padding:28px;color:#fff;margin-bottom:26px;display:grid;grid-template-columns:1.1fr 0.9fr;gap:24px;align-items:center;">
        <div>
          <div style="display:flex;align-items:center;gap:14px;margin-bottom:14px;">
            <img src="../{info['logo_img']}" alt="VELORA SOCKS Logo" style="width:76px;height:76px;border-radius:16px;object-fit:cover;border:2px solid rgba(255,255,255,0.25);background:#fff;" />
            <div>
              <span style="display:inline-block;background:#ff6000;color:#fff;font-size:10.5px;font-weight:800;padding:3px 9px;border-radius:999px;letter-spacing:0.6px;margin-bottom:6px;">BOUTIQUE DESIGNER SOCK BRAND</span>
              <h1 style="font-size:clamp(24px,3.2vw,36px);font-weight:900;line-height:1.1;margin:0;">{info['h1']}</h1>
            </div>
          </div>
          <p style="color:#e2e8f0;font-size:14.5px;line-height:1.6;margin-bottom:16px;">{info['desc']}</p>
          <div style="display:flex;gap:10px;flex-wrap:wrap;font-size:12px;font-weight:700;">
            <span style="background:rgba(255,255,255,0.12);padding:6px 12px;border-radius:8px;">✓ Crew &amp; Mid-Length Cuts</span>
            <span style="background:rgba(255,255,255,0.12);padding:6px 12px;border-radius:8px;">✓ One Size (EU 37–44)</span>
            <span style="background:rgba(255,255,255,0.12);padding:6px 12px;border-radius:8px;">✓ Global Printify Fulfillment</span>
          </div>
        </div>
        <video src="../{info['video_file']}" poster="../{info['hero_img']}" autoplay muted loop playsinline controls style="width:100%;height:260px;object-fit:cover;border-radius:14px;box-shadow:0 16px 36px rgba(0,0,0,0.4);"></video>
      </section>"""
    else:
        vid_block = f'<video src="../{info["video_file"]}" poster="../{info["hero_img"]}" autoplay muted loop playsinline controls style="width:100%;max-height:320px;object-fit:cover;border-radius:16px;margin-bottom:22px;box-shadow:0 12px 30px rgba(0,0,0,0.12);"></video>' if info.get("video_file") else ""
        brand_banner = f"""
      <h1 style="font-size:clamp(26px,3.5vw,38px);font-weight:900;margin-bottom:8px;">{info['h1']}</h1>
      <p style="color:#4b5563;max-width:740px;margin-bottom:20px;">{info['desc']}</p>
      {vid_block}"""
    cat_og_img = f"{SITE_BASE}/{info['hero_img']}"
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
    <title>{info['title']} | VELORA ATELIER</title><meta name="description" content="{info['desc']}"/><meta name="keywords" content="{info['kw']}"/>
    <link rel="icon" href="{SITE_BASE}/favicon.ico" sizes="any"/><link rel="icon" type="image/png" sizes="192x192" href="{SITE_BASE}/assets/favicon-192.png"/><link rel="icon" type="image/png" sizes="48x48" href="{SITE_BASE}/assets/favicon-48.png"/>
    <link rel="canonical" href="{SITE_BASE}/{slug}/"/>
    <meta property="og:type" content="website"/><meta property="og:title" content="{info['title']}"/><meta property="og:description" content="{info['desc']}"/><meta property="og:url" content="{SITE_BASE}/{slug}/"/><meta property="og:image" content="{cat_og_img}"/>
    <meta name="twitter:card" content="summary_large_image"/><meta name="twitter:image" content="{cat_og_img}"/>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet"/>
    <script type="application/ld+json">{cat_schema}</script>
    <style>{marketplace_css()}</style></head><body>
    <header class="m-header"><div class="m-head-in"><a href="../index.html" class="brand">{LOGO_SVG}VELORA <span style="color:#ff6000;margin-left:4px;">ATELIER</span></a>
    <a href="../index.html" style="margin-left:auto;color:#ff6000;font-weight:800;text-decoration:none;font-size:13.5px;">← Back to Full Marketplace</a></div></header>
    <main class="wrap" style="padding-top:28px;">
      {brand_banner}
      <div class="p-grid">{cards}</div>
    </main>
    <footer><div class="f-grid"><div><strong style="color:#fff;">VELORA ATELIER</strong><p style="font-size:13px;color:#9ca3af;margin-top:8px;">Worldwide Printify Fulfillment via Etsy Checkout.</p></div></div></footer>
    </body></html>"""
    with open(os.path.join(cat_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_product_pages():
    prod_root = os.path.join(BASE_DIR, "product")
    os.makedirs(prod_root, exist_ok=True)
    for p in PRODUCTS:
        pdir = os.path.join(prod_root, p["slug"])
        os.makedirs(pdir, exist_ok=True)
        img_url = p["img"] if p["img"].startswith("http") else (f"../../{p['img']}")
        og_img = p["img"] if p["img"].startswith("http") else (f"{SITE_BASE}/{p['img'].replace('../', '')}")
        opts = "".join([f"<option>{v}</option>" for v in p["variants"]])
        schema = json.dumps({
            "@context": "https://schema.org/",
            "@type": "Product",
            "name": p["name"],
            "image": og_img,
            "description": p["desc"],
            "brand": {"@type": "Brand", "name": "VELORA ATELIER"},
            "aggregateRating": {"@type": "AggregateRating", "ratingValue": str(p["rating"]), "reviewCount": str(p["reviews"])},
            "offers": {"@type": "Offer", "url": p["etsy"], "priceCurrency": "USD", "price": f"{p['price']:.2f}", "availability": "https://schema.org/InStock"}
        })
        html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
        <title>{p['name']} | VELORA ATELIER</title>
        <meta name="description" content="{p['desc']} Keywords: {p['kw']}. Worldwide Printify shipping via Etsy."/>
        <meta name="keywords" content="{p['kw']}, velora atelier, print on demand"/>
        <link rel="icon" href="{SITE_BASE}/favicon.ico" sizes="any"/><link rel="icon" type="image/png" sizes="192x192" href="{SITE_BASE}/assets/favicon-192.png"/><link rel="icon" type="image/png" sizes="48x48" href="{SITE_BASE}/assets/favicon-48.png"/>
        <link rel="canonical" href="{SITE_BASE}/product/{p['slug']}/"/>
        <meta property="og:title" content="{p['name']}"/><meta property="og:description" content="{p['desc']}"/><meta property="og:image" content="{og_img}"/>
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet"/>
        <script type="application/ld+json">{schema}</script>
        <style>{marketplace_css()} .pd-grid{{display:grid;grid-template-columns:1fr 1fr;gap:36px;background:#fff;border:1px solid #e5e7eb;border-radius:16px;padding:28px;}} @media(max-width:840px){{.pd-grid{{grid-template-columns:1fr;}}}}</style>
        </head><body>
        <header class="m-header"><div class="m-head-in"><a href="../../index.html" class="brand">{LOGO_SVG}VELORA <span style="color:#ff6000;margin-left:4px;">ATELIER</span></a>
        <div style="margin-left:auto;display:flex;gap:16px;align-items:center;"><a href="../../{p['cat']}/" style="color:#374151;font-weight:700;text-decoration:none;font-size:13px;">{p['cat_label']}</a><a href="../../index.html" style="color:#ff6000;font-weight:800;text-decoration:none;font-size:13.5px;">← All Products</a></div></div></header>
        <main class="wrap" style="padding-top:28px;">
          <div class="pd-grid">
            <img src="{img_url}" alt="{p['name']} — {p['kw']}" style="width:100%;max-height:460px;object-fit:cover;border-radius:12px;"/>
            <div style="display:flex;flex-direction:column;justify-content:space-between;">
              <div>
                <span style="font-size:11.5px;font-weight:800;color:#ff6000;text-transform:uppercase;">{p['cat_label']} • {p['badge']}</span>
                <h1 style="font-size:28px;font-weight:900;line-height:1.15;margin:8px 0 10px;">{p['name']}</h1>
                <div style="font-size:13.5px;color:#f59e0b;font-weight:700;margin-bottom:14px;">★★★★★ {p['rating']} <span style="color:#6b7280;font-weight:500;">({p['reviews']} reviews • {p['sold']})</span></div>
                <p style="font-size:14.5px;color:#374151;margin-bottom:18px;">{p['desc']}</p>
                <label style="font-size:12px;font-weight:700;display:block;margin-bottom:6px;">Select Size / Edition</label>
                <select class="p-var" style="padding:10px;font-size:13.5px;">{opts}</select>
              </div>
              <div>
                <div style="font-size:28px;font-weight:900;margin-bottom:14px;">${p['price']:.2f} <span style="font-size:15px;color:#9ca3af;text-decoration:line-through;font-weight:500;">${p['old_price']:.2f}</span></div>
                <a href="{p['etsy']}" target="_blank" rel="noopener" class="add-btn" style="display:block;text-align:center;text-decoration:none;padding:15px;font-size:15px;">Buy Now via Verified Etsy Checkout →</a>
                <p style="font-size:12px;color:#059669;font-weight:700;margin-top:10px;">✓ Worldwide Printify Fulfillment / Instant Digital Delivery • 5.0★ Rated Store</p>
              </div>
            </div>
          </div>
        </main>
        <footer><div class="f-grid"><div><strong style="color:#fff;">VELORA ATELIER</strong><p style="font-size:13px;color:#9ca3af;margin-top:8px;">Global Minimalist Storefront.</p></div></div></footer>
        </body></html>"""
        with open(os.path.join(pdir, "index.html"), "w", encoding="utf-8") as f:
            f.write(html)


def build_legal_page():
    ldir = os.path.join(BASE_DIR, "legal")
    os.makedirs(ldir, exist_ok=True)
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
    <title>Privacy Policy, Terms &amp; Checkout Disclosure | VELORA ATELIER</title>
    <link rel="icon" href="{SITE_BASE}/favicon.ico" sizes="any"/><link rel="icon" type="image/png" sizes="192x192" href="{SITE_BASE}/assets/favicon-192.png"/><link rel="icon" type="image/png" sizes="48x48" href="{SITE_BASE}/assets/favicon-48.png"/>
    <link rel="canonical" href="{SITE_BASE}/legal/"/>
    <meta property="og:title" content="Privacy Policy &amp; Terms | VELORA ATELIER"/><meta property="og:image" content="{SITE_BASE}/assets/velora-socks-logo.jpg"/>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet"/>
    <style>{marketplace_css()}</style></head><body>
    <header class="m-header"><div class="m-head-in"><a href="../index.html" class="brand">{LOGO_SVG}VELORA <span style="color:#ff6000;margin-left:4px;">ATELIER</span></a>
    <a href="../index.html" style="margin-left:auto;color:#ff6000;font-weight:800;text-decoration:none;font-size:13.5px;">← Back to Storefront</a></div></header>
    <main class="wrap" style="padding-top:32px;max-width:860px;">
      <div style="background:#fff;border:1px solid #e5e7eb;border-radius:16px;padding:32px;line-height:1.7;color:#374151;font-size:14.5px;">
        <h1 style="font-size:28px;font-weight:900;color:#111827;margin-bottom:16px;">Privacy Policy, Terms of Use &amp; Checkout Disclosure</h1>
        <p style="margin-bottom:14px;"><strong>1. Storefront &amp; Verified Checkout Disclosure:</strong> VELORA ATELIER (<code>{SITE_BASE}/</code>) is a static product showcase operated by Muhammet Mustafa Gökmen. We do <strong>not</strong> process credit cards, bank payments, or personal checkout data directly on this domain. All purchases, payments, taxes, buyer protection, and shipping/returns are handled exclusively through our verified <a href="{ETSY_SHOP}" target="_blank" rel="noopener" style="color:#ff6000;font-weight:700;">WildlightBackdrops Etsy Shop</a> and Printify fulfillment partners.</p>
        <p style="margin-bottom:14px;"><strong>2. Privacy &amp; Local Storage:</strong> This static catalog does not use third-party advertising trackers or sell personal data. Shopping bag selections and anonymous view counters are stored locally in your browser (<code>localStorage</code>) and can be cleared anytime.</p>
        <p style="margin-bottom:14px;"><strong>3. Shipping, Digital Delivery &amp; Returns:</strong> Physical print-on-demand apparel, canvas wall art, desk mats, and stoneware items ship worldwide via Printify. Digital 300 DPI backdrops and templates are delivered instantly via Etsy after checkout. Return and refund eligibility follows Etsy Purchase Protection and listing policies.</p>
        <p><strong>4. Contact:</strong> Gazi Süleyman Paşa Mah. Hacı Mecit Efendi Sk. No:8 Kat:2, 54700 Geyve / Sakarya, Turkey • Tel: +90 537 702 99 54.</p>
      </div>
    </main>
    <footer><div class="f-grid"><div><strong style="color:#fff;">VELORA ATELIER</strong><p style="font-size:13px;color:#9ca3af;margin-top:8px;">Worldwide Printify Fulfillment via Etsy Checkout.</p></div></div></footer>
    </body></html>"""
    with open(os.path.join(ldir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_size_guide_page():
    sdir = os.path.join(BASE_DIR, "size-guide")
    os.makedirs(sdir, exist_ok=True)
    faq_schema = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": "Interactive Desk Mat & Canvas Wall Art Size Visualizer | VELORA ATELIER",
                "url": f"{SITE_BASE}/size-guide/",
                "applicationCategory": "DesignApplication",
                "operatingSystem": "Web",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": "What size desk mat fits a TKL or 75% mechanical keyboard?", "acceptedAnswer": {"@type": "Answer", "text": "A 900x400mm (35.4 x 15.7 in) extended desk mat leaves generous mouse sweep room beside a TKL or 75% keyboard and fits desks 120cm or wider."}},
                    {"@type": "Question", "name": "What size canvas wall art goes over a 72-inch or 84-inch sofa?", "acceptedAnswer": {"@type": "Answer", "text": "Following the interior designer two-thirds rule (60-75% of sofa width), a 24x36 inch horizontal canvas or a 2-piece 18x24 inch set balances a 72-84 inch sofa cleanly."}},
                ],
            },
        ],
    })
    html = f"""<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=device-width,initial-scale=1.0"/>
    <title>Desk Mat &amp; Canvas Wall Art Size Guide Calculator | VELORA ATELIER</title>
    <meta name="description" content="Free interactive Desk Mat size selector (800x300 vs 900x400mm for 60%, TKL, 100% keyboards) and Wall Art Canvas proportion calculator for sofas and bedrooms."/>
    <link rel="icon" href="{SITE_BASE}/favicon.ico" sizes="any"/><link rel="icon" type="image/png" sizes="192x192" href="{SITE_BASE}/assets/favicon-192.png"/><link rel="icon" type="image/png" sizes="48x48" href="{SITE_BASE}/assets/favicon-48.png"/>
    <link rel="canonical" href="{SITE_BASE}/size-guide/"/>
    <meta property="og:type" content="website"/><meta property="og:title" content="Desk Mat &amp; Canvas Wall Art Size Guide | VELORA ATELIER"/><meta property="og:image" content="{SITE_BASE}/assets/topographic-contour-extended-desk-mat.jpg"/>
    <script type="application/ld+json">{faq_schema}</script>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet"/>
    <style>{marketplace_css()}</style></head><body>
    <header class="m-header"><div class="m-head-in"><a href="../index.html" class="brand">{LOGO_SVG}VELORA <span style="color:#ff6000;margin-left:4px;">ATELIER</span></a>
    <a href="../index.html" style="margin-left:auto;color:#ff6000;font-weight:800;text-decoration:none;font-size:13.5px;">← Back to Storefront</a></div></header>
    <main class="wrap" style="padding-top:28px;max-width:1040px;">
      <h1 style="font-size:clamp(26px,3.4vw,38px);font-weight:900;margin-bottom:8px;">Interactive Desk Mat &amp; Wall Art Size Visualizer</h1>
      <p style="color:#4b5563;max-width:740px;margin-bottom:24px;">Find the exact extended desk mat fit for your mechanical keyboard or calculate the ideal framed canvas width above your sofa using the 2/3 interior design rule.</p>

      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px;margin-bottom:28px;">
        <section style="background:#fff;border:1px solid #e5e7eb;border-radius:16px;padding:24px;">
          <span style="font-size:11px;font-weight:800;color:#ff6000;text-transform:uppercase;">Tool 1 • Desk Setup Fit</span>
          <h2 style="font-size:20px;font-weight:900;margin:6px 0 14px;">Keyboard &amp; Desk Mat Fit Selector</h2>
          <label style="font-size:12px;font-weight:700;display:block;margin-bottom:6px;">Keyboard Layout</label>
          <select id="kbSel" class="p-var" onchange="calcDesk()" style="padding:10px;font-size:13px;">
            <option value="300">60% / 65% Compact (~300mm)</option>
            <option value="360" selected>75% / TKL Mechanical (~360mm)</option>
            <option value="440">100% Full-Size + Numpad (~440mm)</option>
          </select>
          <label style="font-size:12px;font-weight:700;display:block;margin:10px 0 6px;">Desk Width (cm)</label>
          <input id="deskW" type="number" min="80" max="240" value="140" oninput="calcDesk()" class="p-var" style="padding:10px;font-size:13px;"/>
          <div style="background:#0f172a;color:#fff;border-radius:12px;padding:16px;margin-top:12px;">
            <div style="font-size:11px;color:#94a3b8;font-weight:700;">RECOMMENDED MAT SIZE</div>
            <div id="deskRec" style="font-size:22px;font-weight:900;color:#fb923c;margin:4px 0;">900 x 400 mm (Extended)</div>
            <div id="deskNote" style="font-size:12.5px;color:#cbd5e1;">Leaves ~490mm clear mouse sweep space next to your TKL keyboard.</div>
          </div>
          <div style="margin-top:14px;display:flex;gap:8px;flex-wrap:wrap;">
            <a href="../product/topographic-contour-extended-desk-mat/" class="add-btn" style="text-decoration:none;text-align:center;flex:1;padding:10px;font-size:12.5px;">Topographic Mat →</a>
            <a href="../product/japanese-wave-extended-desk-mat/" class="add-btn" style="text-decoration:none;text-align:center;flex:1;background:#111827;padding:10px;font-size:12.5px;">Indigo Wave Mat →</a>
          </div>
        </section>

        <section style="background:#fff;border:1px solid #e5e7eb;border-radius:16px;padding:24px;">
          <span style="font-size:11px;font-weight:800;color:#059669;text-transform:uppercase;">Tool 2 • 2/3 Design Rule</span>
          <h2 style="font-size:20px;font-weight:900;margin:6px 0 14px;">Sofa &amp; Wall Art Canvas Calculator</h2>
          <label style="font-size:12px;font-weight:700;display:block;margin-bottom:6px;">Sofa / Bed / Credenza Width (inches)</label>
          <input id="sofaIn" type="number" min="36" max="140" value="80" oninput="calcWall()" class="p-var" style="padding:10px;font-size:13px;"/>
          <label style="font-size:12px;font-weight:700;display:block;margin:10px 0 6px;">Layout Style</label>
          <select id="wallStyle" class="p-var" onchange="calcWall()" style="padding:10px;font-size:13px;">
            <option value="single" selected>Single Statement Canvas</option>
            <option value="pair">2-Piece Framed Set</option>
          </select>
          <div style="background:#0f172a;color:#fff;border-radius:12px;padding:16px;margin-top:12px;">
            <div style="font-size:11px;color:#94a3b8;font-weight:700;">IDEAL ARTWORK WIDTH (60–75%)</div>
            <div id="wallRec" style="font-size:22px;font-weight:900;color:#34d399;margin:4px 0;">30 x 40 in (or 24 x 36 in)</div>
            <div id="wallNote" style="font-size:12.5px;color:#cbd5e1;">Target span: 48–60 in wide centered 6–8 in above your sofa back.</div>
          </div>
          <div style="margin-top:14px;display:flex;gap:8px;flex-wrap:wrap;">
            <a href="../product/wabi-sabi-plaster-relief-canvas/" class="add-btn" style="text-decoration:none;text-align:center;flex:1;padding:10px;font-size:12.5px;">Wabi-Sabi Canvas →</a>
            <a href="../product/bauhaus-botanical-gold-framed-canvas/" class="add-btn" style="text-decoration:none;text-align:center;flex:1;background:#111827;padding:10px;font-size:12.5px;">Bauhaus Canvas →</a>
          </div>
        </section>
      </div>
    </main>
    <script>
    function calcDesk(){{
      const kb = +document.getElementById('kbSel').value;
      const dw = +document.getElementById('deskW').value || 140;
      const use900 = dw >= 110;
      const matW = use900 ? 900 : 800;
      const sweep = Math.max(180, matW - kb - 50);
      document.getElementById('deskRec').textContent = use900 ? '900 x 400 mm (Extended)' : '800 x 300 mm (Compact)';
      document.getElementById('deskNote').textContent = 'Leaves ~' + sweep + 'mm clear mouse sweep space next to your keyboard.';
    }}
    function calcWall(){{
      const sw = +document.getElementById('sofaIn').value || 80;
      const st = document.getElementById('wallStyle').value;
      const minW = Math.round(sw * 0.60), maxW = Math.round(sw * 0.75);
      let rec = '24 x 36 in Gallery Canvas';
      if(st === 'pair') rec = sw >= 78 ? 'Two 24 x 36 in Panels' : 'Two 18 x 24 in Panels';
      else if(sw >= 84) rec = '30 x 40 in Oversized Canvas';
      else if(sw < 56) rec = '16 x 20 in Studio Canvas';
      document.getElementById('wallRec').textContent = rec;
      document.getElementById('wallNote').textContent = 'Target span: ' + minW + '–' + maxW + ' in wide, hung 6–8 in above furniture.';
    }}
    calcDesk(); calcWall();
    </script>
    <footer><div class="f-grid"><div><strong style="color:#fff;">VELORA ATELIER</strong><p style="font-size:13px;color:#9ca3af;margin-top:8px;">Worldwide Printify Fulfillment via Etsy Checkout.</p></div></div></footer>
    </body></html>"""
    with open(os.path.join(sdir, "index.html"), "w", encoding="utf-8") as f:
        f.write(html)


def build_shopping_feed():
    import xml.etree.ElementTree as ET
    from xml.sax.saxutils import escape
    items = []
    for p in PRODUCTS:
        img_url = p["img"] if p["img"].startswith("http") else f"{SITE_BASE}/{p['img']}"
        brand = "VELORA SOCKS" if p["cat"] == "socks" else "VELORA ATELIER"
        items.append(
            f"""    <item>
      <g:id>velora-{p['id']}</g:id>
      <g:title>{escape(p['name'])}</g:title>
      <g:description>{escape(p['desc'])}</g:description>
      <g:link>{SITE_BASE}/product/{p['slug']}/</g:link>
      <g:image_link>{escape(img_url)}</g:image_link>
      <g:condition>new</g:condition>
      <g:availability>in_stock</g:availability>
      <g:price>{p['price']:.2f} USD</g:price>
      <g:brand>{brand}</g:brand>
    </item>"""
        )
    xml_out = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss xmlns:g="http://base.google.com/ns/1.0" version="2.0">
  <channel>
    <title>VELORA ATELIER Product Feed</title>
    <link>{SITE_BASE}/</link>
    <description>VELORA ATELIER &amp; VELORA SOCKS Google Merchant Center Product Feed</description>
{chr(10).join(items)}
  </channel>
</rss>
"""
    ET.fromstring(xml_out)
    with open(os.path.join(BASE_DIR, "products-feed.xml"), "w", encoding="utf-8") as f:
        f.write(xml_out)


if __name__ == "__main__":
    build_home()
    for s, inf in CATEGORIES.items():
        build_category(s, inf)
    build_product_pages()
    build_legal_page()
    build_size_guide_page()
    build_shopping_feed()
    print(f"Built Velora Atelier marketplace + {len(CATEGORIES)} categories + {len(PRODUCTS)} SEO product pages + products-feed.xml.")
