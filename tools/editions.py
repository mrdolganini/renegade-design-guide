"""Index multilingual Markdown, requiring corresponding sources for each edition."""
import json
import re
from build import ROOT,read

DIRECTORIES = {'https://rng-t.com/partners/', 'https://rng-t.com/de/partners/', 'https://rng-t.ru/partners/'}

REFERENCES = {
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

if __name__=='__main__':
    (ROOT/'data/library.json').write_text(make_index(),encoding='utf-8')
