from pathlib import Path
from html import escape as e
import json
MARKET=json.loads((Path(__file__).resolve().parents[1]/'src/market.json').read_text())
def bars(a,second=False):
    vs=a['second'] if second else a['values']
    title='Total transaction value · RM million' if second else a['metric']
    high=max(vs)
    unit=a['unit']
    items=[]
    for label,v in zip(a['labels'],vs,strict=True):
        value=f'{v:,.2f}' if second else f'{v:g}%' if unit=='%' else f'{unit}{v:,}'
        items.append(f'<li><span>{e(label)}</span><b>{value}</b><div aria-hidden="true"><i style="width:{100*v/high:.4f}%"></i></div></li>')
    return f'<figure class="plot"><figcaption>{e(title)}</figcaption><ul>{"".join(items)}</ul></figure>'
def card(a,pre='market/'):
    return f'''<a class="report" href="{pre}{a['slug']}.html"><span class="kicker">{e(a['category'])}</span><h3>{e(a['title'])}</h3><p>{e(a['deck'])}</p><span class="report-link">Read analysis →</span></a>'''
def panel(r):
    stories=MARKET[r['slug']]
    a=stories[0]
    return f'''<section class="market" id="market"><div class="market-header"><h2>Market data</h2><span>26 December 2026</span></div><div class="spotlight">{card(a)}{bars(a)}</div><div class="reports">{''.join(card(x) for x in stories[1:])}</div></section>'''
def page(r,a,head,header,footer):
    items=MARKET[r['slug']]
    nxt=items[(items.index(a)+1)%len(items)]
    linklabel='OpenDOSM data table' if a['slug']=='housing-stock' else 'Download NAPIC workbook (XLSX)'
    links=''.join(f'<a href="{e(url)}">{linklabel} {i+1 if len(a["links"])>1 else ""}</a> ' for i,url in enumerate(a['links']))
    body=''.join(f'<section><h2>{e(h)}</h2><p>{e(p)}</p></section>' for h,p in a['sections'])
    return head(a['title']+' | '+r['publication'],a['deck'],'../assets/site.css')+f'''<body class="market-page theme-{r["family"]}">'''+header(r,'../','../#guides','../#about')+f'''<main class="wrap market-main"><a class="back" href="../#market">← All market data</a><article><span class="kicker">{e(a['category'])} · {e(a['period'])}</span><h1>{e(a['title'])}</h1><p class="standfirst">{e(a['deck'])}</p><p class="credit">{e(r['publication'])} · <time datetime="2026-12-26">26 December 2026</time></p><div class="charts">{bars(a)}{bars(a,True) if a['second'] else ''}</div><div class="data-source">{e(a['source'])} · {e(a['period'])}<br>{links}</div><div class="analysis-text">{body}</div></article><aside class="next-story"><h2>Read next</h2>{card(nxt,'')}</aside></main>'''+footer(r,'../','../#guides','../#about')+'</body></html>'
