"""Offline release checks. All URLs must be from the curated sources."""
from collections import Counter
import json
from pathlib import Path
import re
from urllib.parse import urlparse
from build import ROOT,build,read
from editions import make_index,study_index,REFERENCES,DIRECTORIES
from compare import DATA,compare,geometry

if not __debug__:
    raise RuntimeError('Run without -O')
projects=json.loads(read('data/builds.json'))
guides=json.loads(read('data/guides.json'))
assert Counter(x['kind'] for x in DATA)=={'wheel-application':80,'part':391,'kit':53,'wheel-design':26}
assert len({x['id'] for x in DATA})==550
assert len({x['make'] for x in DATA}-{'RNG'})==20
urls=set()
for x in DATA+projects:
    assert x['source'] not in urls
    urls.add(x['source'])
assert len(urls)==603
for x in DATA:
    assert x['title'] and re.fullmatch(r'rd-[a-f0-9]{12}',x['id'])
    assert not {'price','in_stock','fitment','approved_diameters'} & set(x)
    urls.update(x['alternates'].values())
    if 'essential' in x:
        z=x['essential']
        assert x['kind']=='kit' and 0<len(z['items'])<=z['selector_total']
        assert all(0<len(t)<56 for t in z['items'])
for u in urls:
    v=urlparse(u)
    assert v.netloc in {'rng-t.com','rng-t.ru'} and v.scheme=='https' and not v.query and not v.fragment
assert len(urls)==1699
assert sum('essential' in x for x in DATA)==39
assert sum(x.get('material_label')=='Carbon/Forged carbon' for x in DATA)==218
assert len(guides)==8 and all((ROOT/'guides'/(g['slug']+'.md')).exists() for g in guides)
allowed={'https://rng-t.com/','https://rng-t.com/sitemap_en.xml','https://rng-t.com/sitemap_de.xml',
         'https://rng-t.ru/sitemap_ru.xml','https://www.tirerack.com/upgrade-garage/what-is-wheel-offset'}
comparison_sources={
    'https://build.1016industries.com/visualizer/purosangue',
    'https://rng-t.com/our-clients/1st-in-the-world-ferrari-purosangue-with-carbon-kit-by-rng-design/',
    'https://rng-t.com/our-clients/ferrari-purosangue-with-full-carbon-body-kit-in-miami/',
    'https://rng-t.com/our-clients/g63-w465-2025-carbon-23-forged-wheels/',
    'https://rng-t.com/our-clients/matt-blue-bmw-xm-with-gloss-black-kit-from-dubai/',
    'https://rng-t.com/wheels/forged-wheels-for-bmw-xm/',
    'https://rng-t.com/wheels/forged-wheels-for-ferrari-purosangue/',
    'https://rng-t.com/wheels/forged-wheels-for-mercedes-benz-g63-w465/',
    'https://vossenwheels.com/galleries/bmw-xm-evo-series-evo-3/',
    'https://www.brabus.com/en-int/cars/tuning/based-on-mercedes/overview/article/p/g-klasse/w-465/amg-g-63/z12-464-pe.html',
    'https://www.hrewheels.com/news/23-modular-available-now',
    'https://www.mansory.com/press-rooms/mansory-pugnator',
    'https://www.novitecgroup.com/en/news/novitec-ferrari-purosangue-esteso/',
}
present=set()
for path in ROOT.rglob('*.md'):
    for href in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
        if href.startswith('https://'):
            if path == ROOT/'comparisons'/'README.md':
                assert href in ['https://huggingface.co/datasets/renegadedesign/forged-wheels-carbon-projects', 'https://www.kaggle.com/datasets/renegadedesign/forged-wheels-and-carbon-in-10-vehicle-builds/versions/2', 'https://gitlab.com/renegade-design/rng-kit-planner/-/blob/main/fitment-checklist.md'],href
            elif path.parent == ROOT/'comparisons':
                assert href in comparison_sources,href
            elif path == ROOT/'QUESTIONS.md':
                assert urlparse(href).netloc in {'www.reddit.com', 'www.bmwclub.ru'}, href
            else:
                assert href in urls|allowed|REFERENCES|DIRECTORIES,href
            present.add(href)
        else:
            local=(path.parent/href).resolve()
            assert ROOT in local.parents and local.is_file(),local
