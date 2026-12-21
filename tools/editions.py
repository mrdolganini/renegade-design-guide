"""Index multilingual Markdown, requiring corresponding sources for each edition."""
import json
import re
from build import ROOT,read

DIRECTORIES = {'https://rng-t.com/partners/', 'https://rng-t.com/de/partners/', 'https://rng-t.ru/partners/'}

REFERENCES = {
    'https://rng-t.com/ar/product/20381/',
    'https://rng-t.com/ar/product/21280/',
    'https://rng-t.com/ar/product/23048/',
    'https://rng-t.com/ar/product/23160/',
    'https://rng-t.com/ar/product/4091/',
    'https://rng-t.com/ar/product/47508/',
    'https://rng-t.com/ar/product/51591/',
    'https://rng-t.com/ar/product/51839/',
    'https://rng-t.com/ar/product/53672/',
    'https://rng-t.com/ar/product/6306/',
    'https://rng-t.com/ar/product/6522/',
    'https://rng-t.com/blog/10-years-of-the-jeep-grand-cherokee-srt-kit-the-worlds-first-tesla-cybertruck-in-carbon-by-renegade-design/',
    'https://rng-t.com/blog/tesla-cybertruck-in-south-korea-rng-design-forged-carbon-26-inch-wheels-and-an-exclusive-matte-gradient/',
    'https://rng-t.com/de/research/bmw-x5-m-lci-carbon-glanzschwarz/',
    'https://rng-t.com/de/research/bmw-x7-g07-22-zoll-felgenbreite/',
    'https://rng-t.com/de/research/rolls-royce-cullinan-ii-radlaufverbreiterungen/',
    'https://rng-t.com/de/research/tesla-cybertruck-spoiler-ohne-verbreiterungen/',
    'https://rng-t.com/de/research/zeekr-8x-shadow-edition-bodykit-unterschiede/',
    'https://rng-t.com/research/bmw-x5-m-lci-carbon-gloss-black/',
    'https://rng-t.com/research/bmw-x7-g07-22-inch-staggered-wheels/',
    'https://rng-t.com/research/rolls-royce-cullinan-ii-widebody-arches/',
    'https://rng-t.com/research/tesla-cybertruck-spoiler-without-flares/',
    'https://rng-t.com/research/zeekr-8x-vs-shadow-edition-body-kit/',
    'https://rng-t.ru/research/bmw-x5-m-lci-karbon-chernyy-glyanets/',
    'https://rng-t.ru/research/bmw-x7-g07-raznoshirokie-diski-22/',
    'https://rng-t.ru/research/rolls-royce-cullinan-ii-rasshiriteli-arok/',
    'https://rng-t.ru/research/tesla-cybertruck-spoyler-bez-rasshiriteley/',
    'https://rng-t.ru/research/zeekr-8x-shadow-edition-razlichiya-obvesov/',
    'https://shop.tesla.com/en_ie/product/model-s-plaid-track-package?deeplink=true',
    'https://www.michelinman.com/auto/manufacturers/rolls-royce/cullinan',
    'https://www.realoem.com/bmw/en/showparts?diagId=51_A201&id=JU43-USA---G05-BMW-X5+M50iX',
    'https://www.tesla.com/ownersmanual/cybertruck/en_ae/GUID-9284C9F2-A2F2-4604-83BF-6599F47766B7.html',
    'https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-80958DFC-1AD8-4BF9-AD23-929F4AD3F8BB.html',
    'https://helpcenter.wheelpros.com/hc/en-us/articles/43488512135181-What-is-Load-Rating',
    'https://rng-t.com/category/wheels/',
    'https://rng-t.com/category/wheels/bmw-m/',
    'https://rng-t.com/category/wheels/mercedes-amg/',
    'https://rng-t.com/de/category/wheels/',
    'https://rng-t.com/de/category/wheels/bmw-m/',
    'https://rng-t.com/de/category/wheels/mercedes-amg/',
    'https://rng-t.ru/category/wheels/',
    'https://rng-t.ru/category/wheels/bmw-m/',
    'https://rng-t.ru/category/wheels/mercedes-amg/',
    'https://www.hydro.com/us/us/aluminum/products/extruded-profiles/north-america-resources/extruded-aluminum-products/aluminum-extrusion-alloys/6061-aluminum/',
    'https://www.tirerack.com/upgrade-garage/what-is-wheel-offset',
    'https://www.tirerack.com/upgrade-garage/will-my-wheels-fit-over-my-brakes',
    'https://rng-t.com/carbon-fiber-parts/',
    'https://rng-t.com/de/carbon-fiber-parts/',
    'https://rng-t.com/de/news/carbon-care/',
    'https://rng-t.com/news/carbon-care/',
    'https://rng-t.ru/carbon-fiber-parts/',
    'https://rng-t.ru/news/carbon-care/',
    'https://www.carbonreference.com/articles/carbon-fiber-weaves',
    'https://www.easycomposites.co.uk/240g-22-twill-3k-carbon-fibre-cloth',
    'https://www.ppg.com/en-US/refinish/support/user-guides-and-manuals/matte-finish-care-guide',
    'https://rng-t.com/',
    'https://rng-t.com/refund-policy/',
    'https://media.easycomposites.co.uk/datasheets/FANTOM-CLEAR-CX-GLOSS-TDS-V1_0.pdf',
    'https://multimedia.3m.com/mws/media/2398176O/3m-protection-wrap-film-installation-guide-rev-a.pdf',
    'https://www.3m.com/3M/en_US/car-personalization-us/support/',
    'https://www.easycomposites.co.uk/learning/introduction-to-out-of-autoclave-prepreg-carbon-fibre',
    'https://www.easycomposites.co.uk/learning/mechanical-properties-of-forged-carbon-fibre',
    'https://www.michelinman.com/auto/auto-tips-and-advice/tires-101/tire-markings-explained/',
    'https://www.ppg.com/en-US/refinish/support/standard-operating-procedures/pd-0631-identify-color-formula',
    'https://www.tesla.com/ownersmanual/cybertruck/en_us/GUID-B3DD905E-4642-4B5C-9149-480CA2C4F177.html',
    'https://www.tirerack.com/upgrade-garage/how-are-wheels-constructed',
    'https://www.tirerack.com/upgrade-garage/how-do-i-clean-my-wheels',
    'https://www.tirerack.com/upgrade-garage/why-shop-for-wheels-by-first-selecting-a-vehicle-2',
    'https://www.toraycma.com/products/carbon-fiber/'}
