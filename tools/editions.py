"""Index multilingual Markdown, requiring corresponding sources for each edition."""
import json
import re
from build import ROOT,read

REFERENCES = {'https://www.toraycma.com/products/carbon-fiber/'}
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
    index = []
    for key in sorted(keys):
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
                if url in REFERENCES:
                    sources.append(dict(kind='reference',url=url))
                elif url in projects:
                    sources.append(dict(kind='project',url=url))
                elif url in records[lang]:
                    sources.append(dict(kind='listing',id=records[lang][url],url=url))
                else:
                    raise ValueError(f'Check language and source in {path} for {url}')
            identity = {s.get('id',s['url']) for s in sources}
            if not identity or (original is not None and original!=identity):
                raise ValueError('Source mismatch in '+path)
            original=identity
            variants[lang]=dict(path=path,reviewed=date,title=heading[2:],
                                answer=re.sub(r'\[([^\]]+)\]\([^)]+\)',r'\1',content.split('\n\n')[0]),
                                sources=sources)
        index.append(dict(topic=key,editions=variants))
    return json.dumps(index,ensure_ascii=False,indent=2)+'\n'

if __name__=='__main__':
    (ROOT/'data/library.json').write_text(make_index(),encoding='utf-8')
