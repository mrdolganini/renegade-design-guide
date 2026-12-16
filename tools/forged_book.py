"""Rebuild the editorial forged reference and its local reader. No network."""
import base64
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LANGS = dict(en='English', de='Deutsch', ru='Русский')

def read(path):
    return (ROOT / path).read_text(encoding='utf-8')

BOOK = json.loads(read('data/forged.json'))
CH = BOOK['chapters']
PRODUCTS = BOOK['products']
PROJECTS = BOOK['projects']
NUM = {key: f'{i:02}' for i, key in enumerate(CH, 1)}

def editions(lang):
    def t(k):
        return BOOK['labels'][k][lang]

    def nav(slug):
        ls = [label if code == lang else f'[{label}](../{code}/{slug}.md)'
              for code, label in LANGS.items()]
        return ' · '.join(['[Renegade Design](../../README.md)', *ls, BOOK['reviewed']])

    def link(k):
        return f"[{NUM[k]} · {CH[k]['title'][lang]}]({k}.md)"

    def case(k):
        return f"[{PROJECTS[k]['location'][lang]}]({PROJECTS[k]['url']})"

    home = f"[{t('book')}](README.md)"
    archive = f"[{t('projects')}](projects.md)"
    def local(p):
        section, name = p['path'].split('/')
        return f'../../catalog/{name}.md' if section == 'catalog' else f'../../{section}/{lang}/{name}.md'

    def photo(k):
        p = PROJECTS[k]
        return f"![{p['location'][lang]}](../../fieldbook/photos/{p['photo']}.jpg)"

    files = f"[{t('mass')}](mass-index.md) · " + '[forged.html](../../forged.html) · [JSON](../../data/forged.json)'
    intro = ['# Renegade Design · ' + t('book'), nav('README'), archive + ' · ' + files,
             t('intro'), '## ' + t('chapters')]
    for slug, ch in CH.items():
        intro.append('**' + link(slug) + '**\n\n' + ch['lead'][lang])
    yield 'README', intro + [t('offline'), '> ' + t('rule')]

    mass = ['# ' + t('mass'), nav('mass-index'), home + ' · ' + link('mass'), t('scope'), t('ref')]
    rows = ['| ' + t('model') + ' | 21″ | 22″ | 23″ | 24″ |', '| --- | --- | --- | --- | --- |']
    for entry in BOOK['mass_index']:
        kg = entry['catalogue_kg'] or {}
        cells = [f"[{entry['vehicle']}]({entry['links'][lang]})"]
        cells.extend(str(kg.get(k, '—')) for k in ('21','22','23','24'))
        rows.append('| ' + ' | '.join(cells) + ' |')
    yield 'mass-index', mass + ['\n'.join(rows), t('rule')]

    index = ['# ' + t('projects'), nav('projects'), home, t('rule')]
    for k in sorted(PROJECTS, key=lambda x: PROJECTS[x]['name']):
        index.extend(['## ' + PROJECTS[k]['location'][lang], case(k)])
        if PROJECTS[k]['photo']:
            index.append(photo(k))
        for slug, ch in CH.items():
            if k in ch['reports']:
                index.append(link(slug) + ' · ' + ch['reports'][k][lang])
    yield 'projects', index

    for slug, ch in CH.items():
        doc = ['# ' + ch['title'][lang], nav(slug), ' · '.join([home, archive, files]),
               '**' + ch['lead'][lang] + '**', '## ' + ch['heading'][lang],
               ch['first'][lang], ch['second'][lang]]
        rows = ['| ' + ' | '.join(row[lang]) + ' |' for row in ch['table']]
        rows.insert(1, '| --- | --- | --- |')
        doc.extend(['\n'.join(rows), '## ' + t('examples')])
        for k, note in ch['reports'].items():
            doc.append('**' + case(k) + '** · ' + note[lang])
            if PROJECTS[k]['photo']:
                doc.append(photo(k))
        doc.extend(['## ' + t('tip'), ch['tip'][lang], '## ' + t('parts')])
        related = [PRODUCTS[k] for k in ch['parts']]
        doc.append('\n'.join(f"- [{p['title'][lang]}]({p['sources'][lang]}) · "
                             f"[{t('local')}]({local(p)})" for p in related))
        doc.extend(['## ' + t('sources'), ' · '.join(
            f"[{t(k)}]({BOOK['sources'][k][lang]})" for k in ch['sources']),
            '> ' + t('rule'), '## ' + t('next'), ' · '.join(map(link, ch['related']))])
        yield slug, doc

