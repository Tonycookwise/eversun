"""Refresh inline data and static collection pages. Offline only, Python standard library."""
import csv
import json
import re
from collections import defaultdict
from html import escape, unescape
from pathlib import Path
from urllib.parse import quote

import promotion as promo

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SITE = 'https://www.yjeversun.com/'
OLD = 'Eversun_Catalog_2026.html'
NEW = 'new-arrivals.html'
BOOK = 'new-collection.html'
INTRO = {
    'Tea Infusers': 'Explore silicone tea infusers, SUS304 stainless steel mesh filters and two-piece gift sets for loose-leaf tea. Compare character designs and retail packaging.',
    'Spatulas': 'Compare patterned spatulas with coordinated wood-handle sets. See the three sizes side by side and ask about countertop displays.',
    'Baking Sets': 'Browse baking gift sets with coordinated utensils and seasonal designs, from Halloween baking to Christmas gifting.',
    'Cookie Cutters': 'Explore seasonal cookie cutter sets and see the retail displays for Easter, Halloween, Christmas and harvest assortments.',
    'Bag Clips': 'Choose from Nordic patterns, animal faces and festive bag clips. Compare individual motifs with packaged gift sets.',
    'Kitchen Tongs': 'Browse kitchen and ice tongs with character tips and themed handles. Choose an item code to discuss colors and retail presentation.',
    'Pizza Cutters': 'Compare ocean shapes and festive pizza cutters. Select a design to see its matching retail pack where available.',
    'Drink Accessories': 'Discover themed bottle openers, decorative bottle stoppers and straws with toppers for coordinated drinks collections.',
    'Kitchen Utensil Sets': 'Compare coordinated kitchen tools by color and handle style. Ask about set contents and storage options for your range.',
    'Cutting Boards': 'Explore fruit shapes, coordinated boards and storage racks. Ask for the dimensions and packing options for your selection.',
    'Kitchen Scissors': 'Compare kitchen shears, handle shapes and specialty blade designs. Use the item code to request specifications for your selection.',
    'Silicone Bento Boxes': 'See silicone bento boxes with fruit, animal and festive designs. Compare the collection and ask about retail packaging.',
    'Silicone Cleaning Brushes': 'Browse decorative silicone cleaning brushes with fruit and character motifs. Ask about colors, packaging and samples.',
}

def read(path):
    return path.read_text(encoding='utf-8')

def compact(data):
    return json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')

def block(src, name, text, html=False):
    markers = [('<!-- '+v+' '+name+' -->' if html else '// '+v+' '+name) for v in ('BEGIN','END')]
    a,b=markers
    assert src.count(a)==src.count(b)==1, name
    return src[:src.index(a)+len(a)]+'\n'+text.strip()+'\n'+src[src.index(b):]

def old_index(src):
    pages = re.findall(r'<section class="page" id="page-\d+" data-page="(\d+)">(.*?)</section>',src,re.S)
    out=[]
    photos=set()
    for p,body in pages:
        cat=unescape(re.search(r'class="category-title">([^<]+)',body)[1])
        refs=[]
        for file,alt,code in re.findall(r'<img src="images/(p\d{3}_\d{2}\.\w+)" alt="([^"]*)".*?class="card-code">([^<]+)',body,re.S):
            stem=Path(file).stem
            assert stem not in photos and (ROOT/'images'/file).is_file() and alt==code, file
            photos.add(stem)
            refs.append([file,unescape(code)])
        assert len(refs)==body.count('class="card-code"')>0
        out.append([int(p),cat,refs])
    assert len(out)==139 and len(photos)==2611
    return out

def slug(cat):
    return 'collections/'+cat.lower().replace(' ','-')+'.html'

def photo(code,pack=False):
    return 'images/new-arrivals/'+code+('-pack' if pack else '')+'.webp'

def product_card(row,featured=False):
    code,name,cat,page,info,themes,paired,keywords=row
    name=escape(name)
    src=photo(code,code=='ES244')
    alt=name+(' in retail packaging' if code=='ES244' else '')
    path=promo.PATHS.get(code,NEW+'?item='+code)
    if featured:
        return f'<article class="item"><a class="view" href="{path}"><img loading="lazy" src="{src}" alt="{alt}" width="640" height="640"><span class="sku">{code}</span><span class="name">{name}</span></a><a class="quote" href="index.html?pick={code}#contact">Request a Quote</a></article>'
    details=info or f'See the collection on page {page}. Ask for details by item code.'
    more=''
    if code in promo.SPECS:
        spec=promo.SPECS[code]
        details=spec['material']+' · '+promo.dim(spec['size_cm'])
        more=f'<a class="spec" href="../{path}">Specs &amp; packing →</a>'
    return f'''<article id="{code}"><a href="../{path}"><img src="../{src}" loading="lazy" width="640" height="640" alt="{alt}">
<small>{code}</small><h2>{name}</h2></a>
<p>{escape(details)}</p>{more}<button type="button" data-add="{code}" data-label="{code} · {name}">+ Add to Inquiry</button></article>'''