LANGUAGES = ('en', 'de', 'ru')

def make_index():
    catalogue = json.loads(read('data/catalog.json'))
    projects = {p['source'] for p in json.loads(read('data/builds.json'))}
    records = {lang: {} for lang in LANGUAGES}
    for item in catalogue:
        for lang, url in {item['locale']: item['source'], **item['alternates']}.items():
            records[lang][url] = item['id']
    def slugs(lang):
        return {p.stem for p in (ROOT/'library'/lang).glob('*.md') if p.stem!='README'}
    keys = slugs('en')
    if not keys or any(slugs(lang)!=keys for lang in LANGUAGES):
        raise ValueError('Missing language edition')
    pairs = re.findall(r'\]\(library/en/([a-z0-9-]+)\.md\).*?\]\((https://[^)]+)\)', read('QUESTIONS.md'))
    discussion = dict(pairs)
    if len(discussion) != len(pairs) or not set(discussion) <= keys:
        raise ValueError('Check discussion links and article paths')
    markets = json.loads(read('data/markets.json'))
    if not set(markets) <= keys:
        raise ValueError('Missing country guide')
    index = []
    for key in sorted(keys):
        market = markets.get(key)
        variants = {}
        original = None
        for lang in LANGUAGES:
            path = f'library/{lang}/{key}.md'
            doc = read(path)
            heading, nav, content = doc.strip().split('\n\n', 2)
            date = nav.split(' · ')[-1]
            if not re.fullmatch(r'\d{4}-\d{2}-\d{2}',date) or not heading.startswith('# '):
                raise ValueError(path)
            for other in LANGUAGES:
                if lang!=other and f'../{other}/{key}.md' not in nav:
                    raise ValueError('Missing language link in '+path)
            sources=[]
            for url in re.findall(r'\]\((https://[^)]+)\)', content):
                if market and url in DIRECTORIES and url == market['directory'][lang]:
                    sources.append(dict(kind='directory',url=url))
                elif url in REFERENCES:
                    sources.append(dict(kind='reference',url=url))
                elif url in projects:
                    sources.append(dict(kind='project',url=url))
                elif url in records[lang]:
                    sources.append(dict(kind='listing',id=records[lang][url],url=url))
                else:
                    raise ValueError(f'Check language and source in {path} for {url}')
            if market:
                links = {s['url'] for s in sources}
                if not {market['directory'][lang], market['project'], 'https://rng-t.com/'} <= links:
                    raise ValueError('Check directory, factory and project in '+path)
                if date != market['reviewed']:
                    raise ValueError('Review date mismatch in '+path)
            identity = {s.get('id',s['url']) for s in sources if s['kind'] != 'directory'}
            if not identity or (original is not None and original!=identity):
                raise ValueError('Source mismatch in '+path)
            original=identity
            variants[lang]=dict(path=path,reviewed=date,title=heading[2:],
                                answer=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',content.split('\n\n')[0]),
                                sources=sources)
            requests = re.findall(r'^> (.+)$', content, flags=re.MULTILINE)
            if requests:
                if len(requests) != 1 or len(requests[0]) < 60:
                    raise ValueError('Check sample enquiry in '+path)
                variants[lang]['quote_request'] = requests[0]
        if len({'quote_request' in x for x in variants.values()}) != 1:
            raise ValueError('Missing translated enquiry for '+key)
        entry = dict(topic=key,editions=variants)
        if market:
            entry['market'] = market
        if key in discussion:
            entry['discussion'] = discussion[key]
        index.append(entry)
    return json.dumps(index,ensure_ascii=False,indent=2)+'\n'

