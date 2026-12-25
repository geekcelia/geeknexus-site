"""Generate both static goods pages from the shared concept catalog."""
import json
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
PRODUCTS = json.loads((ROOT / 'tools/goods-catalog.json').read_text(encoding='utf-8'))
SERIES = {
    'collect': {'zh': '随身收藏', 'en': 'Collectibles'},
    'daily': {'zh': '日常生活', 'en': 'Everyday'},
    'tech': {'zh': '数码与轻食', 'en': 'Tech & treats'},
    'special': {'zh': '限定企划', 'en': 'Special editions'},
}
COPY = {
    "zh": {
        "lang": "zh-CN",
        "path": "goods",
        "other": "/en/goods/",
        "locale": "EN",
        "brand": "极客寰宇",
        "home": "/zh/",
        "homeLabel": "官网首页",
        "company": "公司",
        "companyPath": "/zh/company/",
        "nav": "IP 周边",
        "title": "IP 周边 | 极客寰宇",
        "desc": "极客寰宇蜜蜂精灵周边图鉴：电子吧唧、IP 小卡、潮玩、生活用品和数码周边。概念展示，尚未开售。",
        "h1": "把喜欢，",
        "h2": "带在身边。",
        "intro": "从电子吧唧和 IP 小卡开始，看看蜜蜂精灵还能变成哪些随身小物。",
        "browse": "浏览周边图鉴",
        "caption": "蜜蜂精灵系列",
        "notice": "AI 概念图 · 尚未开售",
        "collection": "周边图鉴",
        "all": "全部",
        "details": "查看设计",
        "character": "熟悉的她，新的相遇",
        "characterText": "周边从极客寰宇已有的蜜蜂精灵形象出发。金色触角、绿色服饰与蜂巢元素，会成为这个小小收藏世界的共同记号。",
        "faq": "你可能想知道",
        "q1": "现在可以购买吗？",
        "a1": "还不可以。目前没有开放下单、预售、订金或付款入口。正式开售时，会明确公布商品信息与购买方式。",
        "q2": "图里的功能和外观已经确定了吗？",
        "a2": "没有。这里展示的是设计概念，尤其电子吧唧的屏幕、续航及交互方式，需要完成打样和验证后才能确定。",
        "q3": "哪些周边正在筹备？",
        "a3": "电子吧唧和 IP 小卡正在筹备。其余是创意提案，你可以在详情里告诉我们最想看到哪一款。",
        "contact": "一起想想下一款",
        "contactText": "想交流周边创意或洽谈设计、打样合作？欢迎通过公司邮箱联系。暂不接受订单。",
        "contactLink": "邮件交流",
        "subject": "蜜蜂精灵周边建议",
        "footer": "上海极客寰宇科技有限公司",
        "close": "关闭",
        "dialogNote": "仅为概念示意，外观、规格和发售时间待定。",
        "alt": "蜜蜂精灵电子吧唧和角色小卡的概念陈列",
        "charAlt": "极客寰宇金发蜜蜂精灵 IP 形象",
        "skip": "跳到主要内容",
        "search": "搜索周边或品类",
        "empty": "没有匹配的周边，试试其他关键词。",
        "reset": "清除筛选",
        "ideas": "同类灵感",
        "status": "筹备中",
        "idea": "创意提案"
    },
    "en": {
        "lang": "en",
        "path": "en/goods",
        "other": "/goods/",
        "locale": "中文",
        "brand": "Geek Nexus",
        "home": "/",
        "homeLabel": "Home",
        "company": "Company",
        "companyPath": "/company/",
        "nav": "Collectibles",
        "title": "IP Collectibles | Geek Nexus",
        "desc": "Browse bee fairy badges, character cards, toys, everyday objects and tech concepts from Geek Nexus. Not yet for sale.",
        "h1": "A little character.",
        "h2": "Everywhere you go.",
        "intro": "From electronic badges to character cards, meet the bee fairy in a new form.",
        "browse": "Browse the collection",
        "caption": "Bee fairy collection",
        "notice": "AI concepts · Not for sale",
        "collection": "The collection",
        "all": "All",
        "details": "View design",
        "character": "A familiar face. A new format.",
        "characterText": "Our existing bee-fairy character is the starting point: golden antennae, green clothing and honeycomb details connect each idea to the same creative world.",
        "faq": "Before you ask",
        "q1": "Can I buy these now?",
        "a1": "Not yet. There is no checkout, preorder, deposit or payment collection. Product details and purchase instructions will be published when a release is confirmed.",
        "q2": "Are the appearance and features final?",
        "a2": "No. These are design concepts. In particular, the electronic badge display, battery and interaction details require prototyping and validation.",
        "q3": "Which designs are in development?",
        "a3": "The electronic badge and character cards are in development. The other designs are ideas. Tell us which one you’d like to see next.",
        "contact": "What should come next?",
        "contactText": "Have a collectible idea, or want to discuss design and prototyping? Contact our team by email. We are not accepting orders.",
        "contactLink": "Email our team",
        "subject": "Bee fairy design ideas",
        "footer": "Geek Nexus Technology Limited",
        "close": "Close",
        "dialogNote": "Concept only. Design, specifications and release dates are not final.",
        "alt": "Concept display of a bee-fairy electronic badge and character cards",
        "charAlt": "Geek Nexus golden-haired bee-fairy character",
        "skip": "Skip to content",
        "search": "Search items or categories",
        "empty": "No matches. Try a different search.",
        "reset": "Clear filters",
        "ideas": "Related ideas",
        "status": "In development",
        "idea": "Design idea"
    }
}


