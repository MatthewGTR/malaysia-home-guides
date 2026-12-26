import desks,policies
from reader import social, SHARE, example
from budgets import explorer,BUDGETS
from districts import district_view
from html import escape as e
from regional_designs import NEWS,PHOTOS,head,SPONSOR,sources,path
from urllib.parse import unquote
import re
from market import MARKET,bars
from art import picture,thumbnail,credits,spotlight,graphic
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
    return f'<header class="mast"><nav class="frame"><a class="wordmark" href="{pre}"><b>{e(x)}</b> <span>{e(y)}</span></a><div class="jump"><a href="{pre}#guides">{e(news)}</a><a href="{pre}#market">Market data</a><a href="{pre}#about">About</a><button type="button" class="openlist" hidden>Saved &amp; follow</button></div></nav></header>'
def shell(r,pre,title,desc,main,sub,relative="",photo=0):
    return head(title,desc,('' if pre=='./' else pre)+'assets/site.css').replace('</head>',social(r,relative,photo,sub=='inside')+f'<link rel="alternate" type="application/rss+xml" title="Local stories" href="{pre}feed.xml"><script defer src="{pre}assets/privacy.js"></script><script defer src="{pre}assets/desks.js"></script></head>')+f'<body class="issue {config(r)[5]} {sub}">'+nav(r,pre)+main+desks.follow(r,pre)+policies.footer(r,pre,relative.startswith('zh/'))+'</body></html>'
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
    mainreport=r['reports'][0]
    extra=r['reports'][1] if len(r['reports'])>1 else None
    featured=mainreport
    if code in (0,6,8):
        featured,a=a,mainreport
        if code==8: featured,extra=extra,featured
        if code==6: featured,b,c=b,c,featured
    photo=a['slug']
    url=path(a)
    names=['Street test','Rent by the foot','The last mile','Across the strait','Factory towns','The title desk','The school run','Read the river','Compare the suburbs','The price of a terrace']
    extrahtml=f'<div class="secondRead">{line(extra,path(extra).split("/")[0]+"/",True)}{desks.translinks(extra)}</div>' if extra else ''
    feature=f'''<section class="dispatch" id="dispatch">{picture(r,featured['slug'])}<div class="reporttext"><span class="rubric">{names[code]}</span><h2><a href="{path(featured)}">{e(featured['title'])}</a></h2><p>{e(featured['deck'])}</p><a class="readreport" href="{path(featured)}">Read the story →</a>{desks.translinks(featured)}</div>{extrahtml}</section>'''
    featuredlang=desks.translinks(a) if a.get('zh') else ''
    opening=f'''<section class="opening" id="guides"><div class="splash"><span class="rubric">{e(a['category'])}</span><h1><a href="{url}">{e(r['headline'])}</a></h1><p>{e(r['description'])}</p><a class="go" href="{url}">Read story <span>↗</span></a>{featuredlang}</div>{picture(r,photo)}</section>'''
    duo=f'''<section class="duo"><div class="other">{picture(r,b['slug'])}{line(b,path(b).split('/')[0]+'/',False)}</div><div class="pick">{line(lead)}{bars(lead,style in ('port','record'))}<a class="more" href="market/{lead['slug']}.html">Explore the figures →</a></div></section>'''
    blocks={'D':duo,'R':feature,'N':followups(r,code,c,d),'I':spotlight(r,code),'T':desks.calculator(code,r)}
    orderings=['TIRDN','RTDIN','RIDTN','RTIND','RTNID','RDTIN','TRDNI','RNITD','RTIDN','RITND']
    langstrip='' if a.get('zh') else f'<div class="langstrip"><span>中文专栏</span><a lang="zh-Hans" href="{desks.chinese(mainreport)}">{e(mainreport["zh"][0])} →</a><a lang="ms" href="{path(mainreport)}?lang=ms">Ringkasan BM</a></div>'
    main='<main class="frame">'+desks.neighbourhood(code,r)+langstrip+opening+''.join(blocks[key] for key in orderings[code])
    main+=f'<section id="market" class="index"><h2>{e(market)}</h2><div class="stream">'
    for j,v in enumerate(l[1:]):
        main+=line(v,'market/',True).replace('<span class="rubric">',thumbnail(r,v)+'<div><span class="rubric">').replace('</a>','</div></a>')
    main+=f'''</div></section><section id="about" class="notes"><div><h2>About {e(r['publication'])}</h2><p>{e(r['label'])} across {e(r['name'])}. Source links accompany every article. Local photographs illustrate places and may predate the events described.</p>{desks.notes(r,code)}{credits(r,l[1:])}</div><div><h2>Explore {e(r['name'])}</h2><a href="contact.html">Contact and corrections →</a><a href="#insights">In the data →</a><a href="#local">{e(LOCAL[code])} →</a><a href="market/local-markets.html">Compare local transactions →</a><a href="market/below-300k.html#price-check">Check sales by price →</a><a href="feed.xml">Follow by RSS →</a></div></section></main>'''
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
        if i in (0,9):right=14
    elif i>=15:
        left,right=[(12,7),(10,14),(12,10),(12,11),(14,16),(10,11),(12,13),(12,13),(16,11),(12,14)][region]
        if i==16:left,right=15,1
    elif i==14:
        left,right=[(9,13),(1,12),(3,4),(9,12),(1,4),(4,9),(1,13),(9,4),(1,4),(3,4)][region]
    else:
        left=i^1
        right=locality[i-10]
        if left==right:right=[13,3,1,4,12,8,9,8,12,8][region]
    if i in (1,4,10,12):right=15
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
    return ''
