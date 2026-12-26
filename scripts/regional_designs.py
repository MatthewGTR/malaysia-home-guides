"""Ten individually composed regional editorial websites. The public source content is shared only as structured data."""
from html import escape as e

DESIGNS = {
    "kuala-lumpur": {"name": "KL & Putrajaya Home Guide", "mark":"KL", "family":"urban", "label":"City living & home decisions", "section":"The city guide", "note":"Plan your city routine."},
    "selangor": {"name":"Selangor Home Guide","mark":"S","family":"suburban","label":"Neighbourhood living","section":"Find your next neighbourhood","note":"Daily life comes first."},
    "johor": {"name":"Johor Home Guide","mark":"J","family":"business","label":"Property & everyday life","section":"Guides for your next move","note":"Practical decisions for Johor."},
    "penang": {"name":"Penang Home Guide","mark":"P","family":"heritage","label":"Island & mainland living","section":"The latest property reading","note":"Understand the place before the property."},
    "kedah-perlis": {"name":"Kedah & Perlis Home Guide","mark":"KP","family":"rural","label":"Homes, towns & quieter living","section":"A slower, clearer search","note":"Compare what really matters."},
    "perak": {"name":"Perak Home Guide","mark":"P","family":"gallery","label":"Neighbourhoods & property essentials","section":"Read the practical guides","note":"Explore your options with care."},
    "negeri-sembilan-melaka":{"name":"Negeri Sembilan & Melaka Home Guide","mark":"NM","family":"southern","label":"Home and heritage","section":"The home-search collection","note":"A place that supports daily life."},
    "east-coast":{"name":"East Coast Home Guide","mark":"EC","family":"coastal","label":"Pahang · Terengganu · Kelantan","section":"Practical coastal living guides","note":"Prepare for your property journey."},
    "sabah-labuan":{"name":"Sabah & Labuan Home Guide","mark":"SL","family":"tropical","label":"Home search & everyday connections","section":"Explore the local guides","note":"Look beyond the listing."},
    "sarawak":{"name":"Sarawak Home Guide","mark":"S","family":"river","label":"Homes, routines & local context","section":"Property guides & field notes","note":"Make a grounded decision."},
}

def minutes(a):
    return max(2, round(sum(len((h+' '+p).split()) for h,p in a['sections'])/170))

def head(title,desc,css):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc,quote=True)}"><meta name="robots" content="noindex, follow"><link rel="stylesheet" href="{e(css,quote=True)}"></head>'

def header(r,home,guide,about):
    d=DESIGNS[r['slug']]
    return f'''<header class="site-header"><nav class="nav wrap" aria-label="Main navigation"><a class="brand" href="{home}" aria-label="{e(r['name'])} homepage"><span class="mark" aria-hidden="true">{e(d['mark'])}</span><span class="brand-text"><span class="brand-name">{e(d['name'])}</span><span class="network">Malaysia Home Guide</span></span></a><div class="nav-links"><a href="{home}">Home</a><a href="{guide}">Guides</a><a href="{about}">About</a></div></nav></header>'''

def footer(r,home,guide,about):
    d=DESIGNS[r['slug']]
    return f'''<footer class="site-footer" id="publisher"><div class="wrap footer-inner"><div class="footer-identity"><a class="brand" href="{home}"><span class="mark">{e(d['mark'])}</span><span class="brand-text"><span class="brand-name">{e(d['name'])}</span><span class="network">Malaysia Home Guide</span></span></a><p>Malaysia Home Guide is a regional editorial project published by Ursa Warrior Technology Sdn Bhd. These pages provide general information, not property transactions or professional advice.</p></div><div class="footer-links"><a href="{guide}">All guides</a><a href="{about}">About</a></div></div><div class="wrap footer-bottom"><span>© 2026 Malaysia Home Guide</span><span>Editorial preview · Illustrative imagery · No user data collected</span></div></footer>'''

def intro(r,extra=""):
    d=DESIGNS[r['slug']]
    return f'''<div class="hero-copy {extra}"><span class="kicker">{e(d['label'])}</span><h1>{e(r['headline'])}</h1><p>{e(r['description'])}</p><a class="primary-link" href="#guides">Explore the guides <span aria-hidden="true">→</span></a></div>'''

def photo(r,extra="",prefix=""):
    w,h=(960,700) if r['slug']=="kuala-lumpur" else (512,340)
    return f'''<figure class="hero-photo {extra}"><img src="{prefix}assets/hero.jpg" width="{w}" height="{h}" alt="AI-generated illustration of a Malaysian residential setting" fetchpriority="high"><figcaption>AI-generated illustration</figcaption></figure>'''

