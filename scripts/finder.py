"""The directory filter indexes actual story text in the static page. No third-party search."""
from html import escape as e
from regional_designs import path,PHOTOS
from market import MARKET
import json, re

def directory_body(regions,hosts):
    cards,credits,index=[],[],[]
    for r in regions:
        name=r['name']
        slug=r['slug']
        origin=hosts.get(slug,slug)
        photo=PHOTOS[slug][(r['articles']+r['archive'])[r['order'][0]]['slug']]
        x=PHOTOS[slug]['dispatch'] if slug in ('kuala-lumpur','negeri-sembilan-melaka','sabah-labuan') else photo
        title=x['caption']
        credits.append(f'<li>{e(title)} · <a href="{e(x["source"])}">{e(x["author"])}</a> · <a href="{e(x["link"])}">{e(x["license"])}</a> · WebP and display crops under the linked licence</li>')
        articles=r['articles']+r['archive']
        records=[]
        for item in r["reports"]+[articles[i] for i in r['order']]+[r['insight']]+MARKET[slug]:
            url=path(item) if 'sections' in item and 'sources' in item else 'market/'+item['slug']+'.html'
            text=' '.join(x for section in item['sections'] for x in section)+' '+item['deck']+' '+item['category']
            # Casefold and group the terms for compact, client-side keyword search.
            idx=' '.join(sorted(set(re.findall(r"[a-z0-9]+",text.replace(',','').lower()))))
            records.append([item['title'],item['category'],url,idx])
            if 'zh' in item:records.append([item['zh'][0],'中文专栏','zh/'+item['slug']+'.html',' '.join(item['zh'][1:])])
        index.append(dict(slug=slug,origin=origin,publication=r['publication'],name=name,records=records))
        cards.append(f'<a class="regioncard" data-region="{e(name+" "+r["areas"],quote=True)}" href="{e(origin)}/"><img src="{slug}/assets/{x["file"]}" alt="{e(title)}" fetchpriority="low"><div class="regioncontent"><span class="category">{e(r["publication"])}</span><h2>{e(name)}</h2><p>{e(r["headline"])}</p><span class="readmore">Explore this edition →</span></div></a>')
    data=json.dumps(index,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    return f'''<header class="topbar"><nav class="nav shell" aria-label="Main navigation"><a class="brand" href="./"><span class="brand-mark" aria-hidden="true">M</span><span><span class="brand-title">MALAYSIA PROPERTY PRESS</span><span class="brand-sub">10 regional publications</span></span></a><div class="nav-links"><a href="#regions">Find a story</a></div></nav></header>
    <main class="shell"><section class="directoryhero"><span class="label">Local property news</span><h1>What’s happening on your street?</h1>
    <p>Follow the stories behind Malaysia’s homes, from the last ferry to Butterworth to the wait for keys in Klebang.</p></section>
    <section id="regions" aria-label="Search publications and stories">
    <div class="finder" hidden>
    <div class="filter"><label for="region-search">Search 162 stories · 23 also in Chinese</label><input type="search" id="region-search" placeholder="Try Kulai, parking, flood or 民都鲁" autocomplete="off"></div>
    <div class="quick"><button type="button" id="insight-filter">Data stories</button><button type="button">Kulai</button><button type="button">Rent</button><button type="button">Flood</button><button type="button">Water</button><button type="button">RM300,000</button><button class="reset" type="button" hidden>Clear</button></div></div>
    <p id="result-count" class="meta" aria-live="polite">10 regional publications</p>
    <div id="matches" hidden></div><div class="regiongrid">{''.join(cards)}</div>
    <details class="photolist"><summary>Regional photo credits</summary><ul>{''.join(credits)}</ul></details></section>
    <script type="application/json" id="catalogue">{data}</script></main>'''+SEARCH

SEARCH='''<script>
(()=>{
 const books=JSON.parse(document.getElementById('catalogue').textContent), cards=[...document.querySelectorAll('.regioncard')], reset=document.querySelector('.reset');
 const input=document.getElementById('region-search'), results=document.getElementById('matches'), count=document.getElementById('result-count');
 const normal=s=>s.toLowerCase().normalize('NFKD').replace(/,/g,'').replace(/[^a-z0-9一-鿿]+/g,' ').trim();
 let limit=8;
 function show(){
    const q=normal(input.value),words=q.split(' ').filter(Boolean),hits=[],match=s=>words.every(w=>(" "+s).includes(" "+w));
    let visible=0;
    cards.forEach((c,i)=>{
      const region=normal(c.dataset.region+' '+books[i].publication);
      let regionMatch=match(region);
      if(q){
        books[i].records.forEach(([title,category,url,body])=>{
          const h=normal(title),text=h+' '+body;
          if(q==='data stories'?!url.startsWith('insights/'):!match(normal(books[i].name+" "+books[i].publication)+' '+text))return;
          const score=(h.includes(q)?12:0)+(match(h)?4:0)+(match(text)?2:0)+(url.startsWith('market/')?0:1);
          hits.push({score,title,category,href:books[i].origin+'/'+url,pub:books[i].publication});
          regionMatch=true;
        });
      }
      c.classList.toggle('hidden',!regionMatch);
      if(regionMatch)visible++;
    });
    reset.hidden=!q;results.hidden=!hits.length;results.replaceChildren();
    const found=visible+' regional publication'+(visible===1?'':'s');
    count.textContent=q?(!visible?'No stories found. Try another town or topic.':hits.length+' matching '+(hits.length===1?'story':'stories')+' · '+found):found;
    hits.sort((a,b)=>b.score-a.score).slice(0,limit).forEach(record=>{
      const link=document.createElement('a'),info=document.createElement('span'),line=document.createElement('strong');
      link.href=record.href;info.textContent=record.pub+' · '+record.category;line.textContent=record.title;
      link.append(info,line);results.append(link);
    });
    if(hits.length>limit){
      const more=document.createElement('button');
      more.textContent='Show more stories ('+(hits.length-limit)+' left)';
      more.onclick=()=>{const n=limit;limit+=12;show();results.children[n].focus()};results.append(more)
    }
 }
 document.querySelector('.finder').hidden=false;
 function change(){
   const selected=normal(input.value)==='data stories';
   limit=selected?10:8;
   document.querySelector('#insight-filter').setAttribute('aria-pressed',String(selected));
   if(selected || location.hash==='#insights'){
     try{history.replaceState(null,'',location.pathname+location.search+(selected?'#insights':''))}catch(e){}
   }
   show();
 }
 input.oninput=change;
 document.querySelectorAll('.quick button').forEach(btn=>btn.onclick=()=>{input.value=btn===reset?'':btn.textContent;input.focus();change()});
 function restore(){
   if(location.hash==='#insights'){
     input.value='Data stories';
     change();
     document.querySelector('#regions').scrollIntoView({block:'start',behavior:'instant'});
   }else if(normal(input.value)==='data stories'){
     input.value='';change();
   }else{show()}
 }
 window.addEventListener('hashchange',restore);
 restore();
})();
</script>'''