def inside(r,a,chinese=False):
    data=MARKET[r['slug']];allitems=desks.stories(r);i=allitems.index(a)
    code=list(NEWS).index(r['slug']);slot=i if i>=14 else (i+code*3)%14
    if i<10:
        visual=bars(a)+(bars(a,True) if a['second'] else '')
        links=''.join(f'<a href="{e(url)}">{e(workbook(url))} ↗</a>' for url in a['links'])
        source=f'<div class="evidence"><small>{e(a["source"])}</small>{links}</div>'
        if a.get('markets'):
            meta=''.join(f'<a href="{e(BUDGETS[m]["source"])}">{e(m)} · {e(" & ".join(BUDGETS[m]["tables"]))} (XLSX) ↗</a>' for m in a['markets'])
            source=f'<div class="evidence"><small>NAPIC · Residential transfers by price and property type. Price ranges and property types are published separately. The limits shown are our calculations.</small>{meta}</div>'
        period=a['period']

    else:
        visual=picture(r,a['slug'],'../')+desks.figure(a,i,code,chinese)+(graphic(r) if i==14 else local_context(r,a,i,code))
        source=sources(a)
        period='Official data analysis' if i==14 else 'Local analysis' if i<12 else 'Local feature'

    if source:
        source='<details><summary>Sources and reporting notes</summary>'+source+'</details>'
    more=nextreads(allitems,i,code)
    anchor='market' if i<10 else ('guides' if i-10 in r['order'][:2] else 'local')
    if i==14:anchor='insights'
    if i>=15:anchor='dispatch'
    sharephoto=a['slug']
    rel=path(a) if i>=10 else "market/"+a["slug"]+".html"
    body=[('<h2>'+e(h)+'</h2>' if h else '')+'<p>'+e(p)+'</p>' for h,p in a['sections']]
    if i<10:body.insert(1,picture(r,a['slug'],'../'))
    by='Data analysis' if i<10 or i==14 else 'Public records' if i>=15 else 'Local affairs'
    title,abstract=a['title'],a['deck']
    language=translation=''
    if 'zh' in a:
        ms=f'<a href="../{rel}?lang=ms" data-lang="ms">Ringkasan BM</a>' if a.get('bm') else ''
        language=f'<div class="langbar"><a href="../{desks.chinese(a)}" lang="zh-Hans" aria-current="{str(chinese).lower()}">中文全文</a>{ms}<a href="../{rel}" data-lang="en">English</a></div>'
        if chinese:
            rel=desks.chinese(a)
            title,abstract,*paras=a['zh']
            by='数据分析' if i==14 else '本地观察'
            body=['<p>'+e(p)+'</p>' for p in paras]
            source=source.replace('Sources and reporting notes','资料来源与说明')
            others=[x for x in allitems if 'zh' in x and x!=a]
            more=''.join(f'<a class="entry" href="../{desks.chinese(q)}"><span class="rubric">{e(q["category"])}</span><h3>{e(q["zh"][0])}</h3></a>' for q in others[:2])
            if len(others)==1:more+=line(allitems[4],'../market/')
        else:translation=desks.translated(a)

    main=f'''<main class="frame sheet"><article class="spread s{slot} {"feature" if i>=10 else "analysis"}"><div class="headline"><a class="back" href="../">{e(r["publication"])}  /</a> <span class="rubric">{e(a['category'])} · {e(period)}</span><h1>{e(title)}</h1></div><div class="stand"><p>{e(abstract)}</p><div class="by"><a href="../#standards">{e(r["publication"])} · {by}</a></div><time datetime="2026-12-26">26 December 2026</time>{language}{SHARE}<button class="bookmark" data-version="{desks.revision(r,a)}" hidden>Save story</button><div class="storage-line"><small data-storage-hint></small> <button data-storage-open hidden data-i18="22">Change settings</button></div></div><div class="visual"><div class="charts">{visual}</div></div><div class="reading">{translation}<div id="english" class="copy first">{body[0]}</div><div class="copy rest">{compare(a)}{''.join(body[1:])}{district_view(a)}{explorer(a)}{example(a)}</div>{desks.takeaway(r,a,i,code)}{source}</div><aside class="continue"><h2>Read next</h2>{more}<a class="return" href="../#{anchor}">← {e(r['publication'])}</a></aside></article></main>'''
    page=shell(r,'../',title+' | '+r['publication'],abstract,main,'inside',rel,sharephoto)
    if chinese:
        page=page.replace('<html lang="en">','<html lang="zh-Hans">').replace('content="en_MY"','content="zh_MY"').replace('Read next</h2>','继续阅读</h2>').replace('Copy link</button>','复制链接</button>').replace('Share story</button>','分享文章</button>').replace('26 December 2026</time>','2026年12月26日</time>')
    return page