def focus(r,extra=""):
    return f'''<section class="focus {extra}" aria-label="Guide topics"><h2>What to consider</h2><div class="focus-items">{''.join(f'<div class="focus-item"><span class="focus-icon" aria-hidden="true"></span><span>{e(x)}</span></div>' for x in r['focus'])}</div></section>'''

def guide(a,href,extra=""):
    return f'''<a class="guide-card {extra}" href="{e(href,quote=True)}"><div class="guide-text"><span class="category">{e(a['category'])}</span><h3>{e(a['title'])}</h3><p>{e(a['deck'])}</p></div><div class="guide-bottom"><span>{minutes(a)} min read</span><span class="read-link">Read guide <span aria-hidden="true">→</span></span></div></a>'''

def guides(r,extra=""):
    d=DESIGNS[r['slug']]
    return f'''<section class="guides-section {extra}" id="guides"><div class="section-heading"><div><span class="kicker">Property guides</span><h2>{e(d['section'])}</h2></div><p>Original articles and checklists for your home search in {e(r['name'])}.</p></div><div class="guide-grid">{''.join(guide(a,'guides/'+a['slug']+'.html','featured' if i==0 else '') for i,a in enumerate(r['articles']))}</div></section>'''

def about(r,extra=""):
    return f'''<section class="about {extra}" id="about"><div><span class="kicker">About this guide</span><h2>Local context. Clearer decisions.</h2><p>We cover practical property-search questions across {e(r['areas'])}. Our articles help you compare choices and prepare useful questions, without pretending that one property or neighbourhood is right for everyone.</p></div><div class="publisher"><h3>Who publishes this guide?</h3><p>Malaysia Home Guide is published by Ursa Warrior Technology Sdn Bhd as a regional editorial project. Always independently verify property-specific claims and obtain professional advice where needed.</p></div></section>'''