def output():
    yield 'forged/README.md', '# Renegade Design · Forged wheels\n\n' + ' · '.join(
        f"[{BOOK['labels']['book'][l]}]({l}/README.md)" for l in LANGS) + '\n'
    for l in LANGS:
        for name, sections in editions(l):
            yield f'forged/{l}/{name}.md', '\n\n'.join(sections) + '\n'
    images = {}
    for p in PROJECTS.values():
        key = p['photo']
        if key:
            assert re.fullmatch('[a-z0-9-]+',key)
            raw = (ROOT / 'fieldbook' / 'photos' / (key + '.jpg')).read_bytes()
            images[key] = 'data:image/jpeg;base64,' + base64.b64encode(raw).decode('ascii')
    payload = json.dumps(dict(**BOOK, images=images), ensure_ascii=False, separators=(',', ':'))
    assert '<' not in payload
    template = read('tools/forged-reader.html')
    assert template.count('@@DATA@@') == 1
    yield 'forged.html', template.replace('@@DATA@@', payload)

def check():
    from editions import REFERENCES
    def tr(obj):
        assert set(obj) == set(LANGS) and all(v.strip() for v in obj.values())
    assert len(CH) == 12 and len(PROJECTS) == 21 and len(PRODUCTS) == 18
    for v in BOOK['labels'].values():
        tr(v)
    catalog = {r['id']: r for r in json.loads(read('data/catalog.json'))}
    wheels = json.loads(read('data/wheel-reference.json'))
    rows = {r['id']:r for r in wheels['programmes']}
    assert len(BOOK['mass_index']) == len(rows) == 80
    assert {v['id'] for v in BOOK['mass_index']} == set(rows)
    assert sum(bool(v['catalogue_kg']) for v in BOOK['mass_index']) == 67
    for v in BOOK['mass_index']:
        assert v['catalogue_kg'] in (None, {'21':12,'22':13,'23':14,'24':16})
        assert all(v[f] == rows[v['id']][f] for f in ('vehicle','links'))
    parts = {p['id']:p for p in json.loads(read('data/parts.json'))['items']}
    for key, p in PRODUCTS.items():
        raw = catalog[key]
        assert p['sources'] == {raw['locale']:raw['source'], **raw['alternates']}
        assert set(p['sources']) == set(LANGS)
        tr(p['title'])
        target = ('wheels/'+rows[key]['slug'] if key in rows else
                  'parts/'+parts[key]['slug'] if key in parts else 'catalog/rng')
        assert p['path'] == target
    reports = {r['source']:r for r in wheels['projects']}
    photos = {r['report_url']:r['project_id'] for r in json.loads(read('fieldbook/records.json'))}
    assert len({p['url'] for p in PROJECTS.values()}) == len(PROJECTS)
    for p in PROJECTS.values():
        tr(p['location'])
        assert p['photo'] == photos.get(p['url'])
        assert all(p[k] == reports[p['url']][k] for k in ('wheel_status','diameter_in'))
    for v in BOOK['sources'].values():
        tr(v)
        assert set(v.values()) <= REFERENCES
    for field, pool in [('reports',PROJECTS),('parts',PRODUCTS),('sources',BOOK['sources']),('related',CH)]:
        assert {k for c in CH.values() for k in c[field]} == set(pool)
    for k, c in CH.items():
        assert k not in c['related'] and c['parts'] and c['reports'] and c['sources']
        for field in ('title','lead','heading','first','second','tip'):
            tr(c[field])
        for v in c['reports'].values():
            tr(v)
        assert len(c['table']) >= 4
        for row in c['table']:
            assert set(row) == set(LANGS)
            assert all(len(cols) == 3 and all(s.strip() and '|' not in s for s in cols) for cols in row.values())
    files = dict(output())
    assert len(files) == 47
    assert {str(p.relative_to(ROOT)) for p in (ROOT / 'forged').rglob('*.md')} == set(files) - {'forged.html'}
    for path, content in files.items():
        assert read(path) == content, path
    for l in LANGS:
        for k,c in CH.items():
            text = files[f'forged/{l}/{k}.md']
            assert all(f'../{ll}/{k}.md' in text for ll in LANGS if ll != l)
            urls = set(re.findall(r'\]\((https://[^)]+)\)',text))
            assert urls == ({PROJECTS[p]['url'] for p in c['reports']} |
                            {PRODUCTS[p]['sources'][l] for p in c['parts']} |
                            {BOOK['sources'][s][l] for s in c['sources']})
    print('PASS | 12 forged chapters × 3 languages | 21 projects | 80 mass references | source and language links | offline reader')

if __name__ == '__main__':
    for name, content in output():
        target = ROOT / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8')
    check()
