#!/usr/bin/env python3
import policies
from finder import directory_body
from standalone import external_page, forward
"""Generate one portable static site per region, plus a regional directory."""
import json, html, shutil, pathlib, re
root=pathlib.Path(__file__).resolve().parents[1]
src=root/'src'; out=root
regions=json.loads((src/'regions.json').read_text())
from html import escape as e
from regional_designs import editions, path, SPONSOR
from market import MARKET
from editions import front,inside
editions(regions)
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True); p.write_text(s,encoding='utf-8')
def link(p): return e(p,quote=True)
def head(title,desc,css):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc,quote=True)}"><meta name="robots" content="noindex, follow"><meta name="theme-color" content="#203f36"><link rel="stylesheet" href="{link(css)}"></head>'
def header(name,home,guide,about):
    return f'''<header class="topbar"><nav class="nav shell" aria-label="Main navigation"><a class="brand" href="{home}" aria-label="{e(name)} homepage"><span class="brand-mark" aria-hidden="true">M</span><span><span class="brand-title">MALAYSIA PROPERTY PRESS</span><span class="brand-sub">{e(name)} · Local stories</span></span></a><div class="nav-links"><a href="{home}">Home</a><a href="{guide}">Regions</a><a href="{about}">About</a></div></nav></header><aside class="preview"><div class="shell"><span>Regional editorial preview · Informational content only</span></div></aside>'''
def footer(name,home,guide,about):
    return f'''<footer class="footer" id="publisher"><div class="shell"><div class="footrow"><div><a class="brand" href="{home}"><span class="brand-mark" aria-hidden="true">M</span><span><span class="brand-title">MALAYSIA PROPERTY PRESS</span><span class="brand-sub">{e(name)} · Local stories</span></span></a></div><div class="footlinks"><a href="{guide}">Regions</a><a href="{about}">About</a></div></div><div class="footnote"><span>{SPONSOR}</span></div></div></footer>'''
def minutes(a): return max(2, round(sum(len((h+' '+p).split()) for h,p in a['sections'])/170))
def card(a,href,featured=False):
    cls='guidecard featured' if featured else 'guidecard'
    return f'''<a class="{cls}" href="{link(href)}"><div><span class="category">{e(a['category'])}</span><h3>{e(a['title'])}</h3><p>{e(a['deck'])}</p></div><div class="cardfoot"><span class="meta">{minutes(a)} min read · Editorial guide</span><span class="readmore">Read guide →</span></div></a>'''
def directory(hosts):
    return head('Malaysia Property Press | Regional news','Local housing, land and development stories across Malaysia.','assets/site.css')+'<body>'+directory_body(regions,hosts)+policies.directory_notice()+footer('Regional network','./','#regions','#publisher')+'</body></html>'
def articles(r):
    from editions import shell
    yield 'index.html',front(r)
    yield from policies.render(r,shell)
    for a in MARKET[r['slug']]:
        yield 'market/'+a['slug']+'.html',inside(r,a)
    for a in r['articles']+r['archive']+[r['insight']]+r['reports']:
        yield path(a),inside(r,a)
        if 'zh' in a:yield 'zh/'+a['slug']+'.html',inside(r,a,True)

def build(out=root,local=False):
    hosts=json.loads((src/'origins.json').read_text())
    assert set(hosts)==set(r['slug'] for r in regions) and len(set(hosts.values()))==10
    out.mkdir(exist_ok=True)
    write(out/'.nojekyll','')
    write(out/'index.html',directory({} if local else hosts))
    (out/'assets').mkdir(exist_ok=True)
    shutil.copy(src/'site.css',out/'assets/site.css')
    for r in regions:
        key=r['slug']
        d=out/key
        (d/'assets').mkdir(parents=True,exist_ok=True)
        if local:
            from desks import extras
            extras(r,d,hosts[key])
            for pic in (root/key/'assets').glob('view-*.webp'):
                shutil.copyfile(pic,d/'assets'/pic.name)
        write(d/'assets/site.css',(src/'editions.css').read_text())
        for rel,markup in articles(r):
            if not local:
                markup=forward(external_page(markup,key,hosts[key],rel))
            write(d/rel,markup)
    if not local:
        print('Built the GitHub directory and 255 forwards to the ten standalone sites.')
if __name__=='__main__': build()
