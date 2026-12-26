"""Add a progressively enhanced local comparison using the cited NAPIC workbooks."""
from pathlib import Path
from html import escape as e
import json

DATA=json.loads((Path(__file__).resolve().parents[1]/'src/districts.json').read_text())
TYPES=['All residential incl. plots','Vacant plots','Single-storey terraces','2–3 storey terraces',
       'Single-storey semi-detached','2–3 storey semi-detached','Detached houses',
       'Condos and apartments','Cluster houses','Townhouses','Flats','Low-cost houses','Low-cost flats','Other residential']
PERIODS=['Q3 2025','Q2 2026','Q3 2026']
# Choose the featured category and place in each story. Area names follow the table boundaries.
FOCUS={
    'Kuala Lumpur':[(0,7),(6,0)], 'Selangor':[(6,2),(1,3)], 'Johor':[(0,7),(1,0)],
    'Penang':[(2,2),(0,0)],'Kedah':[(1,3),(8,1)],'Perak':[(0,2),(3,1)],
    'Melaka':[(2,3),None],'Negeri Sembilan':[None,(1,2)],'Kelantan':[(2,2),None],
    'Terengganu':[None,(5,2)],'Sabah':[(7,7),(5,0)],'Sarawak':[(3,3),(0,7)]
}

def options(names,i):
    return ''.join(f'<option value="{j}"{" selected" if j==i else ""}>{e(n)}</option>' for j,n in enumerate(names))

def movement(n):
    return f'{abs(n):,} '+('more' if n>0 else 'fewer') if n else 'No change'

def district_view(a):
    if a['slug'] not in ('housing-types','local-markets'):return ''
    d=DATA[a['links'][0]]
    place,areas,values=d['place'],d['areas'],d['values']
    area,kind=FOCUS[place][a['slug']=='local-markets']
    row=values[kind][area]
    baseline=[sum(c[i] for c in values[kind]) for i in range(3)]
    table=''.join(f'<tr><th scope="row">{q}</th><td>{x:,}</td><td>{y:,}</td></tr>' for q,x,y in zip(PERIODS,row,baseline))
    label='Division' if place=='Sarawak' else 'Reporting area' if place in ('Kuala Lumpur','Sabah') else 'District'
    note=' Sabah figures cover each listed group as a whole.' if place=='Sabah' else ''
    if place=='Johor':note+=' Serviced apartments are classified as commercial.'
    title=f'{areas[area]} · {TYPES[kind]}'
    encoded=json.dumps(values,separators=(',',':'))
    return f'''<section class="lookup" aria-label="Compare residential transfers">
    <span class="rubric">{e(place)} · Transactions</span>
    <h2>What changed in your area?</h2>
    <div class="choosers" hidden>
    <label>{label}<select id="area">{options(areas,area)}</select></label>
    <label>Property type<select id="kind">{options(TYPES,kind)}</select></label></div>
    <div class="results" aria-live="polite" aria-atomic="true">
    <table><caption>{e(title)}</caption><thead><tr><th scope="col">Quarter</th><th scope="col">Local</th><th scope="col">{e(place)}</th></tr></thead><tbody>{table}</tbody></table>
    <div class="differences"><span><strong>{movement(row[2]-row[0])}</strong>vs Q3 2025</span><span><strong>{movement(row[2]-row[1])}</strong>vs Q2 2026</span></div>
    </div><small>Changes refer to the selected area. Q3 2026 figures are preliminary. NAPIC, {e(d['table'])}.{note}</small>
    <script>
    (()=>{{
      const root=document.currentScript.parentElement, data={encoded};
      const [area,kind]=root.querySelectorAll("select"), rows=root.querySelectorAll("tbody tr");
      const num=new Intl.NumberFormat("en-GB"), delta=n=>n===0?"No change":num.format(Math.abs(n))+(n>0?" more":" fewer");
      function update(){{
        const group=data[kind.value], selected=group[area.value];
        root.querySelector('caption').textContent=area.selectedOptions[0].text+" · "+kind.selectedOptions[0].text;
        rows.forEach((r,i)=>{{
          r.cells[1].textContent=num.format(selected[i]);
          r.cells[2].textContent=num.format(group.reduce((sum,X)=>sum+X[i],0));
        }});
        root.querySelectorAll("strong").forEach((n,i)=>n.textContent=delta(selected[2]-selected[i]));
      }}
      for (let field of [area,kind]) field.addEventListener("change",update);
      update();
      root.querySelector(".choosers").hidden=false;
    }})();
    </script></section>'''