assert urls<=present,urls-present
assert read('index.html')==build()
assert geometry(8.5,35,9.5,30)==dict(outward_mm=17.7,inward_mm=7.7)
assert geometry(8,20,8,25)==dict(outward_mm=-5,inward_mm=5)
for w in (6,8.5,10,12):
    for et in (-25,0,20,55):
        a,b=geometry(w,et,10,40).values()
        assert abs(a+b-(10-w)*25.4)<1e-6
for v in [float('inf'),float('nan'),-1,0]:
    try: geometry(v,35,9,30)
    except ValueError: pass
    else: raise AssertionError(v)
by_id={x['id']:x for x in DATA}
r=compare(by_id['rd-30ab2a37f6ee'],by_id['rd-2e5f771c50e9'])
assert not r['same_labels_only'] and 'Exhaust tips' in r['only_first'] and 'Side skirts' in r['only_second']
print('PASS | 550 listings + 53 builds | 1699 linked source and regional URLs | 39 lists | 8 guides | Markdown | offline build | rim math | kit comparison')

assert read('data/library.json')==make_index(), 'Run python3 tools/editions.py after editing the library'
print('PASS | EN DE RU articles, language links, consistent listing IDs, source URLs and project references')

# Every language must be discoverable through the root and language index.
library=json.loads(read('data/library.json'))
assert len(library)==130
markets = [t['market'] for t in library if 'market' in t]
assert len(markets)==len({m['country'] for m in markets})==30
assert Counter(m['category'] for m in markets)=={'wheels':10,'kits':10,'carbon':10}
assert sum(m['country']==m['project_country'] for m in markets)==17
for m in markets:
    assert m['partner'] and m['city'] and m['project_city']
    assert all(re.fullmatch('[A-Z]{2}',m[k]) for k in ('country','project_country'))
orders = [t for t in library if 'quote_request' in t['editions']['en']]
assert len(orders)==30
assert len({a['quote_request'] for t in orders for a in t['editions'].values()})==90
discussions=[t['discussion'] for t in library if 'discussion' in t]
assert len(discussions)==len(set(discussions))==30
for topic in library:
    for language, article in topic['editions'].items():
        assert '('+article['path']+')' in read('README.md')
        assert '('+topic['topic']+'.md)' in read('library/'+language+'/README.md')
        assert 'project' in {s['kind'] for s in article['sources']} or topic['topic'] in {
            'bmw-x5-g05-essential', 'zeekr-8x-carbon-spoilers'}
        assert 'listing' in {s['kind'] for s in article['sources']}
        assert len(article['answer'])>=65
print('PASS | 130 topics in three languages | 390 indexed articles | 30 countries | 90 sample enquiries | 30 discussion sources')

assert read('data/studies.json') == study_index(library)
studies = json.loads(read('data/studies.json'))
assert len(studies) == 6
for lang in ('en','de','ru'):
    incoming = Counter()
    for item in library:
        doc = read(item['editions'][lang]['path'])
        incoming.update(re.findall(r'\]\(([a-z0-9-]+)\.md\)',doc))
    assert all(incoming[key] >= 2 for key in studies)
print('PASS | 6 technical studies | 18 editions | comparison tables and reciprocal links')

from wheel_book import check as check_wheel_reference
check_wheel_reference()

from body_book import check as check_body_kits
check_body_kits()

from parts_book import check as check_parts
check_parts()

from carbon_book import check as check_carbon
check_carbon()

from forged_book import check as check_forged
check_forged()
