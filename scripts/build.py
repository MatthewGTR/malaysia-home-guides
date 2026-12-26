#!/usr/bin/env python3
"""Generate one portable static site per region, plus a regional directory."""
import json, html, shutil, pathlib, re
root=pathlib.Path(__file__).resolve().parents[1]
src=root/'src'; out=root
regions=json.loads((src/'regions.json').read_text())
from html import escape as e
from regional_designs import home, article, editions, path, SPONSOR, head as region_head, header as region_header, footer as region_footer
from market import MARKET, page
editions(regions)
def write(p,s):
    p.parent.mkdir(parents=True,exist_ok=True); p.write_text(s,encoding='utf-8')
def link(p): return e(p,quote=True)
def head(title,desc,css):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title><meta name="description" content="{e(desc,quote=True)}"><meta name="robots" content="noindex, follow"><meta name="theme-color" content="#203f36"><link rel="stylesheet" href="{link(css)}"></head>'
def header(name,home,guide,about):
    return f'''<header class="topbar"><nav class="nav shell" aria-label="Main navigation"><a class="brand" href="{home}" aria-label="{e(name)} homepage"><span class="brand-mark" aria-hidden="true">H</span><span><span class="brand-title">MALAYSIA PROPERTY PRESS</span><span class="brand-sub">{e(name)} · Regional guide</span></span></a><div class="nav-links"><a href="{home}">Home</a><a href="{guide}">Regions</a><a href="{about}">About</a></div></nav></header><aside class="preview"><div class="shell"><span>Regional editorial preview · Informational content only</span></div></aside>'''
def footer(name,home,guide,about):
    return f'''<footer class="footer" id="publisher"><div class="shell"><div class="footrow"><div><a class="brand" href="{home}"><span class="brand-mark" aria-hidden="true">H</span><span><span class="brand-title">MALAYSIA PROPERTY PRESS</span><span class="brand-sub">{e(name)} · Regional guide</span></span></a></div><div class="footlinks"><a href="{guide}">Regions</a><a href="{about}">About</a></div></div><div class="footnote"><span>{SPONSOR}</span></div></div></footer>'''
def minutes(a): return max(2, round(sum(len((h+' '+p).split()) for h,p in a['sections'])/170))
def card(a,href,featured=False):
    cls='guidecard featured' if featured else 'guidecard'
    return f'''<a class="{cls}" href="{link(href)}"><div><span class="category">{e(a['category'])}</span><h3>{e(a['title'])}</h3><p>{e(a['deck'])}</p></div><div class="cardfoot"><span class="meta">{minutes(a)} min read · Editorial guide</span><span class="readmore">Read guide →</span></div></a>'''
def directory():
    cards=''.join(f'<a class="regioncard" data-region="{e(r["name"]+" "+r["areas"],quote=True)}" href="{r["slug"]}/"><img src="{r["slug"]}/assets/hero.jpg" alt="AI-generated Malaysian residential illustration" width="960" height="700" loading="lazy"><div class="regioncontent"><span class="category">{e(r["publication"])}</span><h2>{e(r["name"])}</h2><p>{e(r["headline"])}</p><span class="readmore">Read local stories →</span></div></a>' for r in regions)
    return head('Malaysia Property Press | Regional news','Local housing, land and development stories across Malaysia.','assets/site.css')+'<body><header class="topbar"><nav class="nav shell" aria-label="Main navigation"><a class="brand" href="./"><span class="brand-mark" aria-hidden="true">H</span><span><span class="brand-title">MALAYSIA PROPERTY PRESS</span><span class="brand-sub">Regional editorial network</span></span></a><div class="nav-links"><a href="#regions">Regions</a></div></nav></header><aside class="preview"><div class="shell">Regional coverage · Images are illustrative</div></aside><main class="shell"><section class="directoryhero"><span class="label">Local property news</span><h1>What’s happening on your street?</h1><p>Follow stalled projects, land disputes, public spending and residents’ complaints across 10 regions.</p></section><section id="regions"><div class="filter"><label for="region-search">Find your region</label><input id="region-search" type="search" placeholder="Search region or town" autocomplete="off"></div><p id="result-count" class="meta" aria-live="polite" style="margin-bottom:16px">10 regional publications</p><div class="regiongrid">'+cards+'</div><p class="empty hidden" id="empty">No regions match this search. Try a different town or region.</p></section></main>'+footer('Regional network','./','#regions','#publisher')+'''<script>const input=document.getElementById("region-search"),cards=[...document.querySelectorAll("[data-region]")];function filter(){let q=input.value.toLocaleLowerCase().trim(),count=0;cards.forEach(c=>{let ok=c.dataset.region.toLocaleLowerCase().includes(q);c.classList.toggle("hidden",!ok);if(ok)count++});document.getElementById("result-count").textContent=count+" regional publication"+(count===1?"":"s");document.getElementById("empty").classList.toggle("hidden",count!==0)}input.addEventListener("input",filter);</script></body></html>'''
def build():
    out.mkdir(exist_ok=True); write(out/'.nojekyll',''); write(out/'index.html',directory()); (out/'assets').mkdir(exist_ok=True); shutil.copy(src/'site.css',out/'assets/site.css')
    for r in regions:
        d=out/r['slug']; (d/'assets').mkdir(parents=True,exist_ok=True); write(d/'assets/site.css',(src/'regional-base.css').read_text()+'\n'+(src/'themes'/f'{r["slug"]}.css').read_text()+'\n'+(src/'market.css').read_text()); write(d/'index.html',home(r))
        for item in MARKET[r['slug']]:
            write(d/'market'/(item['slug']+'.html'),page(r,item,region_head,region_header,region_footer))
        image=src/'images'/f'{r["slug"]}.jpg'
        if not image.is_file(): raise RuntimeError(f'Missing image: {image}')
        shutil.copy(image,d/'assets/hero.jpg')
        for a in r['articles']+r['archive']: write(d/path(a),article(r,a))
    print(f'Generated {len(regions)} independent regional homepages, {sum(len(r["articles"]) for r in regions)} stories, 100 market articles, 20 archived guides and a directory.')
if __name__=='__main__': build()
