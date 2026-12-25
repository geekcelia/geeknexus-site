# IP collectibles page

- Chinese: `/goods/`; English: `/en/goods/`.
- Standalone static showcase, not a shop. No orders, payments, user accounts or visitor data collection.
- Existing home layout preserved; only localized footer links were added.
- Existing brand mark and character art are retained. Design variance 5, motion 2, density 3: cool neutral surfaces, blue accent, native CSS, system fonts, no new packages.
- Update locale copy in `tools/build-goods.py`, then run `python3 tools/build-goods.py` and `python3 tests/test_goods.py`.
- Product concepts are not finalized specifications. Keep the unavailable-for-sale notice until actual product details and purchase flow are approved.
- The generated hero is an AI concept, visibly labeled in both languages. Source character: `assets/geekcelia-assistant.png`. Source prompt: landscape editorial product concept photograph; exact bee-fairy artwork printed on a compact circular electronic badge and two character cards; cool silver-blue studio surface; no text or prices. Created with the built-in image tool; distributed as optimized WebP in `goods/assets/`.
- Edit `tools/goods-catalog.json` for product concepts. Each locale lists name, category, related ideas, description. The 4 series cover 15 categories: figures and plush share a category. Only `badge` and `card` are in development. Search is local to the active series. The dialog clones static nodes without parsing user input.
- Meta CSP restricts resources to same-origin scripts/styles/images and disables network connections, form posts, object embeds and base URL changes. It is not a substitute for hosting security headers or a broader site audit.


## Concept sheet

`goods/assets/bee-series-v1.webp` is a single 4×4 image generated using built-in imagegen from the two local WebP references, converted to WebP. Tile numbers start at zero in the top left, row by row. Tile positions are independent of display order. Bump the CSS/module version in the builder after changes.

Prompt:

Use case: product-mockup. Make ONE perfectly regular 4 by 4 square photo contact sheet (16 equal square cells, each exactly a quarter of canvas width and height, edge to edge, no gutters, no borders, no captions). For the Geek Nexus IP merchandise catalog. Use input 1 as product and lighting reference, input 2 as the original bee fairy character reference. Each cell is its OWN premium studio product photograph, centered hero object fully inside cell with 15% safe padding, no part crossing between photos. Each product has different tasteful motifs from this exact character: golden-haired bee fairy with green bow, little golden antennae, honeycomb, wings. Vary between the full artwork print, adorable chibi version and subtle embroidered/metal honeycomb motifs. Luminous soft left sunlight, subtle shadows, tactile materials and seamless very light powder-blue, pale mint, ivory or pale apricot studio backgrounds. Sophisticated Japanese character boutique catalog, realistic scale and texture, not vector illustrations. No text or logos anywhere.
Strict layout, four objects per row from left to right:
Row 1: silver circular electronic portrait display badge like reference, pair of collectible character art cards fanned, enamel gold edged diecut chibi bee fairy pin, collectible chibi bee fairy vinyl figurine on clear base.
Row 2: folded white character T-shirt, canvas tote with character print, green spiral illustrated journal, creamy white ceramic mug with bee fairy.
Row 3: elegant bee and emerald pendant on gold chain, mint mechanical keyboard with honey-yellow keys, white over-ear headphones with character on earcup, tiny mint desk fan.
Row 4: branded honey cookie packet with cookies, black vinyl record protruding from square illustrated album sleeve, small cute smart robotic companion toy with bee antennae and dark LED face, plush bee fairy doll with green dress.
Output just one high-resolution square contact sheet, no labels or UI.
