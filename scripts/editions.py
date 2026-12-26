from html import escape as e
from regional_designs import NEWS,PHOTOS,head,SPONSOR,sources
from market import MARKET,bars
from art import printart
CONFIG=[
('KL','Street Report','City desk','KL in numbers','Capital markets','copper',[2,4,0,3,6,5,1,8,7,9]),
('Selangor','Neighbourhood Post','In the neighbourhood','Across Selangor','Household finances','garden',[9,1,3,4,0,2,7,5,8,6]),
('Johor','Property Dispatch','The dispatch','Quarterly briefing','The Johor ledger','port',[5,6,8,7,0,3,4,1,2,9]),
('The Penang','Ledger','Local affairs','Island & mainland','Transactions desk','press',[4,3,1,2,0,8,6,7,5,9]),
('Northern','Ground','Field notes','Northern Malaysia','From town to farmland','fields',[7,4,1,3,0,9,8,6,5,2]),
('Perak','Land Journal','Land files','Perak by district','Property records','folio',[3,7,8,4,1,5,2,0,6,9]),
('Southern','Town Record','Public record','Two states','Across the state line','record',[6,0,4,1,8,3,5,7,2,9]),
('East Coast','Current','Coastline','Along the coast','The east in figures','tide',[1,3,4,7,0,9,8,2,5,6]),
('Sabah & Labuan','Signal','Community desk','Around Sabah & Labuan','Local indicators','signal',[8,7,1,9,6,5,4,3,2,0]),
('Sarawak','River Post','Land & community','Sarawak divisions','The river towns','riverbank',[4,0,9,8,1,2,5,3,6,7])]
def config(r):return CONFIG[list(NEWS).index(r['slug'])]
def nav(r,pre):
    x,y,news,_,_,style,_order=config(r)
    return f'<header class="mast"><nav class="frame"><a class="wordmark" href="{pre}"><b>{e(x)}</b> <span>{e(y)}</span></a><div class="jump"><a href="{pre}#guides">{e(news)}</a><a href="{pre}#market">Market data</a><a href="{pre}#about">About</a></div></nav></header>'
def end(r,pre):
    return f'<footer class="imprint"><div class="frame"><a href="{pre}">{e(r["publication"])}</a><span>{SPONSOR}</span></div></footer>'
def shell(r,pre,title,desc,main,sub):
    return head(title,desc,('' if pre=='./' else pre)+'assets/site.css')+f'<body class="issue {config(r)[5]} {sub}">'+nav(r,pre)+main+end(r,pre)+'</body></html>'
def picture(r,index,pre=''):
    x=PHOTOS[r['slug']][index]
    return f'''<figure class="place"><img src="{pre}assets/{x['file']}" alt="{e(x['caption'])}"><figcaption>{e(x['caption'])} <details><summary>Photo credit</summary><a href="{x['source']}">{e(x['author'])}</a> · <a href="{x['link']}">{x['license']}</a> · Resized</details></figcaption></figure>'''
def line(a,pre='market/',summary=False):
    return f'''<a class="entry" href="{pre}{a['slug']}.html"><span class="rubric">{e(a['category'])}</span><h3>{e(a['title'])}</h3>{'<p>'+e(a['deck'])+'</p>' if summary else ''}</a>'''
def front(r):
    x,y,news,local,market,style,order=config(r)
    code=list(NEWS).index(r['slug'])
    a,b=r['articles'];l=[MARKET[r['slug']][j] for j in order];lead=l[0]
    photo=1 if style in ('port','folio','tide') else 0
    url='news/'+a['slug']+'.html'
    main=f'''<main class="frame"><section class="opening" id="guides"><div class="splash"><span class="rubric">{e(a['category'])}</span><h1><a href="{url}">{e(r['headline'])}</a></h1><p>{e(r['description'])}</p><a class="go" href="{url}">Read story <span>↗</span></a></div>{picture(r,photo)}</section>
    <section class="duo"><div class="other">{picture(r,1-photo)}{line(b,'news/',False)}</div><div class="pick">{line(lead)}{bars(lead,style=='record')}<a class="more" href="market/{lead['slug']}.html">Explore the figures →</a></div></section>
    <section id="market" class="index"><h2>{e(market)}</h2><div class="stream">'''
    for j,v in enumerate(l[1:]):
        main+=line(v,'market/',True).replace('<span class="rubric">',printart(v,code)+'<div><span class="rubric">').replace('</a>','</div></a>')
    archive=''.join(line(v,'guides/') for v in r['archive'])
    main+=f'''</div></section><section id="about" class="notes"><div><h2>About {e(r['publication'])}</h2><p>{e(r['label'])} across {e(r['name'])}. Our reporting draws on public records and linked local coverage. Photographs show the region and are independent of the events described.</p><a href="mailto:hi@ursawarriortechnology.com">Send a correction</a></div><div><h2>From the archive</h2>{archive}</div></section></main>'''
    return shell(r,'./',r['publication']+' | '+r['name'],r['description'],main,'front')
def inside(r,a):
    data=MARKET[r['slug']];allitems=data+r['articles']+r['archive'];i=allitems.index(a)
    code=list(NEWS).index(r['slug']);slot=(i+code*3)%14
    if i<10:
        visual=bars(a)+(bars(a,True) if a['second'] else '')
        links=''.join(f'<a href="{e(url)}">{("OpenDOSM" if i==9 else "NAPIC · "+("Transactions" if "Transaksi" in url else "House prices")+" (XLSX)") } ↗</a>' for url in a['links'])
        source=f'<div class="evidence"><small>{e(a["source"])}</small>{links}</div>'
        period=a['period']
        nxt=data[(i+1)%10];pre='../market/'
    else:
        visual=picture(r,((1 if config(r)[5] in ('port','folio','tide') else 0) if i==10 else (i+code)%2),'../').replace("<figcaption>","<figcaption>Regional scene · ")
        source=sources(a) if i<12 else ''
        period='Local reporting' if i<12 else 'Archive'
        nxt=allitems[i^1];pre='../news/' if i<12 else '../guides/'
    if source:
        source='<details><summary>Sources and reporting notes</summary>'+source+'</details>'
    related=data[[2,1,1,4,0,7,9,8,9,4][code]] if i>=10 else r['articles'][i%2]
    more=line(related,'../market/' if i>=10 else '../news/')
    body=[('<h2>'+e(h)+'</h2>' if h else '')+'<p>'+e(p)+'</p>' for h,p in a['sections']]
    main=f'''<main class="frame sheet"><article class="spread s{slot} {"feature" if i>=10 else "analysis"}"><div class="headline"><a class="back" href="../">{e(r["publication"])}  /</a> <span class="rubric">{e(a['category'])} · {e(period)}</span><h1>{e(a['title'])}</h1></div><div class="stand"><p>{e(a['deck'])}</p><time datetime="2026-12-26">26 December 2026</time></div><div class="visual"><div class="charts">{visual}</div></div><div class="reading"><div class="copy first">{body[0]}</div><div class="copy rest">{''.join(body[1:])}</div>{source}</div><aside class="continue"><h2>Read next</h2>{line(nxt,pre)}{more}<a class="return" href="../#{'market' if i<10 else 'guides'}">← {e(r['publication'])}</a></aside></article></main>'''
    return shell(r,'../',a['title']+' | '+r['publication'],a['deck'],main,'inside')
