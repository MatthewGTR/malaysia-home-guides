from pathlib import Path
from html import escape as e
import json
MARKET=json.loads((Path(__file__).resolve().parents[1]/'src/market.json').read_text())

def kind(a,second=False):
    if second:return 'columns' if a['slug'] in ['commercial','agricultural','putrajaya-sales'] else 'pins'
    return {'house-prices':'trend','million-ringgit':'rings','housing-types':'ranking','local-markets':'dots','housing-stock':'pairs','commercial':'pins','agricultural':'pins','putrajaya-sales':'pins'}.get(a['slug'],'columns')

def bars(a,second=False):
    vs=a['second'] if second else a['values']
    names=list(map(e,a['labels']))
    title='Total transaction value · RM million' if second else e(a['metric'])
    high=max(vs) or 1
    labels=[f'{v:,.2f}' if second else f'{v:g}%' if a['unit']=='%' else f'{a["unit"]}{v:,}' for v in vs]
    t=kind(a,second)
    block=''
    if t=='trend':
        base=min(vs);gap=high-base or 1
        pts=[(60+150*i,122-92*(v-base)/gap) for i,v in enumerate(vs)]
        path=' '.join(f'{x},{y:.2f}' for x,y in pts)
        block=f'''<svg class="trendline" viewBox="0 0 420 158" aria-hidden="true"><defs><linearGradient id="fade" x2="0" y2="1"><stop stop-color="currentColor" stop-opacity=".46"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></linearGradient></defs><path d="M60 30H360M60 76H360M60 122H360" stroke="#fff3" stroke-dasharray="4 5"/><polygon points="60,150 {path} 360,150" fill="url(#fade)"/><polyline points="{path}" stroke="currentColor" stroke-width="4" fill="none"/>'''
        for (x,y),l in zip(pts,labels):
            block+=f'<circle cx="{x}" cy="{y}" r="6" fill="currentColor" stroke="white" stroke-width="3"/><text x="{x}" y="{y-14}" text-anchor="middle" fill="white" font-size="16" font-weight="700">{l}</text>'
        block+='</svg><div class="dates">'+''.join(f'<span>{n}</span>' for n in names)+'</div>'
    if t=='rings':
        for i,v in enumerate(vs):
            block+=f'<div><div class="dial"><svg viewBox="0 0 110 110" aria-hidden="true"><circle cx="55" cy="55" r="47"/><circle cx="55" cy="55" r="47" pathLength="100" stroke-dasharray="{v} 100" transform="rotate(-90 55 55)"/></svg><b>{labels[i]}</b></div>{names[i]}</div>'
    if t in ['ranking','dots','pairs']:
        for i,v in enumerate(vs):
            if t=='pairs' and i%2==0:block+='<strong>'+['Households','Living quarters'][i//2]+'</strong>'
            n=names[i][:4] if t=='pairs' else names[i]
            block+=f'<div><span>{n}</span><b>{labels[i]}</b><section><i style="width:{100*v/high:.4f}%"></i></section></div>'
    if t in ['columns','pins']:
        for n,v,l in zip(names,vs,labels):
            block+=f'<div><section><i style="height:{100*v/high:.4f}%"><b>{l}</b></i></section>{n}</div>'
    note=''
    if len(vs)==3 and vs[0]:
        change=100*(vs[-1]/vs[0]-1)
        note=f'<div class="delta">{change:+.1f}% <span>vs {names[0]}</span></div>'
    desc=' · '.join(f'{n} {l}' for n,l in zip(names,labels))
    return f'''<figure class="plot"><figcaption>{title}</figcaption>{note}<div class="graph {t}" role="img" aria-label="{e(desc)}">{block}</div><small>{"DOSM" if t=="pairs" else "NAPIC"} · {e(a["period"])}</small></figure>'''