def collection(cat,group,common):
    url=SITE+slug(cat)
    entries=[{'@type':'ListItem','position':i,'name':r[0]+' '+r[1],'url':SITE+promo.PATHS[r[0]] if r[0] in promo.PATHS else url+'#'+r[0]} for i,r in enumerate(group,1)]
    schema={'@context':'https://schema.org','@type':'CollectionPage','name':cat,'url':url,'description':INTRO[cat],
            'publisher':promo.ORG,'mainEntity':{'@type':'ItemList','numberOfItems':len(entries),'itemListElement':entries}}
    vals={'HELP':promo.range_help(cat),'TITLE':escape(cat),'INTRO':escape(INTRO[cat]),'URL':url,'COUNT':str(len(group)),
          'PAGE':str(group[0][3]),'SCHEMA':compact(schema),'QUERY':quote(cat),'INQUIRY':common,
          'IMAGE':SITE+photo(group[0][0]),'PRODUCTS':'\n'.join(map(product_card,group))}
    return re.sub('@([A-Z]+)@',lambda match:vals[match[1]],read(HERE/'range.html'))

def main():
    palette='<style>\n'+read(HERE/'palette.css').strip()+'\n</style>'
    common=read(HERE/'inquiry.js')
    lookup=read(HERE/'lookup.js')
    products=[]
    codes=set()
    by_category=defaultdict(list)
    with (HERE/'products.csv').open(encoding='utf-8',newline='') as f:
        for r in csv.DictReader(f):
            code=r['sku']
            assert re.fullmatch(r'ES\d{3}',code) and code not in codes and code not in ('ES045','ES046'),code
            codes.add(code)
            page=int(r['page'])
            assert 5<=page<=35 and r['category'] in INTRO and r['name']
            assert (ROOT/photo(code)).is_file() and r['pack_image'] in ('','yes')
            paired=r['pack_image']=='yes'
            assert (ROOT/photo(code,True)).is_file()==paired
            row=[code,r['name'],r['category'],page,r['description'],r['themes'],paired,r['keywords']]
            by_category[r['category']].append(row)
            products.append((int(r['priority'] or 10000),row))
    rows=[row for _,row in sorted(products)]
    pages={f:read(ROOT/f) for f in ('index.html',OLD,NEW,BOOK)}
    archive=old_index(pages[OLD])
    for f in list(pages):
        shared=common
        if f!=BOOK:
            shared+='\nconst specPaths='+compact(promo.PATHS)+';'
        body=block(pages[f],'inquiry',shared)
        if f in (NEW,OLD):
            body=block(body,'lookup',lookup)
            body=block(body,'records','const records='+compact(rows)+';')
        elif f==BOOK:
            body=block(body,'reader','const productPages='+compact({r[0]:r[3] for r in rows})+';')
        else:
            quotes=[[*r[:4],r[6]] for r in rows]
            body=block(body,'quote-data','const quoteData='+compact(quotes)+';\nconst archiveData='+compact(archive)+';')
        pages[f]=body
    links=[]
    for cat,group in by_category.items():
        links.append(f'<a href="{slug(cat)}">{escape(cat)}</a>')
        pages[slug(cat)]=collection(cat,group,common)
    pages[NEW]=block(pages[NEW],'ranges','\n'.join(links),True)
    pages[NEW]=block(pages[NEW],'featured','\n'.join(product_card(r,True) for r in rows[:12]),True)
    listing={'@context':'https://schema.org','@type':'CollectionPage','name':'New Arrivals 2026–2027','url':SITE+NEW,
             'mainEntity':{'@type':'ItemList','itemListElement':[{'@type':'ListItem','position':i,'name':c,'url':SITE+slug(c)} for i,c in enumerate(by_category,1)]}}
    pages[NEW]=block(pages[NEW],'collection-schema','<script type="application/ld+json">'+compact(listing)+'</script>',True)
    pages['index.html']=block(pages['index.html'],'buyer-guides',promo.hub(),True)
    promo.generate(pages,rows,slug,common)
    urls=[SITE+('' if p=='index.html' else p) for p in pages]
    pages['sitemap.xml']='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join('  <url><loc>'+url+'</loc></url>\n' for url in urls)+'</urlset>\n'
    pages['llms.txt']=promo.resources(read(ROOT/'llms.txt'),rows,slug)
    for name,body in pages.items():
        if name.endswith('.html'):
            body=block(body,'palette',palette,html=True)
        path=ROOT/name
        path.parent.mkdir(exist_ok=True)
        if not path.exists() or body!=read(path):
            path.write_text(body,encoding='utf-8')
    print(len(rows),'new products /',len(links),'ranges /',len(urls),'public pages')
if __name__=='__main__':
    main()
