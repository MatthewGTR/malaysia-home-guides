"""Regional navigation, tools, revision stamps and syndication. No hosted accounts."""
from pathlib import Path
from html import escape as e
import json,shutil,hashlib
from regional_designs import path
from market import MARKET
from xml.etree import ElementTree as ET
from urllib.parse import quote
SRC=Path(__file__).resolve().parents[1]/'src'
def raw(key):return json.loads((SRC/(key+'.json')).read_text())
RENTS=raw('rents')
THINGS=raw('actions')
HELP=raw('services')
REG=list(raw('origins'))
def stories(r):
    return MARKET[r['slug']]+r['articles']+r['archive']+[r['insight']]+r['reports']
def url(a):
    return path(a) if 'sources' in a else 'market/'+a['slug']+'.html'
def places(r):
    return [
    {'Putrajaya':[15,7,9],'Kuala Lumpur':[10,11,14,12],'Cyberjaya':[15,1]},
    {name:[15]+more for name,more in zip(RENTS,[[12,13],[10,4],[11,9],[1,4],[3,4],[1,4],[14,4],[4,9]])},
    {'Kulai':[12,10,15],'Skudai':[15,12],'Bukit Chagar':[15,12,4],'Layang-Layang':[11,10],'Johor Bahru':[15,4,1]},
    {'Island':[15,10,13,12],'Mainland':[15,11,14,12]},
    {'Kulim':[15,14,4],'Langkawi':[10,14,1],'Perlis':[16,11,12],'Kuala Muda':[15,13,4]},
    {'Ipoh':[15,12,14],'Sungai Siput':[10,15],'Manjoi':[11,15],'Kinta':[14,4,3]},
    {'Negeri Sembilan':[15,11,12,14],'Melaka':[15,13,10,14]},
    {'Kelantan':[15,10,11,12],'Terengganu':[15,4,1],'Pahang':[13,15,14]},
    {'Tawau':[15,1,9],'Kota Kinabalu':[16,14,4],'Penampang':[16,10,14],'Labuan':[12,1,9],'Sandakan':[11,15],'Papar':[13,10]},
    {'Kuching':[12,15,14],'Miri':[15,13,4],'Bintulu':[15,14,3],'Serian':[11,4],'Saratok':[10,4]}
    ][REG.index(r['slug'])]
