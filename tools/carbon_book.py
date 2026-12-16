"""Rebuild the editorial carbon reference and its local reader. No network."""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
LANGS = dict(en='English', de='Deutsch', ru='Русский')

def read(path):
    return (ROOT / path).read_text(encoding='utf-8')

BOOK = json.loads(read('data/carbon.json'))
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
    files = '[carbon.html](../../carbon.html) · [JSON](../../data/carbon.json)'
    intro = ['# Renegade Design · ' + t('book'), nav('README'), archive + ' · ' + files,
             t('intro'), '## ' + t('chapters')]
    for slug, ch in CH.items():
        intro.append('**' + link(slug) + '**\n\n' + ch['lead'][lang])
    yield 'README', intro + [t('offline'), '> ' + t('rule')]

    index = ['# ' + t('projects'), nav('projects'), home, t('rule')]
    for k in sorted(PROJECTS, key=lambda x: PROJECTS[x]['name']):
        index.extend(['## ' + PROJECTS[k]['location'][lang], case(k)])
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
        doc.extend(['## ' + t('tip'), ch['tip'][lang], '## ' + t('parts')])
        related = [PRODUCTS[k] for k in ch['parts']]
        doc.append('\n'.join(f"- [{p['title'][lang]}]({p['sources'][lang]}) · "
                             f"[{t('local')}](../../parts/{lang}/{p['slug']}.md)" for p in related))
        doc.extend(['## ' + t('sources'), ' · '.join(
            f"[{t(k)}]({BOOK['sources'][k][lang]})" for k in ch['sources']),
            '> ' + t('rule'), '## ' + t('next'), ' · '.join(map(link, ch['related']))])
        yield slug, doc

def output():
    yield 'carbon/README.md', '# Renegade Design · Carbon\n\n' + ' · '.join(
        f"[{BOOK['labels']['book'][l]}]({l}/README.md)" for l in LANGS) + '\n'
    for l in LANGS:
        for name, sections in editions(l):
            yield f'carbon/{l}/{name}.md', '\n\n'.join(sections) + '\n'
    payload = json.dumps(BOOK, ensure_ascii=False, separators=(',', ':'))
    assert '<' not in payload
    template = read('tools/carbon-reader.html')
    assert template.count('@@DATA@@') == 1
    yield 'carbon.html', template.replace('@@DATA@@', payload)

def check():
    from editions import REFERENCES
    def tr(obj):
        assert set(obj) == set(LANGS) and all(v.strip() for v in obj.values())
    assert len(CH) == 12 and len(PROJECTS) == 17 and len(PRODUCTS) == 35
    for v in BOOK['labels'].values():
        tr(v)
    parts = {p['id']: p for p in json.loads(read('data/parts.json'))['items']}
    builds = {p['source'] for p in json.loads(read('data/builds.json'))}
    for key, p in PRODUCTS.items():
        assert p == {k: parts[key][k] for k in ('title','slug','sources')}
        assert set(p['sources']) == set(LANGS)
    assert len({p['url'] for p in PROJECTS.values()}) == len(PROJECTS)
    assert all(p['url'] in builds for p in PROJECTS.values())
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
    assert len(files) == 44
    assert {str(p.relative_to(ROOT)) for p in (ROOT / 'carbon').rglob('*.md')} == set(files) - {'carbon.html'}
    for path, content in files.items():
        assert read(path) == content, path
    for l in LANGS:
        for k,c in CH.items():
            text = files[f'carbon/{l}/{k}.md']
            assert all(f'../{ll}/{k}.md' in text for ll in LANGS if ll != l)
            urls = set(re.findall(r'\]\((https://[^)]+)\)',text))
            assert urls == ({PROJECTS[p]['url'] for p in c['reports']} |
                            {PRODUCTS[p]['sources'][l] for p in c['parts']} |
                            {BOOK['sources'][s][l] for s in c['sources']})
    print('PASS | 12 carbon chapters × 3 languages | 17 projects | 35 parts | source and language links | offline reader')

if __name__ == '__main__':
    for name, content in output():
        target = ROOT / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding='utf-8')
    check()