def home(r):
    slug=r['slug']; d=DESIGNS[slug]
    a,b=r['articles'][:2]
    content=""
    if slug=="kuala-lumpur":
        content=f'''<main><div class="urban-hero">{photo(r,'urban-photo')}<div class="urban-overlay"></div><div class="wrap">{intro(r)}</div></div><div class="wrap">{focus(r,'urban-focus')}{guides(r,'urban-guides')}{about(r,'urban-about')}</div></main>'''
    elif slug=="selangor":
        content=f'''<main class="wrap"><section class="suburban-hero">{photo(r,'suburban-photo')}{intro(r)}</section><div class="suburban-grid">{guides(r,'suburban-guides')}{focus(r,'suburban-focus')}</div>{about(r,'suburban-about')}</main>'''
    elif slug=="johor":
        content=f'''<main class="wrap"><section class="business-intro">{intro(r)}</section><section class="business-feature" id="guides">{photo(r,'business-photo')}<div class="business-lead"><span class="kicker">Featured guide</span>{guide(a,'guides/'+a['slug']+'.html','featured')}</div></section><div class="business-second"><div><div class="section-heading"><h2>More from Johor</h2></div>{guide(b,'guides/'+b['slug']+'.html')}</div>{focus(r,'business-focus')}</div>{about(r,'business-about')}</main>'''
    elif slug=="penang":
        content=f'''<main class="wrap"><section class="heritage-intro">{intro(r)}</section><section class="heritage-edition" id="guides"><div class="heritage-main">{photo(r,'heritage-photo')}<div class="heritage-caption"><span class="kicker">Penang property reading</span><h2>Homes on both sides.</h2><p>Compare the everyday journey, the neighbourhood and the home itself.</p></div></div><aside class="heritage-articles" aria-label="Property guides"><h2>Latest guides</h2>{guide(a,'guides/'+a['slug']+'.html','featured')}{guide(b,'guides/'+b['slug']+'.html')}</aside></section>{focus(r,'heritage-focus')}{about(r,'heritage-about')}</main>'''
    elif slug=="kedah-perlis":
        content=f'''<main><section class="rural-hero wrap">{intro(r)}{photo(r,'rural-photo')}</section><div class="rural-topics"><div class="wrap">{focus(r,'rural-focus')}</div></div><div class="wrap">{guides(r,'rural-guides')}{about(r,'rural-about')}</div></main>'''
    elif slug=="perak":
        content=f'''<main class="wrap"><section class="gallery-hero">{photo(r,'gallery-photo')}{intro(r)}</section><section class="gallery-articles" id="guides"><div class="gallery-lead"><span class="kicker">Property reading</span><h2>Read, compare, decide.</h2>{guide(a,'guides/'+a['slug']+'.html','featured')}</div><div class="gallery-secondary">{focus(r,'gallery-focus')}{guide(b,'guides/'+b['slug']+'.html')}</div></section>{about(r,'gallery-about')}</main>'''
    elif slug=="negeri-sembilan-melaka":
        content=f'''<main class="wrap"><div class="southern-edition"><aside class="southern-rail">{focus(r,'southern-focus')}<div class="rail-note"><p>{e(d['note'])}</p><a href="#guides">Read the guides →</a></div></aside><section class="southern-main">{intro(r)}{photo(r,'southern-photo')}</section></div>{guides(r,'southern-guides')}{about(r,'southern-about')}</main>'''
    elif slug=="east-coast":
        content=f'''<main><section class="coastal-hero">{photo(r,'coastal-photo')}<div class="wrap coastal-copy">{intro(r)}</div></section><div class="wrap coast-content">{focus(r,'coastal-focus')}{guides(r,'coastal-guides')}{about(r,'coastal-about')}</div></main>'''
    elif slug=="sabah-labuan":
        content=f'''<main class="wrap"><section class="tropical-hero"><div class="tropical-visual">{photo(r,'tropical-photo')}<div class="tropical-caption">{e(d['note'])}</div></div>{intro(r)}</section><div class="tropical-content">{guides(r,'tropical-guides')}<aside class="tropical-side">{focus(r,'tropical-focus')}</aside></div>{about(r,'tropical-about')}</main>'''
    elif slug=="sarawak":
        content=f'''<main class="wrap"><div class="river-grid"><div class="river-main">{intro(r)}<section id="guides" class="river-guides"><div class="section-heading"><h2>Property field notes</h2></div>{guide(a,'guides/'+a['slug']+'.html','featured')}{guide(b,'guides/'+b['slug']+'.html')}</section></div><aside class="river-side">{photo(r,'river-photo')}{focus(r,'river-focus')}</aside></div>{about(r,'river-about')}</main>'''
    else: raise RuntimeError(slug)
    return head(f"{r['name']} Property Guides | Malaysia Home Guide",r['description'],'assets/site.css')+f'<body class="theme-{d["family"]} home-page">'+header(r,'./','./#guides','./#about')+content+footer(r,'./','./#guides','./#about')+'</body></html>'

def article(r,a):
    d=DESIGNS[r['slug']]; others=[x for x in r['articles'] if x!=a]
    sections=''.join(f'<section id="section-{i}"><h2>{e(h)}</h2><p>{e(p)}</p></section>' for i,(h,p) in enumerate(a['sections'],1))
    toc=''.join(f'<li><a href="#section-{i}">{e(h)}</a></li>' for i,(h,p) in enumerate(a['sections'],1))
    hero=f'''<header class="article-head"><nav class="breadcrumb" aria-label="Breadcrumb"><a href="../">Home</a><span aria-hidden="true">/</span><a href="../#guides">Guides</a><span aria-hidden="true">/</span><span>{e(a['category'])}</span></nav><span class="kicker">{e(r['name'])} · {e(a['category'])}</span><h1>{e(a['title'])}</h1><p class="article-deck">{e(a['deck'])}</p><div class="article-meta"><span>Malaysia Home Guide editorial team</span><time datetime="2026-12-26">26 December 2026 · {minutes(a)} min read</time></div></header>'''
    return head(f"{a['title']} | {r['name']} Property Guide",a['deck'],'../assets/site.css')+f'<body class="theme-{d["family"]} article-page">'+header(r,'../','../#guides','../#about')+f'''<main class="wrap article-wrap"><div class="article-intro">{hero}{photo(r,'article-photo','../')}</div><div class="article-grid"><article class="article-body">{sections}<div class="disclaimer">This regional guide is general educational information, not financial, legal or valuation advice. Verify property-specific facts and current requirements with the appropriate parties and qualified professionals before making commitments.</div></article><aside class="article-toc"><h2>In this guide</h2><ul>{toc}</ul><a href="../#guides">All {e(r['short'])} guides →</a></aside></div>{f'<section class="related"><h2>Read next</h2>{guide(others[0],others[0]["slug"]+".html")}</section>' if others else ''}</main>'''+footer(r,'../','../#guides','../#about')+'</body></html>'
