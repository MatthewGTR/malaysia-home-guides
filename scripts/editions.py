from reader import social, SHARE, example
from budgets import explorer,BUDGETS
from districts import district_view
from html import escape as e
from regional_designs import NEWS,PHOTOS,head,SPONSOR,sources,path
from urllib.parse import unquote
import re
from market import MARKET,bars
from art import printart
CONFIG=[
('KL','Street Report','City desk','KL in numbers','Capital markets','copper',[2,4,0,3,6,5,1,8,7,9]),
('Selangor','Neighbourhood Post','In the neighbourhood','Across Selangor','Household finances','garden',[9,1,3,4,0,2,7,5,8,6]),
('Johor','Property Dispatch','The dispatch','Quarterly briefing','The Johor ledger','port',[7,6,8,5,0,3,4,1,2,9]),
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
def shell(r,pre,title,desc,main,sub,relative="",photo=0):
    return head(title,desc,('' if pre=='./' else pre)+'assets/site.css').replace('</head>',social(r,relative,photo,sub=='inside')+'</head>')+f'<body class="issue {config(r)[5]} {sub}">'+nav(r,pre)+main+end(r,pre)+'</body></html>'
def picture(r,index,pre=''):
    x=PHOTOS[r['slug']][index]
    return f'''<figure class="place"><img src="{pre}assets/{x['file']}" alt="{e(x['caption'])}"><figcaption>{e(x['caption'])} <details><summary>Photo credit</summary><a href="{x['source']}">{e(x['author'])}</a> · <a href="{x['link']}">{x['license']}</a> · Resized</details></figcaption></figure>'''
def line(a,pre='market/',summary=False):
    return f'''<a class="entry" href="{pre}{a['slug']}.html"><span class="rubric">{e(a['category'])}</span><h3>{e(a['title'])}</h3>{'<p>'+e(a['deck'])+'</p>' if summary else ''}</a>'''
LOCAL=[
    'Getting around KL','On the streets of PJ','The journey home','Homes and heritage',
    'At the market and at home','Leases and drains','Housing decisions',
    'When the water rises','The cost of water','Land and water'
]
def followups(r,code,left,right):
    teaser=['What RM300,000 covered in KL and Putrajaya','Where the middle deal landed in Selangor',
            'How much of the cheapest band could be land?','Could vacant land explain Penang’s rebound?',
            'Kedah or Perlis at the same price?','The nine sales that put Perak over halfway',
            'One price limit on both sides of the state line','Three east coast states, three very different results',
            'How a single sale changes Labuan’s ranking','What an extra RM100,000 meant in Sarawak'][code]
    return f'''<section class="localreads" id="local"><div class="localhead"><span class="rubric">More local stories</span><h2>{e(LOCAL[code])}</h2></div>
    {line(left,path(left).split('/')[0]+'/',True)}{line(right,path(right).split('/')[0]+'/',True)}
    <a href="market/below-300k.html#price-check" class="check"><span>Try a price ceiling ↗</span><strong>{e(teaser)}</strong></a></section>'''
def front(r):
    x,y,news,local,market,style,order=config(r)
    code=list(NEWS).index(r['slug'])
    stories=r['articles']+r['archive']
    a,b,c,d=(stories[i] for i in r['order'])
    l=[MARKET[r['slug']][j] for j in order];lead=l[0]
    photo=r.get('cover',0)
    url=path(a)
    main=f'''<main class="frame"><section class="opening" id="guides"><div class="splash"><span class="rubric">{e(a['category'])}</span><h1><a href="{url}">{e(r['headline'])}</a></h1><p>{e(r['description'])}</p><a class="go" href="{url}">Read story <span>↗</span></a></div>{picture(r,photo)}</section>
    <section class="duo"><div class="other">{picture(r,1-photo)}{line(b,path(b).split('/')[0]+'/',False)}</div><div class="pick">{line(lead)}{bars(lead,style in ('port','record'))}<a class="more" href="market/{lead['slug']}.html">Explore the figures →</a></div></section>
    {followups(r,code,c,d)}<section id="market" class="index"><h2>{e(market)}</h2><div class="stream">'''
    for j,v in enumerate(l[1:]):
        main+=line(v,'market/',True).replace('<span class="rubric">',printart(v,code)+'<div><span class="rubric">').replace('</a>','</div></a>')

    main+=f'''</div></section><section id="about" class="notes"><div><h2>About {e(r['publication'])}</h2><p>{e(r['label'])} across {e(r['name'])}. Our analysis draws on public data and local reporting. Sources are listed at the end of each reported story. Photographs show the region and are independent of the events described.</p><a href="mailto:hi@ursawarriortechnology.com">Send a correction</a></div><div><h2>Explore {e(r['name'])}</h2><a href="#local">{e(LOCAL[code])} →</a><a href="market/local-markets.html">Compare local transactions →</a><a href="market/below-300k.html#price-check">Check sales by price →</a></div></section></main>'''
    return shell(r,'./',r['publication']+' | '+r['name'],r['description'],main,'front',photo=photo)
def compare(a):
    if not a.get('comparison'):return ''
    entry=a['comparison']
    header,*rows=entry['rows']
    labels=''.join(f'<th scope="col">{e(l)}</th>' for l in header)
    body=''
    for label,*values in rows:
        assert len(values)==len(header)-1
        cells=''.join(f'<td>{e(v)}</td>' for v in values)
        body+=f'<tr><th scope="row">{e(label)}</th>{cells}</tr>'
    return f'<table class="breakdown"><caption>{e(entry["caption"])}</caption><thead><tr>{labels}</tr></thead><tbody>{body}</tbody></table>'

def workbook(url):
    if 'dosm.gov.my' in url: return 'OpenDOSM · Households and living quarters'
    region=re.search(r'Tanah (.+?) Q3 2026',unquote(url.split('/')[-1]))
    label='Transactions in '+region[1] if region else 'House price index'
    return 'NAPIC · '+label+' (XLSX)'

def nextreads(items,i,region):
    # Pair the analysis with another question readers may ask in this region.
    locality=[
        (11,3,3,10), (11,13,4,11), (11,10,4,3), (3,1,4,10), (0,12,11,4),
        (11,10,3,0), (13,4,4,10), (12,8,10,11), (11,13,9,10), (11,10,3,4)
    ][region]
    if i<10:
        left=[1,3,0,4,3,6,8,8,7,0][i]
        right=[12,2,1,13,12,4,5,4,5,3][i]
        if i==1 and region==3:right=11
        if i==7 and region==0:left,right=9,2
        if i==9 and region==0:left,right=7,12
        if i==9 and region==8:left,right=1,12
    else:
        left=i^1
        right=locality[i-10]
        if left==right:right=[13,3,1,4,12,8,9,8,12,8][region]
    assert i!=left and i!=right and left!=right,(region,i)
    def ref(j):
        a=items[j]
        return line(a,'../market/' if j<10 else '../'+path(a).split('/')[0]+'/')
    return ref(left)+ref(right)

def local_context(r,a,i,code):
    if a.get('context'):
        label,*events=a['context']
        items=''.join(f'<div><dt>{e(key)}</dt><dd>{e(value)}</dd></div>' for key,value in events)
        return f'<section class="context"><h2>{e(label)}</h2><dl>{items}</dl></section>'
    return picture(r,a.get('photo',(i+code)%2),'../').replace('<figcaption>','<figcaption>Regional scene · ')

def inside(r,a):
    data=MARKET[r['slug']];allitems=data+r['articles']+r['archive'];i=allitems.index(a)
    code=list(NEWS).index(r['slug']);slot=(i+code*3)%14
    if i<10:
        visual=bars(a)+(bars(a,True) if a['second'] else '')
        links=''.join(f'<a href="{e(url)}">{e(workbook(url))} ↗</a>' for url in a['links'])
        source=f'<div class="evidence"><small>{e(a["source"])}</small>{links}</div>'
        if a.get('markets'):
            meta=''.join(f'<a href="{e(BUDGETS[m]["source"])}">{e(m)} · {e(" & ".join(BUDGETS[m]["tables"]))} (XLSX) ↗</a>' for m in a['markets'])
            source=f'<div class="evidence"><small>NAPIC · Residential transfers by price and property type. Price ranges and property types are published separately. The limits shown are our calculations.</small>{meta}</div>'
        period=a['period']

    else:
        visual=local_context(r,a,i,code)
        source=sources(a)
        period='Local analysis' if i<12 else 'Local feature'

    if source:
        source='<details><summary>Sources and reporting notes</summary>'+source+'</details>'
    more=nextreads(allitems,i,code)
    anchor='market' if i<10 else ('guides' if i-10 in r['order'][:2] else 'local')
    sharephoto=a.get('photo',1 if r['slug']=='sabah-labuan' and i in (1,9,10,12) else 0)
    if code==0 and i in (7,9):sharephoto=1
    if code==1 and i==11:sharephoto=1
    if code==2 and i==12:sharephoto=1
    if code==3 and i in (11,12):sharephoto=1
    if code==4 and i in (7,9,12):sharephoto=1
    if code==5 and i in (11,12):sharephoto=1
    if code==6 and i in (0,2,4,6,7,9,11,12):sharephoto=1
    if code==7 and i in (1,4,9):sharephoto=1
    if code==9 and i==11:sharephoto=1
    rel=path(a) if i>=10 else "market/"+a["slug"]+".html"
    body=[('<h2>'+e(h)+'</h2>' if h else '')+'<p>'+e(p)+'</p>' for h,p in a['sections']]
    main=f'''<main class="frame sheet"><article class="spread s{slot} {"feature" if i>=10 else "analysis"}"><div class="headline"><a class="back" href="../">{e(r["publication"])}  /</a> <span class="rubric">{e(a['category'])} · {e(period)}</span><h1>{e(a['title'])}</h1></div><div class="stand"><p>{e(a['deck'])}</p><time datetime="2026-12-26">26 December 2026</time>{SHARE}</div><div class="visual"><div class="charts">{visual}</div></div><div class="reading"><div class="copy first">{body[0]}</div><div class="copy rest">{compare(a)}{''.join(body[1:])}{district_view(a)}{explorer(a)}{example(a)}</div>{source}</div><aside class="continue"><h2>Read next</h2>{more}<a class="return" href="../#{anchor}">← {e(r['publication'])}</a></aside></article></main>'''
    return shell(r,'../',a['title']+' | '+r['publication'],a['deck'],main,'inside',rel,sharephoto)
