"""Compile each site at its own origin, and forward old GitHub bookmarks."""
from pathlib import Path
from html import escape
from urllib.parse import urlparse
import shutil, re, json, sys

ROOT=Path(__file__).resolve().parents[1]
LEGACY='https://matthewgtr.github.io/malaysia-home-guides/'

def external_page(markup,key,origin,rel):
    address=urlparse(origin)
    if address.scheme!='https' or not re.fullmatch(r'[a-z0-9.-]+',address.netloc) or address.path not in ('','/') or address.query or address.fragment:
        raise ValueError('Expected an HTTPS origin without a subdirectory')
    base=origin.rstrip('/')+'/'
    previous=LEGACY+key+'/'
    if markup.count(previous)!=2:
        raise ValueError(f'Unexpected sharing metadata on {key}/{rel}')
    markup=markup.replace(previous,base)
    url=base+('' if rel=='index.html' else rel)
    markup=markup.replace('</head>',f'<link rel="canonical" href="{escape(url)}"></head>')
    if LEGACY in markup:
        raise ValueError(f'Parent URL remains on {rel}')
    return markup

def forward(markup):
    """Retain social tags, direct readers to the matching page and preserve anchors."""
    head=markup.split('</head>')[0].replace('<link rel="stylesheet" href="../assets/site.css">','').replace('<link rel="stylesheet" href="assets/site.css">','')
    head=re.sub(r'<link rel="alternate"[^>]*>|<script defer src="[^"]+"></script>', '', head)
    url=re.search(r'<link rel="canonical" href="([^"]+)">',head)[1]
    label=re.search(r'<meta property="og:site_name" content="([^"]+)">',head)[1]
    return (head+f'<script>location.replace({json.dumps(url)}+location.search+location.hash)</script>'
        +f'<meta http-equiv="refresh" content="0;url={url}"></head>'
        +f'<body><p><a href="{url}">Continue to {label}</a></p></body></html>')

def export(key,origin,dest):
    from build import articles,regions
    edition=next(r for r in regions if r['slug']==key)
    dest=Path(dest).resolve()
    if dest.is_relative_to(ROOT):
        raise ValueError('Export outside the GitHub source repository')
    (dest/'assets').mkdir(parents=True,exist_ok=True)
    shutil.copyfile(ROOT/'src/editions.css',dest/'assets/site.css')
    for f in (ROOT/key/'assets').glob('view-*.webp'):
        shutil.copyfile(f,dest/'assets'/f.name)
    from desks import extras
    extras(edition,dest,origin)
    for rel,markup in articles(edition):
        target=dest/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        target.write_text(external_page(markup,key,origin,rel))

if __name__=='__main__':
    key,dest=sys.argv[1:]
    export(key,json.loads((ROOT/'src/origins.json').read_text())[key],dest)

