"""Article photographs and compact annotated charts for regional features."""
from html import escape as e
from regional_designs import PHOTOS, path

def source(x):
    return f'<a href="{e(x["source"])}">{e(x["author"])}</a> · <a href="{e(x["link"])}">{e(x["license"])}</a>'

def asset(r,key):
    return PHOTOS[r['slug']][next((a['photoKey'] for a in r['reports'] if a['slug']==key), 'new' if key==r['insight']['slug'] else key)]

def picture(r,index,pre=''):
    x=asset(r,index)
    kind='Regional view · ' if pre and any(a['slug']==index for a in r['articles']) else ''
    return f'''<figure class="place"><img src="{pre}assets/{x['file']}" alt="{e(x['caption'])}" decoding="async"><figcaption>{kind}{e(x['caption'])} <details><summary>Photo credit</summary>{source(x)} · WebP and display crop under the same licence</details></figcaption></figure>'''

def thumbnail(r,v):
    x=asset(r,v['slug'])
    return f'<img class="print" src="assets/{x["file"]}" loading="eager" fetchpriority="low" alt="{e(x["caption"])}">'

def credits(r,stories):
    photos=[asset(r,v['slug']) for v in stories]
    lis=''.join(f'<li>{e(x["caption"])} · {source(x)}</li>' for x in photos)
    return f'<details class="byline"><summary>Market photo credits</summary><p>WebP versions and display crops retain each linked licence.</p><ul>{lis}</ul></details>'

def spotlight(r,code):
    a=r['insight']
    return f'''<section id="insights" class="focus focus{code}">{picture(r,a['slug'])}<div><span class="rubric">In the data &nbsp; / &nbsp; {e(a["category"])}</span><h2><a href="{path(a)}">{e(a["title"])}</a></h2><p>{e(a["deck"])}</p><a href="{path(a)}" class="focuslink">See the numbers <span aria-hidden="true">↗</span></a><a class="han" lang="zh-Hans" href="zh/{a['slug']}.html">{e(a['zh'][0])} →</a></div></section>'''

# The values plotted are from the tables or the calculations explained in the feature.
def graphic(r):
    a=r['insight']
    key=r['slug']
    label,*vals=a['context']
    notes=''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k,v in vals)
    context=f'<section class="context"><h2>{e(label)}</h2><dl>{notes}</dl></section>'
    graph={
     'kuala-lumpur':('Under-fives and ages 70+ in KL','Children under 5','Ages 70+', [('1980',121000,17000),('2020',129100,78100),('2025',101200,101200),('2026',99400,102300)],'DOSM · Estimated people, rounded. Selected years.'),
     'johor':('Terrace prices by district','Median','75th percentile',[('Batu Pahat',355000,485000),('Kulai',460000,550000),('Muar',505000,733500),('Johor Bahru',600000,745250)],'NAPIC · Ringgit, Q3 2026 preliminary figures.'),
     'penang':('Older residents per 100 under-fives','2020','2026',[('Timur Laut',143,296),('Seberang Perai Tengah',81,140),('Barat Daya',81,133),('Seberang Perai Utara',86,125),('Seberang Perai Selatan',64,110)],'DOSM · Residents aged 65 and over per 100 children under five.'),
     'east-coast':('The balance in three districts','Under 5','Ages 65+',[('Kuantan',37600,43500),('Kota Bharu',49100,48000),('Kuala Terengganu',26600,21000)],'DOSM · Estimated residents in 2026.'),
     'sabah-labuan':('Household income by district','Mean','Median',[('Kota Kinabalu',8715,5896),('Penampang',7550,6090),('Putatan',7377,6563)],'DOSM · Gross monthly household income in RM, 2024.'),
     'sarawak':('How sales progressed','Bintulu','Kuching',[('At six months',47,1),('At nine months',59,13)],'NAPIC · Cumulative sales in the selected terrace price band.'),
    }
    if key in graph:
        title,left,right,rows,note=graph[key]
        ceiling=max(max(x,y) for _,x,y in rows)
        content=f'<div class="keypair"><span>{e(left)}</span><span>{e(right)}</span></div>'
        for category,x,y in rows:
            content+=f'<div class="twin"><strong>{e(category)}</strong>'
            for name,val in [(left,x),(right,y)]:
                content+=f'<div><span class="srtext">{e(name)} </span><i style="--value:{val/ceiling*100:.3f}%"></i><b>{val:,}</b></div>'
            content+='</div>'
    elif key in ('negeri-sembilan-melaka','selangor','kedah-perlis'):
        title,labels,rows,note={
          'negeri-sembilan-melaka':('Seremban’s lead over Jasin',['2022','2024'],[489,71],'DOSM · Difference in median monthly household income, RM.'),
          'selangor':('A fixed rent of RM3,000',['2022','2024'],[23.8,27.0],'Example rent as a percentage of Sepang’s median gross household income.'),
          'kedah-perlis':('Which district was ahead?',['2022 · Langkawi','2024 · Kulim'],[752,153],'DOSM · Lead in median monthly household income, RM.')
        }[key]
        content='<div class="rings">'
        pct=key=='selangor'
        for l,n in zip(labels,rows):
            circle=n if pct else n*100/max(rows)
            value=str(n)+'%' if pct else 'RM'+str(n)
            content+=f'<div><strong style="--angle:{circle:.3f}%">{value}</strong><b>{e(l)}</b></div>'
        content+='</div>'
        if not pct:note+=' The larger gap fills the ring.'
    else:
        title='What changed in Kinta?'
        content='<div class="formula"><b>24,400</b>more people in the labour force<b>+ 1,900</b>fewer people unemployed<b>= 26,300</b>more people employed</div>'
        note='DOSM · Changes in estimated counts, 2022 to 2024.'
        context=''
    return f'<figure class="mini"><figcaption>{e(title)}</figcaption>{content}<small>{e(note)}</small></figure>'+context