def revision(r,a):
    body=[a,THINGS[r['slug']].get(a['slug'])]
    return hashlib.sha256(json.dumps(body,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:12]
def extras(r,d,origin):
    shutil.copyfile(SRC/'privacy.js',d/'assets/privacy.js')
    shutil.copyfile(SRC/'desks.js',d/'assets/desks.js')
    allitems=stories(r)
    groups=[(r['publication'],list(range(15,len(allitems)))+list(range(14,-1,-1)))]+list(places(r).items())
    for ix,(place,tags) in enumerate(groups):
        root=ET.Element('rss',version='2.0')
        c=ET.SubElement(root,'channel')
        ET.SubElement(c,'title').text=place if not ix else r['publication']+' · '+place
        ET.SubElement(c,'link').text=origin+'/'
        ET.SubElement(c,'description').text=r['label']+' · '+place+' and wider market context'
        ET.SubElement(c,'language').text='en-MY'
        for j in tags:
            a=allitems[j]
            entry=ET.SubElement(c,'item')
            address=origin+'/'+url(a)
            ET.SubElement(entry,'title').text=a['title']
            ET.SubElement(entry,'link').text=address
            ET.SubElement(entry,'guid',isPermaLink='false').text=address+'#'+revision(r,a)
            ET.SubElement(entry,'description').text=a['deck']+(' '+a['zh'][0] if a.get('zh') else '')
            ET.SubElement(entry,'pubDate').text='Sat, 26 Dec 2026 00:00:00 +0800'
        ET.ElementTree(root).write(d/('feed.xml' if not ix else f'feed-{ix}.xml'),encoding='utf-8',xml_declaration=True)
def chinese(a):return 'zh/'+a['slug']+'.html'
def follow(r,pre):
    allitems=stories(r)
    links=''.join(f'<a href="{pre}feed-{j}.xml">{e(name)}</a>' for j,name in enumerate(places(r),1))
    revisions=''.join(f'<a hidden data-rev="{revision(r,a)}" href="{pre}{url(a)}">{e(a["title"])}</a>' for a in allitems)
    revisions+=''.join(f'<a hidden data-rev="{revision(r,a)}" href="{pre}{chinese(a)}">{e(a["zh"][0])}</a>' for a in allitems if 'zh' in a)
    return f'''<dialog id="library" aria-labelledby="savedTitle"><form method="dialog"><button aria-label="Close" autofocus>Close ×</button></form><h2 id="savedTitle">Your reading list</h2><div id="savedList"></div>
    <p><span data-storage-hint></span> A badge appears here when a saved article changes. Open the story to read the latest version.</p>
    <h3>Follow {e(r['publication'])}</h3><p>Choose the whole edition or a local feed with regional context. Copy its address into an RSS reader for new stories and revisions. No sign-up required.</p><div class="feedLinks"><a href="{pre}feed.xml">All stories</a>{links}</div>
    <input type="text" aria-label="RSS feed link" readonly><button class="copyFeed">Copy feed link</button> <a class="feedOpen" href="{pre}feed.xml">Open RSS</a><p role="status"></p><div hidden id="versions">{revisions}</div></dialog>'''
TOOL=[
('Condo costs','What does the bank instalment leave out?','Add the monthly management bill, sinking fund and the journey from your building. Enter daily travel for a round trip.', [('Loan payment (RM)',2100),('Fees + sinking fund (RM)',320),('Extra parking (RM)',120),('Daily travel (RM)',8),('Travel days',20)]),
('Rent check','How much of RM6,000 reaches the end of the month?','Compare two commutes at the same take-home pay. Include fuel, parking and tolls. The balance still has to cover food, debts and savings.', [('Take-home pay (RM)',6000),('Monthly rent (RM)',1300),('Daily travel (RM)',15),('Travel days',20),('Childcare (RM)',800)]),
('Border budget','What comes home from a Singapore pay cheque?','Use your actual exchange rate after fees. Enter Singapore costs in SGD and all costs on this side in ringgit. Exclude the commute from other spending.', [('Monthly net pay (SGD)',3000),('Other spending (SGD)',650),('RM per SGD',3.2),('JB rent (RM)',1450),('Daily return trip (RM)',24),('Crossing days',22)]),
('Two shores','Is crossing the bridge worth the lower rent?','Count the extra round-trip cost and time from the mainland. Work from home? Enter zero crossing days.', [('Island rent (RM)',1900),('Mainland rent (RM)',1400),('Extra per day (RM)',17),('Extra minutes per day',55),('Crossing days',20)]),
('Deposit gap','How many more paydays for a terrace in Kulim?','Start with Q3 2026 NAPIC terrace medians in Kulim and Kuala Muda. Adjust both prices and the deposit. Excludes fees and loan costs.', [('Kulim price (RM)',360000),('Kuala Muda price (RM)',270000),('Deposit (%)',10),('Monthly saving (RM)',500)]),
('Retirement budget','After moving to Ipoh, what is left each month?','Try a second budget with higher care or transport costs. Include maintenance and annual bills divided by twelve in housing.', [('Monthly income (RM)',3500),('Housing (RM)',1000),('Food + utilities (RM)',850),('Medical + care (RM)',450),('Transport (RM)',280)]),
('Train trade-off','What is 41 minutes each way worth to you?','Compare the two stops on trains 2010 and 2049 from 4 January 2027. Enter the extra round-trip cost from Pulau Sebang including station access.', [('Seremban rent (RM)',1400),('Pulau Sebang rent (RM)',1100),('Extra cost per day (RM)',10),('Days in KL',20)]),
('Away from home','What would three nights away cost?','Plan ahead. If there is danger, call 999 and follow evacuation orders immediately. Never delay evacuation to calculate costs.', [('Nights away',3),('Room per night (RM)',120),('Extra food per day (RM)',40),('Travel in total (RM)',60)]),
('Water budget','What does a day of buying water cost?','Compare pack sizes for the amount you plan to buy. Enter household totals. This is a cost estimate only. Check local water safety notices separately.', [('Litres to buy per day',12),('Days',2),('Litres per pack',9),('Pack price (RM)',10),('Delivery total (RM)',5)]),
('Three towns','Can RM500,000 buy the middle terrace?','Compare your ceiling with the Q3 2026 NAPIC median in each area. These figures describe recorded sales. Availability and loan eligibility vary.', [('Price ceiling (RM)',500000)])
]
def calculator(c,r):
    label,title,text,fields=TOOL[c]
    inputs=''
    for j,(name,value) in enumerate(fields):
        step='1' if any(w in name.lower() for w in ['days','minutes','nights']) else '0.01'
        mn=0.01 if name in ['Litres per pack','Monthly saving (RM)','RM per SGD','Take-home pay (RM)'] else 0
        mx=100 if name.endswith('(%)') else 31 if 'day' in name.lower() and not any(x in name.lower() for x in ['per','daily']) else 100000000
        inputs+=f'<label>{e(name)}<input required type="number" inputmode="decimal" min="{mn}" max="{mx}" step="{step}" value="{value}"></label>'
    return f'''<section id="tool" class="deskcalc" data-desk="{c}" hidden><div><span class="rubric">{e(label)} / Try your figures</span><h2>{e(title)}</h2><p>{e(text)}</p><a href="{path(r['reports'][0])}">Read the local story →</a></div>
    <div class="numbers"><div class="knobs">{inputs}</div><output aria-live="polite"></output>
    <small>Editable examples only. <span data-storage-hint></span> <button data-storage-open hidden data-i18="22">Change settings</button></small><div class="saving"><button data-slot="A">Save A</button><button data-slot="B">Save B</button><button data-clear>Clear both</button></div>
    <div class="scenarios"></div><span role="status"></span></div></section>'''
def service(c,r):
    if c==7:
        return '<p>In danger? Call 999 and follow local instructions. Check live JPS stations and JKM disaster guidance.</p>'+''.join(f'<a class="service" href="{e(u)}">{t} ↗</a>' for t,u in zip(['Kelantan','Terengganu','Pahang','JKM'],r['reports'][0]['sources']))
    if c==5:
        a=r['reports'][0]
        return '<details class="codes"><summary>Decode your title number · GRN, PN, GM, PM, HSD, HSM</summary>'+''.join(f'<p><b>{e(code)}</b> &nbsp; {e(title)} · {e(office)}</p>' for code,title,office in a['comparison']['rows'][1:])+f'<a href="{path(a)}">Check the office and search steps →</a></details>'
    if c==6:return '<div class="timeline"><b>06:00</b> Pulau Sebang &nbsp; → &nbsp; <b>06:41</b> Seremban &nbsp; → &nbsp; <b>08:25</b> KL Sentral <small>KTMB weekday timetable from 4 Jan 2027</small></div>'
    if c in (8,9):
        return '<details class="codes"><summary>'+('Water reports and ferry bookings' if c==8 else 'Where to apply for rent support, check land or report water issues')+'</summary>'+''.join(f'<p><a href="{e(u)}">{e(l)} ↗</a> &nbsp; {e(desc)}</p>' for l,u,desc in HELP[r['slug']])+'</details>'
    return ''
def neighbourhood(c,r):
    groups=places(r);listing=stories(r)
    btns=panels=''
    for j,(place,indices) in enumerate(groups.items(),1):
        btns+=f'<button data-town="{j}" aria-controls="area-{j}" aria-pressed="false">{e(place)}</button>'
        rent=''
        if c==1:
            name,amount,site=RENTS[place]
            rent=f'<p>{e(name)} · <b>{e(amount)}/month</b>. Smart Sewa scheme example only. <a href="{site}">Check eligibility and availability ↗</a></p>'
        links=''.join(f'<a href="{url(listing[i])}">{e(listing[i]["title"])} →</a>' for i in indices)
        panels+=f'<div id="area-{j}" class="townlist" hidden>{rent}<div>{links}</div><button data-follow="{j}">Follow {e(place)} via RSS</button></div>'
    return f'''<section class="nearby" aria-label="Local reading"><div class="towns" hidden>{btns}<a class="hook" href="#tool">{e(TOOL[c][0])} ↘</a></div>{panels}{service(c,r)}</section>'''
def translinks(a):
    return f'<a lang="zh-Hans" class="han" href="{chinese(a)}">{e(a["zh"][0])} →</a><a class="bm" lang="ms" href="{url(a)}?lang=ms">{e(a["bm"][0])} →</a>' if 'zh' in a else ''
def translated(a):
    if not a.get('bm'):return ''
    return ''.join(f'<details class="translation" id="{tag}" lang="{lang}"><summary>{label}</summary><h2>{e(a[tag][0])}</h2>'+''.join(f'<p>{e(p)}</p>' for p in a[tag][1:])+'</details>' for tag,lang,label in [('bm','ms','Ringkasan BM')])
def takeaway(r,a,i,c):
    why=''
    if i<10:
        note,action=THINGS[r['slug']][a['slug']]
        why=f'<div class="take"><b>Why it matters</b><p>{e(note)}</p><b>Check next</b><p>{e(action)}</p></div>'
    return why+f'<a class="trythis" href="../#tool">Try the {e(TOOL[c][0].lower())} →</a>'
def notes(r,c):
    subject=quote(r['publication'])
    note=['Compared the P108 route listings and parking charges.','Added Smart Sewa rent examples and floor areas.','Checked the J30 stop sequence from Kulai.','Compared terrace sales on both sides of the strait.','Separated proposed fishing homes from completed housing and compared terrace prices around Kulim.','Added a title code lookup using the state land office guide.','Compared the January rail schedule and labelled the archive view of Klebang.','Distinguished the two Rantau Panjang gauges by river and district.','Flagged the conflicting start times in Tawau notice 94.','Clarified what is known about six months of rent support and added the HDC application route.'][c]
    return f'''<details id="standards"><summary>Who writes this? How to correct a story</summary><p>This is one of ten regional titles sponsored by Ursa Warrior Technology Sdn Bhd. Publication credits identify the title responsible for each analysis. AI assists with writing, calculations and translation. These articles use published records and attributed coverage. We identify reported accounts separately from our own calculations. Budget examples are hypothetical.</p><p>Send the article link and the evidence for a correction. Material changes are logged here with their date. Please omit private account details, identity numbers and precise home addresses.</p></details><details><summary>Update log · 26 December 2026</summary><p>{e(note)}</p></details><p>Before sending a message, read our <a href="privacy.html">privacy notice</a> or <a lang="ms" href="privacy.html#bm">notis privasi</a>.</p><a href="mailto:hi@ursawarriortechnology.com?subject={subject}%20correction">Request a correction</a><a href="mailto:hi@ursawarriortechnology.com?subject={subject}%20local%20story">Suggest a local story or offer an interview</a>'''

def figure(a,i,c,zh):
    if i!=15 and i!=16 and not (i==12 and c==9):return ''
    def t(en,cn):return e(cn if zh else en)
    label,values,unit,kind=[
    (('P108 · peak intervals','P108 · 繁忙时段班距'),[('Online','网页',20),('Leaflet','路线单张',30)],('min','分钟'),'ticks'),
    (('Two homes at RM1,300','同样月租 RM1,300'),[('PJ','八打灵再也',650),('Shah Alam','莎阿南',1000)],('sq ft','平方尺'),'floor'),
    (('J30 · stops still to travel to JB Sentral','J30 · 距离新山中央车站还有几站？'),[('Terminal Kulai','古来总站',50),('Skudai Parade','士姑来广场',25)],('stops','站'),'ticks'),
    (('Terrace medians · Q3 2026','排屋成交中位数 · 2026 年第 3 季'),[('Barat Daya','西南县',640000),('Timur Laut','东北县',993000),('Seberang Perai Utara','威北',460000),('Seberang Perai Tengah','威中',450000),('Seberang Perai Selatan','威南',400000)],('RM','RM'),'stripe'),
    (('10% on a median terrace · Q3 2026','排屋中位价的一成头期 · 2026 年第 3 季'),[('Kulim','居林',36000),('Kuala Muda','瓜拉姆拉',27000)],('RM','RM'),'tiles'),
    (('Strata search · building field','分层地契查询 · 栋号'),[('Title','原文件','M1-B'),('Search box','查询栏','M1B')],('',''),'pair'),
    (('Daily train time from 4 Jan 2027','2027 年 1 月 4 日起 · 每天车程'),[('Seremban','芙蓉',200),('Pulau Sebang','普罗士邦',282)],('min','分钟'),'ticks'),
    (('JPS danger thresholds · reference only','水利灌溉局危险水位 · 并非实时读数'),[('Golok · Kelantan','吉兰丹 · 哥乐河','9 m'),('Kemaman · Terengganu','登嘉楼 · 甘马挽河','12 m')],('',''),'pair'),
    (('Tawau notice 94 · 26 Dec 2026','斗湖第94号通告 · 2026 年 12 月 26 日'),[('Website','网页','01:30'),('Attached notice','附件','11:30')],('',''),'pair'),
    (('Terrace medians · Q3 2026','排屋成交中位数 · 2026 年第 3 季'),[('Miri','美里',390000),('Kuching','古晋',454000),('Bintulu','民都鲁',590000)],('RM','RM'),'pin')
    ][c]
    if i==16 and c==4:label,values,unit,kind=(('Perlis transfers · Q3 2026','玻璃市成交 · 2026 年第 3 季'),[('≤ RM200k','20万或以下',80),('> RM200k to RM300k','超过20万至30万',65),('> RM300k','超过30万',67)],('sales','宗'),'stripe')
    if i==16 and c==8:label,values,unit,kind=(('KK–Penampang median gap · Q3 2026','亚庇与兵南邦成交中位数差距 · 2026 年第 3 季'),[('Condos & apartments','公寓',90000),('Terraces','排屋',10000)],('RM','RM'),'pin')
    if i==12:label,values,unit,kind=(('SRAS · monthly income ceiling','SRAS · 每月收入上限'),[('Before','调整前',4556),('May 2026','2026 年 5 月',5504)],('RM','RM'),'tiles')
    rows=''
    for key,local,value in values:
        if kind=='pair': mark='<strong>'+e(value)+'</strong>'
        else:
            n=t(*unit)
            length=value/max(x[2] for x in values)*100
            amount=f'RM{value:,}' if n=='RM' else f'{value:,} {n}'
            mark=f'<b>{amount}</b><span><i style="width:{length:.2f}%"></i></span>'
        rows+=f'<div>{t(key,local)}{mark}</div>'
    return f'<figure class="quickfigure {kind}"><figcaption>{t(*label)}</figcaption>{rows}</figure>'
