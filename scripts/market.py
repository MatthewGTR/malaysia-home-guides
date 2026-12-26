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
