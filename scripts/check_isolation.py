#!/usr/bin/env python3
"""Check one standalone regional site's HTML, assets and sharing links. No network required."""
import collections
from html.parser import HTMLParser
import pathlib
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit

class Document(HTMLParser):
    def __init__(self,text):
        super().__init__(convert_charrefs=True)
        self.tags=[]
        self.ids=set()
        self.feed(text)
        self.close()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        self.tags.append((tag,a))
        if a.get('id'):
            self.ids.add(a['id'])

def require(check,*error):
    if not check:
        raise SystemExit('FAIL: '+' '.join(map(str,error)))

def run(directory,origin):
    root=pathlib.Path(directory).resolve()
    base=origin.rstrip('/')+'/'
    address=urlsplit(base)
    require(address.scheme in ('https','http') and address.netloc and address.path=='/' and not (address.query or address.fragment),'expected root origin',base)
    home=root/'index.html'
    docs={}
    text={}
    for p in root.rglob('*'):
        if not p.is_file():
            continue
        require(p.resolve().is_relative_to(root),'file escapes site',p)
        if p.suffix in ('.html','.css','.js','.xml','.txt','.webmanifest','.json'):
            s=p.read_text(encoding='utf-8')
            low=unquote(s).casefold().replace(r'\/', '/')
            require(not any(m in low for m in ('matthewgtr.github.io','malaysia-home-guides','malaysia property press')),'old parent-site reference',p)
            if p.suffix=='.html' and p.name!='404.html':
                docs[p]=Document(s)
                text[p]=s
    require(home in docs,'missing homepage',home)
    translations=set(root.glob('zh/*.html'))
    policy={root/(k+'.html') for k in ('privacy','cookies','terms','disclaimer','editorial','contact')}
    require(policy<=set(docs),'missing policy',policy-set(docs))
    articles=set(docs)-{home}-translations-policy
    require(len(translations) in (2,3),'Chinese article count',len(translations))
    for tr in translations:
        require('<html lang="zh-Hans">' in text[tr] and 'content="zh_MY"' in text[tr] and '资料来源与说明' in text[tr],'language metadata',tr)
        require(any(q.name==tr.name for q in articles),'missing original',tr)

    story_count=15+len(list((root/'reports').glob('*.html')))
    require(story_count in (16,17) and len(articles)==story_count,'article count',len(articles),story_count)
    require(collections.Counter(p.relative_to(root).parts[0] for p in articles)=={'guides':2,'insights':1,'market':10,'news':2,'reports':story_count-15},'article distribution',root)
    images=set(root.rglob('*.webp'))
    require(len(images)==story_count,'expected one WebP per story assets',root,len(images))
    data=set()
    for path in images:
        b=path.read_bytes()
        require(b[:4]==b'RIFF' and b[8:12]==b'WEBP' and len(b)==int.from_bytes(b[4:8],'little')+8,'corrupt WebP',path)
        data.add(b)
    require(len(data)==story_count,'duplicate WebP files in',root)
    used=set()
    names=set()
    article_sources=set()
    home_sources=set()
    checked=0
    def target(p,href):
        nonlocal checked
        u=urlsplit(urljoin(base,p.relative_to(root).as_posix()))
        v=urlsplit(urljoin(u.geturl(),href))
        require(v.scheme==address.scheme and v.netloc==address.netloc,'outside origin',p,href)
        raw=unquote(urlsplit(href).path)
        depth=0 if raw.startswith('/') else len(p.parent.relative_to(root).parts)
        for part in raw.split('/'):
            if not part or part=='.':
                continue
            depth+=-1 if part=='..' else 1
            require(depth>=0,'parent escape in',p,href)
        t=(root/unquote(v.path).lstrip('/')).resolve()
        if t.is_dir():
            t=t/'index.html'
        elif not t.suffix and not t.is_file() and t.with_suffix('.html').is_file():
            t=t.with_suffix('.html')
        require(t.is_relative_to(root) and t.is_file(),'broken local reference',p,href,t)
        if v.fragment and t in docs:
            require(unquote(v.fragment) in docs[t].ids,'broken anchor',p,href)
        checked+=1
        return t
    for p,d in docs.items():
        require({'consent','data-settings','storage-clear','consent-status'}<=d.ids,'privacy controls',p)
        require(text[p].index('assets/privacy.js')<text[p].index('assets/desks.js'),'script order',p)
        require('data-consent="decline"' in text[p] and 'data-consent="allow"' in text[p],'consent actions',p)
        incoming=set()
        photos=[]
        credits=[]
        licenses=[]
        styles=[]
        metas={}
        canonical=[]
        expected=base if p==home else base+p.relative_to(root).as_posix()
        urls={expected,expected.removesuffix('.html')}
        for tag,a in d.tags:
            require(tag!='base','base tag changes path resolution',p)
            if tag=='meta':
                prop=a.get('property',a.get('name',''))
                if prop.startswith('og:'):
                    require(prop not in metas,'duplicate metadata',p,prop)
                metas[prop]=a.get('content') or ''
                require(a.get('http-equiv','').lower()!='refresh','unexpected redirect',p)
            if tag=='link' and a.get('rel')=='canonical':
                canonical.append(a.get('href'))
            references=[a[k] for k in ['href','src','poster','action'] if k in a]
            if a.get('srcset'):
                references += [x.strip().split()[0] for x in a['srcset'].split(',')]
            for link in references:
                require(link,'blank URL',p)
                u=urlsplit(link)
                if u.scheme=='data' and tag in ('img','link','source'):continue
                if tag=='a' and (u.scheme=='mailto' or (u.netloc and u.netloc!=address.netloc)):
                    require(u.scheme in ('mailto','https','http'),'invalid external protocol',p,link)
                    if u.netloc=='commons.wikimedia.org':
                        credits.append(link)
                    if u.netloc=='creativecommons.org':
                        licenses.append(link)
                    continue
                t=target(p,link)
                if tag=='a' and t in docs:incoming.add(t)
                if tag=='link' and a.get('rel')=='stylesheet':styles.append(t)
                if tag=='img' and link==a.get('src'):
                    require(a.get('alt','').strip() and t in images,'invalid photo',p,link)
                    photos.append(t)
        require(canonical in ([],[metas.get('og:url')]),'inconsistent canonical',p,canonical)
        require(metas.get('og:url') in urls,'wrong social URL',p,metas.get('og:url'),urls)
        require(metas.get('og:type')==('website' if p==home or p in policy else 'article'),'wrong social type',p)
        require(metas.get('og:site_name') and metas.get('og:image:alt'),'missing social metadata',p)
        names.add(metas.get('og:site_name'))
        for prop in ['og:image','og:image:secure_url','twitter:image','twitter:image:src']:
            if prop=='og:image' or prop in metas:
                v=metas.get(prop,'')
                require(v.startswith(base) and target(p,v) in photos,'wrong social image',p,prop,v)
        require(len(styles)>0,'no local stylesheet',p)
        require(len(photos)==len(set(photos))==len(credits)==len(licenses)==(13 if p==home else 1),'photo/credit counts',p,len(photos),len(credits),len(licenses))
        require(policy<=incoming,'missing footer links',p)
        if p in policy:
            require(home in incoming and 'Photo credit' in text[p],'policy navigation or credit',p)
            continue
        if p==home:
            require((articles|translations).issubset(incoming),'articles missing from homepage',(articles|translations)-incoming)
            home_sources.update(credits)
        else:
            require(home in incoming,'no link to local homepage',p)
            require(len(incoming & (articles|translations) - {p})>=2,'missing related stories',p)
            require('Photo credit' in text[p],'missing article photo credit',p)
            article_sources.update(credits)
            used.update(photos)
    for css in root.rglob('*.css'):
        for href in re.findall(r"""url\(\s*['"]?([^'")]+)['"]?\s*\)""", css.read_text()):
            if not href.startswith('data:'):
                target(css,href)
    require(len(names)==1,'mixed publications',names)
    require(used==images and len(article_sources)==story_count and home_sources.issubset(article_sources),'photo or source mismatch',root)
    print('PASS',base,next(iter(names)),'|',story_count,'articles and distinct credited photographs,',checked,'local URL and asset references')

if __name__=='__main__':
    if len(sys.argv)!=3:
        raise SystemExit('Usage: python3 scripts/check_isolation.py <site-directory> https://example.com')
    run(*sys.argv[1:])
