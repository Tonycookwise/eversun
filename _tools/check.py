"""Run offline link, product and metadata checks. No external packages required."""
import csv
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://www.yjeversun.com/'

class Page(HTMLParser):
    def __init__(self, name):
        super().__init__()
        self.ids = Counter()
        self.links = []
        self.headings = 0
        self.canonical = ''
        self.content = (ROOT/name).read_text(encoding='utf-8')
        self.feed(self.content)
        assert self.headings == 1, name
        assert self.canonical == BASE + ('' if name == 'index.html' else name), name
        assert all(v == 1 for v in self.ids.values()), name
        assert 'noindex' not in self.content.lower() and '_preview/' not in self.content
        assert 'images/logo.png' in self.content
        for data in re.findall(r'<script type="application/ld\+json">(.*?)</script>', self.content, re.S):
            assert json.loads(data)['@context'] == 'https://schema.org'

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'h1':
            self.headings += 1
        if tag == 'img':
            assert 'alt' in d, attrs
        if d.get('rel') == 'canonical':
            self.canonical = d['href']
        if d.get('id'):
            self.ids[d['id']] += 1
        assert 'download' not in d
        self.links.extend(d[k] for k in ('src','href','action','data-catalog') if d.get(k))

def main():
    paths = list(ROOT.glob('*.html')) + list((ROOT/'collections').glob('*.html'))
    pages = {p.relative_to(ROOT).as_posix():Page(p.relative_to(ROOT).as_posix()) for p in paths}
    site = ET.parse(ROOT/'sitemap.xml')
    urls = [url.text for url in site.findall('.//{*}loc')]
    assert sorted(urls) == sorted(p.canonical for p in pages.values())
    images = set()
    for name, page in pages.items():
        for ref in page.links:
            assert '.pdf' not in ref.lower()
            absolute = urljoin(BASE+name, ref)
            if not absolute.startswith(BASE):
                continue
            url = urlsplit(absolute)
            path = unquote(url.path.lstrip('/')) or 'index.html'
            assert (ROOT/path).is_file(), (name, ref)
            if path in pages and url.fragment:
                assert unquote(url.fragment) in pages[path].ids, (name, ref)
            if path.lower().endswith(('.png','.jpg','.webp')):
                images.add(path)
    with (ROOT/'_tools/products.csv').open(encoding='utf-8', newline='') as file:
        rows = list(csv.DictReader(file))
    ids = [k for n,p in pages.items() if n.startswith('collections/') for k in p.ids if re.fullmatch(r'ES\d{3}', k)]
    assert sorted(ids) == sorted(row['sku'] for row in rows)
    for row in rows:
        code = row['sku']
        for key in ['index.html','Eversun_Catalog_2026.html','new-collection.html','new-arrivals.html']:
            assert '"'+code+'"' in pages[key].content, (code, key)
        images.add('images/new-arrivals/'+code+'.webp')
        if row['pack_image']=='yes':
            images.add('images/new-arrivals/'+code+'-pack.webp')
    images.update(f'images/collection-2026-27/page-{n:02d}.webp' for n in range(1,37))
    assert all((ROOT/img).stat().st_size > 0 for img in images)
    assert (ROOT/'CNAME').read_text().strip() == 'www.yjeversun.com'
    print(len(pages), 'pages checked,',len(images),'images referenced,',len(ids),'product anchors')
    return images

if __name__ == '__main__':
    main()