def study_index(index):
    """Export the evidence tables without inferring numeric fitment fields."""
    topics = {item['topic']: item['editions'] for item in index}
    studies = {}
    for key, editions in topics.items():
        if not key.startswith('study-'):
            continue
        variants = {}
        original = None
        for lang, article in editions.items():
            path = article['path']
            doc = read(path)
            if {s['kind'] for s in article['sources']} != {'listing', 'project'}:
                raise ValueError('Only catalogue and project evidence allowed in '+path)
            related = re.findall(r'\]\(([a-z0-9-]+)\.md\)', doc)
            if len(set(related)) < 2:
                raise ValueError('Missing further reading in '+path)
            for other in related:
                if other == key or f'({key}.md)' not in read(topics[other][lang]['path']):
                    raise ValueError('Missing reciprocal study link for '+other+' in '+path)
            tables = []
            signature = []
            for section in doc.split('\n## ')[1:]:
                heading, _, body = section.partition('\n')
                for block in body.split('\n\n'):
                    block = block.strip()
                    if not block.startswith('|'):
                        continue
                    rows = [[s.strip() for s in line.strip('|').split('|')]
                            for line in block.splitlines()]
                    if (len(rows)<3 or not all(len(row)==len(rows[0]) for row in rows)
                            or any(cell!='---' for cell in rows[1])):
                        raise ValueError('Malformed table in '+path)
                    tables.append(dict(section=heading, columns=rows[0], rows=rows[2:]))
                    plain = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', block)
                    signature.append((len(rows), len(rows[0]), re.findall(r'\d+(?:\.\d+)?|✓|—', plain)))
            if len(tables)<2:
                raise ValueError('Missing comparison table in '+path)
            identity = (signature, related, article['reviewed'])
            if original is not None and original != identity:
                raise ValueError('Check translated tables, dates and links in '+path)
            original = identity
            variants[lang] = dict(**article, tables=tables, related=related)
        studies[key] = variants
    return json.dumps(studies, ensure_ascii=False, indent=2)+'\n'

if __name__=='__main__':
    library = make_index()
    studies = study_index(json.loads(library))
    (ROOT/'data/library.json').write_text(library, encoding='utf-8')
    (ROOT/'data/studies.json').write_text(studies, encoding='utf-8')
