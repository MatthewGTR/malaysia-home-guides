"""Ten individually composed regional editorial websites. The public source content is shared only as structured data."""
from html import escape as e
from urllib.parse import urlparse
from datetime import date
from pathlib import Path
import json
NEWS=json.loads((Path(__file__).resolve().parents[1]/'src/news.json').read_text())
SPONSOR='Sponsored by Ursa Warrior Technology Sdn Bhd'
INSIGHTS=json.loads((Path(__file__).resolve().parents[1]/'src/insights.json').read_text())
REPORTS=json.loads((Path(__file__).resolve().parents[1]/'src/reports.json').read_text())
def editions(regions):
    for r in regions:
        r['reports']=REPORTS[r['slug']]
        r['archive']=r['articles']
        for feature in r['archive']:feature['channel']='guides'
        r.update(NEWS[r['slug']])
        r['insight']=dict(INSIGHTS[r['slug']],channel='insights')
        d=DESIGNS[r['slug']]
        r['family']=d['family']
        d.update(name=r['publication'],label=r['label'],section='In the headlines',note=r['label'])
    return regions
def path(a):
    return a.get('channel','news')+'/'+a['slug']+'.html'
def sources(a):
    if 'sources' not in a:return ''
    assert len(a['sources'])==len(a['evidence'])
    links=''.join(f'<li><a href="{e(url)}">{e(label)}</a></li>' for url,label in zip(a['sources'],a['evidence']))
    if a.get("bm"):
        return f'<section class="sources"><ul>{links}</ul><p>We compared the records above. Scenarios illustrate the decisions a household might face. Check for subsequent changes with the source agency.</p></section>'
    if a.get("channel")=="insights":
        return f'<section class="sources"><ul>{links}</ul><p>Our calculations use the periods and geographic boundaries identified in the article. Population and income estimates are rounded.</p></section>'
    return f'<section class="sources"><ul>{links}</ul><p>We reviewed published records and local coverage. Residents’ accounts come from the outlets credited here. The date above is the publication date of our analysis.</p></section>'


DESIGNS = {
    "kuala-lumpur": {"name": "KL & Putrajaya Home Guide", "mark":"KL", "family":"urban", "label":"City living & home decisions", "section":"The city guide", "note":"Plan your city routine."},
    "selangor": {"name":"Selangor Home Guide","mark":"S","family":"suburban","label":"Neighbourhood living","section":"Find your next neighbourhood","note":"Daily life comes first."},
    "johor": {"name":"Johor Home Guide","mark":"J","family":"business","label":"Property & everyday life","section":"Guides for your next move","note":"Practical decisions for Johor."},
    "penang": {"name":"Penang Home Guide","mark":"P","family":"heritage","label":"Island & mainland living","section":"The latest property reading","note":"Understand the place before the property."},
    "kedah-perlis": {"name":"Kedah & Perlis Home Guide","mark":"KP","family":"rural","label":"Homes, towns & quieter living","section":"A slower, clearer search","note":"Compare what really matters."},
    "perak": {"name":"Perak Home Guide","mark":"P","family":"gallery","label":"Neighbourhoods & property essentials","section":"Read the practical guides","note":"Explore your options with care."},
    "negeri-sembilan-melaka":{"name":"Negeri Sembilan & Melaka Home Guide","mark":"NM","family":"southern","label":"Home and heritage","section":"The home-search collection","note":"A place that supports daily life."},
    "east-coast":{"name":"East Coast Home Guide","mark":"EC","family":"coastal","label":"Pahang · Terengganu · Kelantan","section":"Practical coastal living guides","note":"Prepare for your property journey."},
    "sabah-labuan":{"name":"Sabah & Labuan Home Guide","mark":"SL","family":"tropical","label":"Home search & everyday connections","section":"Explore the local guides","note":"Look beyond the listing."},
    "sarawak":{"name":"Sarawak Home Guide","mark":"S","family":"river","label":"Homes, routines & local context","section":"Property guides & field notes","note":"Make a grounded decision."},
}

def minutes(a):
    return max(1, round(sum(len((h+' '+p).split()) for h,p in a['sections'])/170))

def head(title,desc,css):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)}</title><meta property="og:title" content="{e(title,quote=True)}"><meta property="og:description" content="{e(desc,quote=True)}"><meta name="description" content="{e(desc,quote=True)}"><meta name="robots" content="noindex, follow"><link rel="stylesheet" href="{e(css,quote=True)}"></head>'

PHOTOS=json.loads((Path(__file__).resolve().parents[1]/'src/photographs.json').read_text())
