"""The price and type tables cover the same sales but don't cross-tabulate them."""
import json
from html import escape as e
from pathlib import Path
BUDGETS=json.loads((Path(__file__).resolve().parents[1]/'src/budgets.json').read_text())
QUARTERS=['Q3 2025','Q2 2026','Q3 2026']
def snapshot(market,price,quarter):
    bands=market['series'][quarter]
    total=sum(bands)
    within=sum(bands[:price])
    plots=market['plots'][quarter]
    return within,total,plots,max(0,within-plots),min(total-plots,within)

def explorer(a):
    if not a.get('markets'):return ''
    markets=a['markets']
    d=BUDGETS[markets[0]]
    w,t,p,lo,hi=snapshot(d,3,2)
    marketSelect=('''<label>Market<select name="market">'''+''.join(f'<option value="{i}">{e(m)}</option>' for i,m in enumerate(markets))+'</select></label>') if len(markets)>1 else ''
    choices=''.join(f'<option value="{i}"{" selected" if i==3 else ""}>RM{i*100000:,}</option>' for i in range(1,11))
    rows=''.join(f'<div><b>{e(q)}</b><span><i style="width:{w0*100/t0:.5f}%"></i></span><strong>{w0*100/t0:.1f}%</strong></div>' for j,q in enumerate(QUARTERS) for w0,t0,*others in [snapshot(d,3,j)])
    data=json.dumps([dict(name=m,series=BUDGETS[m]['series'],plots=BUDGETS[m]['plots']) for m in markets],separators=(',',':')).replace('<','\\u003c')
    return f'''<section id="price-check" class="budget" aria-labelledby="budget-heading">
    <div class="rubric">NAPIC · Residential sales</div>
    <h2 id="budget-heading">How much of the market fell within budget?</h2>
    <div class="adjust" hidden>{marketSelect}<label>Price ceiling<select name="ceiling">{choices}</select></label></div>
    <div aria-live="polite" aria-atomic="true">
    <div class="location">{e(markets[0])} · Up to RM300,000</div>
    <div class="pricebars">{rows}</div>
    <div class="result"><b>{w:,} of {t:,}</b><span>Q3 2026 transactions within budget</span></div>
    <div class="bounds"><strong>After excluding vacant plots</strong>
    <div>Between {lo:,} and {hi:,} transactions could fit. The market recorded {p:,} vacant plots across all prices.</div></div></div>
    <details><summary>How the range works</summary>
    <div>NAPIC publishes separate counts by price and by type. The lowest possible count assumes as many plots as possible were inside the budget. The highest assumes as many as possible were above it. The range covers all other residential categories, regardless of condition. Figures for Q3 2026 are preliminary.</div></details>
    <script>
    (()=>{{
      const root=document.currentScript.parentElement, records={data}, pick=root.querySelector('[name=market]'), cap=root.querySelector('[name=ceiling]');
      const num=n=>n.toLocaleString('en-GB'), sum=a=>a.reduce((x,y)=>x+y,0);
      function update(){{
        const d=records[pick?Number(pick.value):0], threshold=Number(cap.value);
        const n=d.series.map(row=>sum(row.slice(0,threshold))), total=d.series.map(sum);
        root.querySelector('.location').textContent=d.name+' · Up to RM'+num(threshold*100000);
        root.querySelectorAll('.pricebars div').forEach((row,i)=>{{
          let pct=n[i]*100/total[i];
          row.querySelector('i').style.width=pct+'%';
          row.querySelector('strong').textContent=pct.toFixed(1)+'%';
        }});
        const p=d.plots[2],lo=Math.max(0,n[2]-p),hi=Math.min(total[2]-p,n[2]);
        root.querySelector('.result b').textContent=num(n[2])+' of '+num(total[2]);
        root.querySelector('.bounds div').textContent=(lo===hi?num(lo)+' transactions fit.':'Between '+num(lo)+' and '+num(hi)+' transactions could fit.')+' The market recorded '+num(p)+' vacant plots across all prices.';
      }}
      root.querySelectorAll('select').forEach(el=>el.addEventListener('change',update));
      update();root.querySelector('.adjust').hidden=false;
    }})();
    </script></section>'''
