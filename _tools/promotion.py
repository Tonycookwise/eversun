"""Generate static buyer guides and tea infuser detail pages alongside the collection index."""
import csv
import json
import re
from html import escape as e
from pathlib import Path
from urllib.parse import quote
from guides import GUIDES, RANGES, TEA, PACK

HERE = Path(__file__).resolve().parent
SITE = 'https://www.yjeversun.com/'
ORG = {'@type':'Organization','@id':SITE+'#organization','name':'Yangjiang Eversun Housewares Co., Ltd.','alternateName':'EVERSUN','url':SITE}
TEMPLATE = (HERE/'detail.html').read_text(encoding='utf-8')
with (HERE/'tea-specs.csv').open(encoding='utf-8',newline='') as source:
    SPECS = {}
    for spec in csv.DictReader(source):
        code = spec['sku']
        assert code not in SPECS and re.fullmatch(r'ES\d{3}',code)
        assert all(v for k,v in spec.items() if not k.startswith('accessory') and k!='set_pieces')
        assert all(bool(spec[k]) == bool(spec['accessory']) for k in ('accessory_cm','accessory_g'))
        SPECS[code] = spec
PATHS = {code:'products/'+code.lower()+'-tea-infuser.html' for code in SPECS}

def guide_path(key):
    return 'guides/'+key+'.html'

def dim(value):
    return value.replace('x',' × ')+' cm'

def hub():
    return '\n'.join(f'<a href="{guide_path(k)}"><strong>{e(v[1])} <span aria-hidden="true">→</span></strong>{e(v[2])}</a>' for k,v in GUIDES.items())

def range_help(cat):
    key,advice = RANGES[cat]
    jumps = ''
    if cat=='Tea Infusers':
        choices = [('ES001','Silicone with stand'),('ES013','SUS304 with stand'),('ES020','SUS304 with dish'),('ES036','Two-piece gift sets')]
        jumps = '<div class="formats">'+''.join(f'<a href="#{code}">{name} ↓</a>' for code,name in choices)+'</div>'
    return f'''<aside class="buying"><p>{e(advice)}</p><a href="../{guide_path(key)}">{e(GUIDES[key][1])} guide →</a></aside>{jumps}'''