def render_item(product, lang, c):
    key = escape(product['id'])
    series = product['series']
    tile = int(product['tile'])
    name, category, ideas, description = map(escape, product[lang])
    status = c['status'] if key in ('badge', 'card') else c['idea']
    subject = quote(COPY[lang]['subject'] + ': ' + product[lang][0])
    return f'''<article class="product" data-product="{key}" data-series="{escape(series)}">
  <div class="art" aria-hidden="true"><div class="tile col-{tile % 4} row-{tile // 4}"></div></div>
  <div class="meta"><span>{category}</span><span>{status}</span></div>
  <h3>{name}</h3>
  <button hidden type="button" data-details aria-haspopup="dialog" aria-label="{c['details']}: {name}">↗</button>
  <div class="notes">
    <p data-description>{description}</p>
    <h4>{c['ideas']}</h4>
    <p data-ideas>{ideas}</p>
    <a class="button" href="mailto:hello@geeknexus.ai?subject={subject}">{c['contactLink']} ↗</a>
  </div>
</article>'''


for lang, values in COPY.items():
    c = {k: escape(v) for k, v in values.items()}
    url = 'https://www.geeknexus.ai/' + c['path'] + '/'
    labels = {'all': c['all'], **{k: escape(v[lang]) for k, v in SERIES.items()}}
    filters = '\n'.join(
        f'<button type="button" data-filter="{key}" aria-pressed="{str(key == "all").lower()}">{name}</button>'
        for key, name in labels.items()
    )
    products = '\n'.join(render_item(p, lang, c) for p in PRODUCTS)
    body=f'''<!doctype html>
<html lang="{c['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="color-scheme" content="light dark">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'self'; script-src 'self'; font-src 'self'; connect-src 'none'; base-uri 'none'; form-action 'none'; object-src 'none'">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="zh-CN" href="https://www.geeknexus.ai/goods/">
<link rel="alternate" hreflang="en" href="https://www.geeknexus.ai/en/goods/">
<link rel="alternate" hreflang="x-default" href="https://www.geeknexus.ai/goods/">
<meta property="og:title" content="{c['title']}">
<meta property="og:description" content="{c['desc']}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://www.geeknexus.ai/goods/assets/collectibles-concept.webp">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/assets/geek-nexus-logo-mark.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon-white-v2.png">
<link rel="stylesheet" href="/goods/goods.css?v=atlas1">
<script type="module" src="/reading-mode.mjs">
</script>
<script type="module" src="/goods/goods.mjs?v=atlas1">
</script>
</head>
<body>
<a class="skip" href="#main">{c['skip']}</a>
<header class="header">
<a class="brand" href="{c['home']}">
<img src="/assets/geek-nexus-logo-mark.png" width="38" height="38" alt="">
<span>{c['brand']}</span>
</a>
<nav aria-label="{c['nav']}">
<a href="{c['home']}">{c['homeLabel']}</a>
<a href="{c['companyPath']}">{c['company']}</a>
<a href="#collection" aria-current="page">{c['nav']}</a>
<a class="locale" href="{c['other']}">{c['locale']}</a>
</nav>
</header>
<main id="main">
<section class="hero" aria-labelledby="hero-title">
<div>
<p class="eyebrow">{c['caption']}</p>
<h1 id="hero-title">{c['h1']}<span>{c['h2']}</span>
</h1>
<p class="intro">{c['intro']}</p>
<a class="button" href="#collection">{c['browse']}</a>
</div>
<figure>
<img class="hero-photo" src="/goods/assets/collectibles-concept.webp" width="1536" height="1024" fetchpriority="high" alt="{c['alt']}">
<figcaption>{c['notice']}</figcaption>
</figure>
</section>
<section class="section" id="collection" aria-labelledby="collection-title">
<div class="heading">
  <h2 id="collection-title">{c['collection']}</h2>
  <span id="result-count" role="status"></span>
  <input hidden type="search" maxlength="64" autocomplete="off" id="search" aria-label="{c['search']}" placeholder="{c['search']}">
</div>
<div class="filters" hidden role="group" aria-label="{c['collection']}">
{filters}
</div>
<div class="product-grid">
{products}
</div>
<div hidden id="empty"><p>{c['empty']}</p><button type="button" id="reset">{c['reset']}</button></div>
</section>
<section class="section character" aria-labelledby="character-title">
<figure>
<img src="/goods/assets/character.webp" width="1024" height="1536" loading="lazy" alt="{c['charAlt']}">
</figure>
<div>
<h2 id="character-title">{c['character']}</h2>
<p>{c['characterText']}</p>
</div>
</section>
<section class="section qa" aria-labelledby="faq-title">
<h2 id="faq-title">{c['faq']}</h2>
<div>
<details open>
<summary>{c['q1']}</summary>
<p>{c['a1']}</p>
</details>
<details>
<summary>{c['q2']}</summary>
<p>{c['a2']}</p>
</details>
<details>
<summary>{c['q3']}</summary>
<p>{c['a3']}</p>
</details>
</div>
</section>
<section class="section">
<div class="contact">
<h2>{c['contact']}</h2>
<p>{c['contactText']}</p>
<a class="button" href="mailto:hello@geeknexus.ai?subject={quote(c['subject'])}">{c['contactLink']} ↗</a>
<p>hello@geeknexus.ai</p>
</div>
</section>
</main>
<footer>
<span>© 2026 {c['footer']}</span>
<a href="{c['home']}">{c['homeLabel']} ↗</a>
</footer>
<dialog id="product-dialog" aria-labelledby="dialog-title" aria-describedby="dialog-note">
<button class="dialog-close" type="button" aria-label="{c['close']}">×</button>
<div class="dialog-layout">
<div id="dialog-art"></div>
<div class="dialog-copy">
<p id="dialog-status"></p>
<h2 id="dialog-title"></h2>
<div id="dialog-details"></div>
<p id="dialog-note">{c['dialogNote']}</p>
</div>
</div>
</dialog>
</body>
</html>
'''
    folder = ROOT / c['path']
    folder.mkdir(parents=True, exist_ok=True)
    (folder / 'index.html').write_text(body, encoding='utf-8')
