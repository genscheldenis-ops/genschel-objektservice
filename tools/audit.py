#!/usr/bin/env python3
"""Dependency-free audit of a generated site. Does not claim a Google Lighthouse score."""
import json,re,xml.etree.ElementTree as ET
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"public"
CFG=json.loads((ROOT/"site.json").read_text())
BASE=CFG["production_url"].rstrip("/")
LIVE=bool(CFG["publish_ready"] and CFG["legal_approved"] and BASE)
issues=[]
class Audit(HTMLParser):
    def __init__(self):
        super().__init__();self.h1=0;self.ids=set();self.refs=[];self.title='';self.in_title=False
        self.desc='';self.robots='';self.canonical='';self.labels=[];self.schema=[];self.in_schema=False
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag=='h1':self.h1+=1
        if tag=='title':self.in_title=True
        if tag=='meta' and d.get('name')=='description':self.desc=d.get('content','')
        if tag=='meta' and d.get('name')=='robots':self.robots=d.get('content','')
        if tag=='link' and d.get("rel")=="canonical":self.canonical=d.get("href","")
        if tag=='script' and d.get('type')=='application/ld+json':self.in_schema=True
        if 'id' in d:
            if d['id'] in self.ids:issues.append(f'duplicate id {d["id"]}')
            self.ids.add(d['id'])
        if tag=='label' and 'for' in d:self.labels.append(d['for'])
        for k in ('href','src'):
            if k in d:self.refs.append(d[k])
        if 'srcset' in d:self.refs.extend(x.strip().split()[0] for x in d['srcset'].split(','))
        if tag=='img' and ('alt' not in d or 'width' not in d or 'height' not in d):issues.append('image missing dimension or alt')
    def handle_endtag(self,tag):
        if tag=='title':self.in_title=False
        if tag=='script':self.in_schema=False
    def handle_data(self,d):
        if self.in_title:self.title+=d
        if self.in_schema:
            try:self.schema.append(json.loads(d))
            except Exception as e:issues.append(f'invalid JSON-LD: {e}')
def page_path(f):
    rel=f.relative_to(OUT).as_posix()
    return "/"+rel.removesuffix("index.html") if rel.endswith("index.html") else "/"+rel
audits={}; titles=set(); descriptions=set(); indexable=[]
for f in sorted(OUT.rglob('*.html')):
    a=Audit();a.feed(f.read_text());audits[f]=a; path=page_path(f)
    should_index=LIVE and path not in ("/impressum/","/datenschutz/","/404.html")
    if a.h1!=1:issues.append(f'{f} has {a.h1} H1')
    if not a.title or a.title in titles:issues.append(f'{f} duplicated/missing title')
    if not a.desc or a.desc in descriptions:issues.append(f'{f} duplicated/missing description')
    if should_index:
        indexable.append(BASE+path)
        if 'noindex' in a.robots:issues.append(f'{f} should index')
        if a.canonical!=BASE+path:issues.append(f'{f} canonical mismatch: {a.canonical}')
        if not a.schema or not a.schema[0].get('@graph'):issues.append(f'{f} missing structured data')
        else:
            graph=a.schema[0]["@graph"]
            types=[x["@type"] for x in graph]
            for t in ["LocalBusiness","WebSite","WebPage"]:
                if t not in types:issues.append(f"{f}: no {t}")
            if path.startswith("/leistungen/") and "Service" not in types:issues.append(f"{f}: missing Service")
            if path!="/" and "BreadcrumbList" not in types:issues.append(f"{f}: missing breadcrumb")
    elif 'noindex' not in a.robots:issues.append(f'{f} should not index')
    for l in a.labels:
        if l not in a.ids:issues.append(f'{f}: orphan label {l}')
    titles.add(a.title);descriptions.add(a.desc)
for f,a in audits.items():
    for ref in a.refs:
        p=urlsplit(ref)
        if p.scheme or p.netloc:continue
        target=f
        if p.path:
            target=OUT/p.path.strip('/')
            if target.is_dir():target=target/'index.html'
        if not target.is_file():issues.append(f'{f}: broken {ref}')
        elif p.fragment and target in audits and p.fragment not in audits[target].ids:issues.append(f'{f}: missing anchor {ref}')
robots=(OUT/"robots.txt").read_text()
headers=(OUT/"_headers").read_text()
if LIVE:
    if "X-Robots-Tag: noindex" in headers:issues.append("production blocked by headers")
    if f"Sitemap: {BASE}/sitemap.xml" not in robots:issues.append("missing sitemap in robots.txt")
    file=OUT/"sitemap.xml"
    if not file.exists():issues.append("missing sitemap")
    else:
        locs=[x.text for x in ET.parse(file).findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
        if sorted(locs)!=sorted(indexable):issues.append("sitemap doesn't match canonical indexable pages")
else:
    if "X-Robots-Tag: noindex" not in headers:issues.append("preview header missing")
    if (OUT/"sitemap.xml").exists():issues.append("preview should not advertise production sitemap")
print("Mode:", "Production" if LIVE else "Preview (noindex)")
print("HTML pages:",len(audits),"references:",sum(len(a.refs) for a in audits.values()),"indexable content pages:",len(indexable))
print("Issues:",issues)
assert not issues