def render(path,title,description,image,entity,crumbs,body,common,script=''):
    trail = [{'@type':'ListItem','position':i,'name':name,'item':SITE+ref} for i,(name,ref) in enumerate(crumbs,1)]
    graph = {'@context':'https://schema.org','@graph':[entity,{'@type':'BreadcrumbList','itemListElement':trail}]}
    links = [f'<a href="../{ref or "index.html"}">{e(name)}</a>' for name,ref in crumbs[:-1]]
    links.append(e(crumbs[-1][0]))
    crumb = '<div class="crumb" aria-label="Breadcrumb">'+'<span aria-hidden="true">/</span>'.join(links)+'</div>'
    contact = '../index.html'+('?pick='+entity['sku'] if 'sku' in entity else '')+'#contact'
    values = dict(QUOTE=contact,TITLE=e(title),DESCRIPTION=e(description),IMAGE=SITE+image,URL=SITE+path,
                  SCHEMA=json.dumps(graph,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'),
                  BODY=crumb+'\n'+body,INQUIRY=common,SCRIPT=script)
    return re.sub('@([A-Z]+)@',lambda m:values[m[1]],TEMPLATE)

def tile(item):
    code,name = item[:2]
    url = PATHS.get(code,'new-arrivals.html?item='+code)
    picture = code+'-pack' if code=='ES244' else code
    return f'''<a class="tile" href="../{url}"><img loading="lazy" width="640" height="640" src="../images/new-arrivals/{picture}.webp" alt="{e(name)}"><span><small>{code}</small>{e(name)}</span></a>'''

def table(entries):
    return '<dl>'+''.join(f'<div><dt>{e(label)}</dt><dd>{e(value)}</dd></div>' for label,value in entries)+'</dl>'

def fields(s):
    product = [('Material',s['material']),('Product size',dim(s['size_cm'])),('Weight',s['weight_g']+' g')]
    if s['accessory']:
        product += [(s['accessory']+' size',dim(s['accessory_cm'])),(s['accessory']+' weight',s['accessory_g']+' g')]
    if s['set_pieces']:
        product.insert(0,('Set contents',s['set_pieces']+' tea infusers'))
    packaging = [('Individual pack',s['pack']),('Box size',dim(s['pack_cm'])),
                 ('Inner pack',s['inner']+' pcs'),('Outer carton',s['outer']+' pcs'),
                 ('Carton size',dim(s['carton_cm'])),('Net / gross weight',s['net_kg']+' / '+s['gross_kg']+' kg')]
    return product,packaging

def product(item,others,common):
    code,name,cat,page,copy,themes,paired,_ = item
    path = PATHS[code]
    s = SPECS[code]
    specs,packing = fields(s)
    photo = 'images/new-arrivals/'+code
    images = [photo+'.webp']
    title = name+' · '+code
    description = f"{title} by EVERSUN. {s['material']}, {dim(s['size_cm'])}, {s['weight_g']} g. {s['pack']}. See packing quantities and request a quote."
    second = code=='ES041'
    caption = 'Pack 1' if second else 'Product'
    pictures = f'<figure><img fetchpriority="high" src="../{images[0]}" alt="{e(title)}">'
    pictures += (f'<figcaption>{caption}</figcaption>' if paired else '')+'</figure>'
    choice = ''
    script = ''
    if paired:
        images.append(photo+'-pack.webp')
        caption = 'Pack 2' if second else 'Retail packaging'
        cls = '' if second else ' class="box"'
        pictures += f'<figure{cls}><img src="../{images[1]}" alt="{e(title)} · {caption}"><figcaption>{caption}</figcaption></figure>'
        label = 'Use pack 2 for my inquiry' if second else 'Include this retail packaging in my inquiry'
        choice = f'<label class="choice"><input type="checkbox" id="pack">{label}</label>'
        script = (HERE/'pack.js').read_text(encoding='utf-8')
    entity = {'@type':'Product','name':name,'url':SITE+path,'sku':code,'image':[SITE+i for i in images],
              'description':copy,'category':cat,'brand':{'@type':'Brand','name':'EVERSUN'},'manufacturer':ORG,
              'material':s['material'],'weight':{'@type':'QuantitativeValue','unitCode':'GRM','value':float(s['weight_g'])},
              'additionalProperty':[{'@type':'PropertyValue','name':k,'value':v} for k,v in specs+packing if k not in ('Weight','Material')]}
    note = '<p class="note">The individual pack is a polybag. Check the box dimensions with us before planning your display.</p>' if s['pack']=='Polybag' else ''
    body = f'''<section class="hero">
<div class="gallery"><div class="pictures">{pictures}</div>{choice}</div>
<div class="lead"><small>Tea infusers &nbsp; / &nbsp; {code}</small>
<h1>{e(name)}</h1><p>{e(copy)}</p>
{table(specs)}
<div class="actions"><a class="btn" id="quote" data-product-quote href="../index.html?pick={code}#contact">Request a Quote</a>
<button class="btn" type="button" data-add="{code}" data-label="{code} · {e(name)}">+ Add to Inquiry</button></div>
<p class="note">Review your selection and send the draft from your email app.</p>
</div></section>
<section class="pack"><h2>Packaging &amp; carton details</h2>{table(packing)}{note}</section>
<div class="next"><a class="under" href="../{guide_path(PACK)}">Custom retail packaging →</a>
<a class="under" id="book" href="../new-collection.html?page={page}&amp;item={code}">View in catalog · Page {page} ↗</a></div>
<section class="section"><h2>Compare more designs</h2>
<div class="tiles">{''.join(tile(row) for row in others)}</div>
<div class="next"><a class="under" href="../collections/tea-infusers.html#{code}">All tea infusers →</a>
<a class="under" href="../{guide_path(TEA)}">Custom tea infuser guide →</a></div></section>'''
    return render(path,title,description,images[0],entity,[('Home',''),('Tea Infusers','collections/tea-infusers.html'),(code,path)],body,common,script)

def guide(key,items,slug,common):
    title,topic,short,lead,image,alt,examples,cat,sections = GUIDES[key]
    path = guide_path(key)
    photo = 'images/'+image+'.webp'
    panels = '\n'.join(f'<article><small>0{i}</small><h3>{e(head)}</h3><p>{e(text)}</p></article>' for i,(head,text) in enumerate(sections,1))
    panels = re.sub(r'\bES\d{3}\b',lambda m:'<a class="under" href="../'+PATHS.get(m[0],'new-arrivals.html?item='+m[0])+'">'+m[0]+'</a>',panels)
    body = f'''<section class="hero guide"><div class="lead">
<small>EVERSUN &nbsp; / &nbsp; Buyer guide</small><h1>{e(title)}</h1><p>{e(lead)}</p>
<div class="actions"><a class="btn" href="../index.html?product={quote(topic,safe='')}#contact">Discuss your project</a>
<a class="under" href="../{slug(cat)}">Browse {e(cat.lower())} →</a></div>
<p class="note">Prepare a draft and send it from your email app.</p></div>
<img src="../{photo}" width="640" height="640" alt="{e(alt)}" fetchpriority="high"></section>
<section class="section"><h2>Planning your order</h2><div class="steps">{panels}</div></section>
<section class="section"><h2>Products to compare</h2><div class="tiles">{''.join(tile(items[sku]) for sku in examples)}</div>
<div class="next"><a class="under" href="../index.html#buyer-guides">← All buyer guides</a><a class="under" href="../new-arrivals.html">Explore new arrivals →</a></div></section>'''
    entity = {'@type':'WebPage','name':title,'url':SITE+path,'description':lead,'image':SITE+photo,'publisher':ORG,
              'mentions':[{'@type':'Thing','name':items[c][1]+' · '+c,'url':SITE+PATHS.get(c,'new-arrivals.html?item='+c)} for c in examples]}
    return render(path,title,lead,photo,entity,[('Home',''),('Buyer guides','#buyer-guides'),(topic,path)],body,common)

def generate(pages,rows,slug,common):
    items = {r[0]:r for r in rows}
    assert set(SPECS)=={r[0] for r in rows if r[2]=='Tea Infusers'}
    for key in GUIDES:
        pages[guide_path(key)] = guide(key,items,slug,common)
    for code,path in PATHS.items():
        current = items[code]
        themes = set(current[5].split('|'))-{'Tea accessories','Gift & retail'}
        def relevance(other):
            same_motif = bool(themes.intersection(items[other][5].split('|')))
            return (other not in current[4],not same_motif,SPECS[other]['accessory']!=SPECS[code]['accessory'],abs(int(other[2:])-int(code[2:])),other)
        related = sorted((c for c in SPECS if c!=code),key=relevance)[:3]
        pages[path] = product(current,[items[c] for c in related],common)

def resources(original,rows,slug):
    items = {r[0]:r for r in rows}
    marker = '## 5. Buyer Guides'
    lines = [original.split(marker)[0].rstrip(),'',marker,'']
    lines.extend(f'- [{v[0]}]({SITE}{guide_path(k)}): {v[2]}' for k,v in GUIDES.items())
    lines.extend(['','## 6. New Collection by Category',''])
    lines.extend(f'- [{cat}]({SITE}{slug(cat)})' for cat in RANGES)
    lines.extend(['','## 7. Tea Infuser Specifications','',
                  'Each product page lists the product size, weight, packing quantities and carton measurements. Confirm the selected pack and order terms with EVERSUN.',''])
    for c,s in SPECS.items():
        lines.append(f"- [{c} {items[c][1]}]({SITE}{PATHS[c]}): {s['material']}, {dim(s['size_cm'])}, {s['pack'].lower()}.")
    return '\n'.join(lines)+'\n'
