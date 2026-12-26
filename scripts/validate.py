"""Validate generated static pages, navigation, local asset references and preview indexing."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote
import json, threading, urllib.request
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
import tempfile, shutil
from build import build,regions as publications
from standalone import export
from check_isolation import run as isolation
REPO=Path(__file__).resolve().parents[1]
workspace=tempfile.TemporaryDirectory()
ROOT=Path(workspace.name)/'local'
build(ROOT,local=True)
shutil.copytree(REPO/'src',ROOT/'src',ignore=shutil.ignore_patterns('images'))

class Parse(HTMLParser):
    def __init__(self):
        super().__init__(); self.tags=[]; self.ids=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs); self.tags.append((tag,a))
        if 'id' in a: self.ids.add(a['id'])
    def hasmeta(self,n): return any(t=='meta' and a.get('name')==n and a.get('content') for t,a in self.tags)
def parse(page):
    p=Parse(); p.feed(page.read_text()); return p
root=ROOT.resolve(); pages=list(root.rglob('*.html')); cache={p:parse(p) for p in pages}; count=links=images=0
for page,soup in cache.items():
    assert sum(t=='h1' for t,a in soup.tags)==1,page
    assert sum(t=='title' for t,a in soup.tags)==1,page
    for m in ['description','viewport','robots']: assert soup.hasmeta(m),(page,m)
    for t,a in soup.tags:
        attr='href' if t in ('a','link') else 'src' if t in ('img','script') else None
        if not attr or attr not in a: continue
        uri=urlparse(a[attr])
        if uri.scheme or uri.netloc: continue
        target=(page.parent/unquote(uri.path)).resolve() if uri.path else page
        if target.is_dir(): target=target/'index.html'
        assert target.exists() and target.is_relative_to(root),(page,a[attr],target)
        if uri.fragment and target.suffix=='.html': assert uri.fragment in cache[target].ids,(page,a[attr])
        if t=='img': assert a.get('alt'); images+=1
        links+=1
    count+=1
regions=json.loads((ROOT/'src/regions.json').read_text())
assert len(regions)==10
assert len({a['title'] for r in regions for a in r['articles']})==20
news=json.loads((ROOT/'src/news.json').read_text())
assert len(news)==10 and len({x['publication'] for x in news.values()})==10
for region,edition in news.items():
    for item in edition['articles']:
        assert item['sources'] and all(u.startswith('https://') for u in item['sources'])
        assert (ROOT/region/'news'/(item['slug']+'.html')).exists()
for page in pages:
    assert 'Sponsored by Ursa Warrior Technology Sdn Bhd</span>' in page.read_text() and 'Company registration no.' not in page.read_text()
market=json.loads((ROOT/'src/market.json').read_text())
assert set(market)==set(news)
assert len({a['title'] for items in market.values() for a in items})==100
for slug,items in market.items():
    assert len(items)==len(set(x['slug'] for x in items))==10
    for a in items:
        assert len(a['values'])==len(a['labels']) and min(a['values'])>=0 and a['links']
        assert '<figure class="plot">' in (ROOT/slug/'market'/(a['slug']+'.html')).read_text()
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root)))
threading.Thread(target=server.serve_forever,daemon=True).start()
try:
    for page in pages:
        url=f'http://127.0.0.1:{server.server_port}/'+page.relative_to(root).as_posix()
        with urllib.request.urlopen(url) as resp: assert resp.status==200 and b'<h1>' in resp.read()
finally:
    server.shutdown();server.server_close()

market=json.loads((root/'src/market.json').read_text())
assert len(market)==10 and all(len(group)==10 for group in market.values())
stories=sum(market.values(),[])
for field in ('title','deck'):
    assert len({a[field].casefold().strip() for a in stories})==100,field
paragraphs=[p.casefold().strip() for a in stories for h,p in a['sections']]
assert len(paragraphs)==len(set(paragraphs))
reports=json.loads((ROOT/'src/reports.json').read_text())
assert sum(map(len,reports.values()))==12
for region in market:
    items=[x for x in (root/region).glob('*/*.html') if x.parent.name!='zh']
    assert len(items)==15+len(reports[region])
    assert len({p.read_text().split('class="spread ')[1].split('"')[0] for p in items})==15+len(reports[region])
charts=sum(p.read_text().count('<figure class="plot">') for p in root.glob('*/market/*.html'))
print(f'PASS: {count} served pages, {links} local links/assets, 100 unique market stories, {charts} article charts.')
# Keep archive, local features and market analyses distinct across editions.
all_stories = stories + [a for r in regions for a in r['articles']] + [a for r in news.values() for a in r['articles']]
insights=json.loads((ROOT/'src/insights.json').read_text())
assert len(insights)==10
all_stories+=list(insights.values())
all_stories+=sum(reports.values(),[])
assert len(all_stories)==162
for key in ['title','deck']:
    assert len({a[key].strip().casefold() for a in all_stories})==len(all_stories)
copy=[p.casefold().strip() for a in all_stories for h,p in a['sections']]
assert all(copy) and len(set(copy))==len(copy)
for a in all_stories:
    if 'comparison' in a:
        assert a['comparison']['caption'] and len(set(map(len,a['comparison']['rows'])))==1
for page,soup in cache.items():
    if page.parent.name not in ('guides','market','news','insights','reports'):continue
    raw=page.read_text()
    assert raw.count('<aside class="continue">')==1
    suggestions=[a['href'] for tag,a in soup.tags if tag=='a' and a.get('class')=='entry']
    assert len(set(suggestions))==2
    assert all((page.parent/u).resolve()!=page and (page.parent/u).resolve().is_relative_to(page.parent.parent) for u in suggestions)
    if page.parent.name!='guides':assert '<details><summary>Sources and reporting notes</summary>' in raw
print(f'PASS: {len(all_stories)} distinct stories, {len(copy)} unique paragraphs, two local recommendations per story.')

# A region can use different state tables for its housing and district articles.
districts=json.loads((root/'src/districts.json').read_text())
for item in districts.values():
    counts=item['values']
    assert len(counts)==14 and len(item['areas'])==len(set(item['areas']))
    assert all(len(row)==len(item['areas']) for row in counts)
    for area in zip(*counts):
        assert all(len(series)==3 and all(isinstance(n,int) and n>=0 for n in series) for series in area)
        assert list(map(sum,zip(*area[1:])))==area[0],(item['place'],area)
for region,items in market.items():
    for a in items:
        if a['slug'] in ('housing-types','local-markets'):
            assert a['links'][0] in districts
            raw=(root/region/'market'/(a['slug']+'.html')).read_text()
            assert raw.count('class="lookup"')==1 and raw.count('<select ')==2
    for item in news[region]['articles']:
        assert len(item['evidence'])==len(item['sources']) and all(item['evidence'])
print('PASS: source notes and district totals reconciled across',sum(len(d['areas']) for d in districts.values()),'reporting areas.')

from budgets import BUDGETS,snapshot
from reader import BASE
for r in regions:
    edition=news[r['slug']]
    assert sorted(edition['order'])==[0,1,2,3]
    for entry in r['articles']:
        assert len(entry['evidence'])==len(entry['sources']) and all(entry['evidence'])
        assert len(entry['context'])>=3
    directory=root/r['slug']
    onhome={a.get('href') for t,a in cache[directory/'index.html'].tags if t=='a'}
    for page in directory.glob('*/*.html'):
        assert str(page.relative_to(directory)) in onhome
        if page.parent.name=='zh':
            assert '资料来源与说明' in page.read_text()
        else:assert '<details><summary>Sources and reporting notes</summary>' in page.read_text()
        props={a['property']:a['content'] for t,a in cache[page].tags if t=='meta' and 'property' in a}
        assert props['og:url']==BASE+str(page.relative_to(root))
        assert (root/props['og:image'].removeprefix(BASE)).is_file()
        assert props['og:type']=='article' and props['og:image:alt']
    article=market[r['slug']][1]
    assert article['values']==[snapshot(BUDGETS[article['markets'][0]],3,j)[0] for j in range(3)]
    assert 'id="price-check"' in (directory/'market/below-300k.html').read_text()
for market in BUDGETS.values():
    assert all(len(series)==11 for series in market['series'])
    for i in range(3):
        for count in range(1,11):
            w,t,p,low,high=snapshot(market,count,i)
            assert 0<=low<=high<=w<=t and high<=t-p and 0<=w-low<=p
print('PASS: all 162 stories linked from their editions, sharing tags, local sources and 480 price comparisons checked.')

photos=json.loads((ROOT/'src/photographs.json').read_text())
assert len({item['source'] for group in photos.values() for item in group.values()})==162
for region,group in photos.items():
    assert len(group)==15+len(reports[region])
    for item in group.values():
        assert all(item[key] for key in ('file','author','license','link','source','caption'))
        assert (ROOT/region/'assets'/item['file']).read_bytes()[8:12]==b'WEBP'
    for page in (ROOT/region).glob('*/*.html'):
        html=page.read_text()
        assert html.count('<img ')==1 and 'Photo credit' in html
    home=(ROOT/region/'index.html').read_text()
    assert home.count('<img ')>=12 and '<svg class="print"' not in home
print('PASS: 162 distinct licensed photographs, local copies, alt text, source links and article credits.')

hosts=json.loads((REPO/'src/origins.json').read_text())
directory=(REPO/'index.html').read_text()
from urllib.parse import urljoin
assert len(set(hosts.values()))==10
for edition in publications:
    key=edition['slug']
    origin=hosts[key]
    dest=Path(workspace.name)/key
    export(key,origin,dest)
    isolation(dest,origin)
    assert f'href="{origin}/"' in directory
    assert json.dumps(origin) in directory
    for page in dest.rglob('*.html'):
        rel=page.relative_to(dest)
        url=urljoin(origin,'/' if rel.name=='index.html' else str(rel))
        old=(REPO/key/rel).read_text()
        assert f'<link rel="canonical" href="{url}">' in old
        assert f'content="0;url={url}"' in old and f'href="{url}"' in old
        assert 'location.replace(' in old and 'location.hash' in old
        assert '<article ' not in old and 'github.io' not in old
assert len(list(root.glob('*/zh/*.html')))==23
assert all('id="bm"' in (root/k/'privacy.html').read_text() for k in hosts)
assert all('data-storage-open' in (root/k/'cookies.html').read_text() for k in hosts)
print('PASS: 255 legacy URLs forward to the correct independent pages.')
workspace.cleanup()
