"""Generate and verify the multilingual individual-parts reference, offline."""
import json
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANG = dict(en='English', de='Deutsch', ru='Русский')

def read(path):
    return (ROOT / path).read_text(encoding='utf-8')

def load(name):
    return json.loads(read('data/' + name + '.json'))

BOOK = load('parts')
ROWS = {r['slug']: r for r in BOOK['items']}
TERMS = BOOK['terms']
KITS = load('body-kits')
CARS = {k['slug']: k['vehicle'] for k in KITS['programmes']}
REPORTS = {p['source']: p for p in KITS['projects']}
MAKES = sorted({r['make'] for r in ROWS.values()})

def table(headers, rows):
    def line(values):
        assert len(values) == len(headers) and all('|' not in v for v in values)
        return '| ' + ' | '.join(values) + ' |'
    return '\n'.join([line(headers), line(['---'] * len(headers)), *map(line, rows)])

def index(make):
    return 'by-' + make.lower().replace(' ', '-')

def edition(lang):
    def t(key):
        return TERMS[key][lang]

    def nav(name):
        links = [f'[{label}](../{l}/{name}.md)' if l != lang else label for l, label in LANG.items()]
        return ' · '.join(['[Renegade Design](../../README.md)', *links, BOOK['reviewed']])

    def link(r):
        region = ' · ' + next(iter(r['sources'])).upper() if len(r['sources']) == 1 else ''
        return f"[{r['title'][lang]}{region}]({r['slug']}.md)"

    def scope(r):
        return ' · '.join(filter(None, [r['vehicle'], r['years']]))

    def compare(rows):
        return table([t('part'), t('range'), t('finish')], [
            [link(r), scope(r), t(r['material'])] for r in rows])

    def make_link(m):
        return f'[{m}]({index(m)}.md)'

    home = f"[{t('book')}](README.md)"
    archive = f"[53 · {t('project')}](projects.md)"
    offline = f"[{t('offline')}](../../parts.html)"
    materials = f"[{t('materials')}](materials.md)"
    intro = ['# Renegade Design · ' + t('book'), nav('README'), materials + ' · ' + archive + ' · ' + offline +
             ' · [JSON](../../data/parts.json)', t('guide'), t('coating'), t('rule')]
    titles = [t('make'), t('part'), t('carbon'), t('linked')]
    counts = []
    for m in MAKES:
        items = [r for r in ROWS.values() if r['make'] == m]
        counts.append([make_link(m), str(len(items)), str(sum(r['material'] == 'carbon' for r in items)),
                       str(sum(bool(r['projects']) for r in items))])
        sections = [f"# {m} · {t('book')}", nav(index(m)), ' · '.join([home, materials, archive, offline]), t('rule')]
        for c in sorted({r['category'] for r in items}, key=t):
            sections.extend(['## ' + t(c), compare([r for r in items if r['category'] == c])])
        yield index(m), sections
    yield 'README', intro + [table(titles, counts), t('reportRule'), '## ' + t('table'),
                             compare([r for r in ROWS.values() if r['mount'] in
                                      ['mount-530', 'mount-532', 'mount-536'] or r['slug'] in
                                      ['carbon-hood-cover-for-bmw-xm', 'carbon-hood-for-bmw-xm-2']])]
    totals = Counter(r['material'] for r in ROWS.values())
    yield 'materials', ['# ' + t('materials'), nav('materials'), ' · '.join([home, archive, offline]),
                        t('coating'), '## ' + t('order'), t('pattern'), t('sample'),
                        compare([r for r in ROWS.values() if r['slug'] in {
                            'carbon-hood-cover-for-bmw-xm', 'carbon-hood-for-bmw-xm-2',
                            'zeekr-8x-carbon-hood-cover','zeekr-8x-carbon-mirror-covers'}]),
                        '## ' + t('doubts'), t('case'),
                        compare([r for r in ROWS.values() if r['material'] in {
                            'conflict','dark','tw','option'}]), '## ' + t('summary'),
                        table([t('finish'),t('quantity')], [[t(k),str(n)] for k,n in totals.most_common()]),
                        t('guide'), t('rule')]
    projects = ['# Renegade Design · ' + t('project'), nav('projects'), home + ' · ' + offline, t('reportRule')]
    for url, p in sorted(REPORTS.items(), key=lambda e: (e[1]['programme'] or 'mercedes-gle', e[1]['city'])):
        model = CARS.get(p['programme'], 'Mercedes-Benz GLE V167')
        group = [r for r in ROWS.values() if url in r['projects']]
        projects.extend([f"## {model} · {p['city']}", f"[{p['city']}]({url}) · {p['detail'][lang]}",
                         ' · '.join(map(link, group)) or '—'])
    yield 'projects', projects
    for slug, r in ROWS.items():
        doc = ['# ' + r['title'][lang], nav(slug), ' · '.join([home, make_link(r['make']), materials, offline]),
               f"**{scope(r)}** · {t(r['category'])} · `{r['id']}`",
               ' · '.join(f"[{t('link')} · {l.upper()}]({r['sources'][l]})"
                          for l in sorted(r['sources'], key=lambda l: l != lang))]
        if len(r['sources']) == 1:
            doc.append(t('region'))
        doc.extend(['## ' + t('finish'), '**' + t(r['material']) + '**'])
        if r['material_note']:
            doc.append(t(r['material_note']))
        doc.extend(['## ' + t('range'), scope(r), *map(t, r['fit']), '## ' + t('how'), t(r['mount']),
                    '**' + t('check') + '**', '\n'.join('- ' + t(k) for k in r['checks'])])
        if r['compare']:
            doc.extend(['## ' + t('otherParts'), compare([r] + [ROWS[k] for k in r['compare']])])
        if r['kits']:
            doc.extend(['## ' + t('kit'), ' · '.join(
                f'[{CARS[k]}](../../body-kits/{lang}/{k}.md)' for k in r['kits'])])
        doc.extend(['## ' + t('where'), t('about' if r['projects'] else 'skip')])
        for url in r['projects']:
            p = REPORTS[url]
            doc.append(f"[{p['city']}]({url}) · {p['detail'][lang]}")
        doc.extend([archive, '> ' + t('rule')])
        yield slug, doc

def output():
    yield 'parts/README.md', '# Renegade Design · 391\n\n' + ' · '.join(
        f"[{TERMS['book'][l]}]({l}/README.md)" for l in LANG) + '\n'
    for l in LANG:
        for name, pieces in edition(l):
            yield f'parts/{l}/{name}.md', '\n\n'.join(pieces) + '\n'
    payload = json.dumps(dict(**BOOK, reports=REPORTS), ensure_ascii=False, separators=(',', ':'))
    assert '<' not in payload
    yield 'parts.html', read('tools/parts-reader.html').replace('@@DATA@@', payload)

def check():
    catalog = {r['id']: r for r in load('catalog') if r['kind'] == 'part'}
    rows = list(ROWS.values())
    assert len(ROWS) == len(BOOK['items']) == len(catalog) == 391
    assert {r['id'] for r in rows} == set(catalog)
    assert len(MAKES) == 13 and len(REPORTS) == 53
    assert all(set(v) == set(LANG) and all(v.values()) for v in TERMS.values())
    assert Counter(len(r['sources']) for r in rows) == {3:389, 1:2}
    assert len({url for r in rows for url in r['sources'].values()}) == 1169
    assert sum(r['material'] == 'carbon' for r in rows) == 218
    assert sum(bool(r['projects']) for r in rows) == 118
    assert len({url for r in rows for url in r['projects']}) == 38
    for r in rows:
        c = catalog[r['id']]
        assert r['sources'] == {c['locale']:c['source'], **c['alternates']}
        assert (r['material'] == 'carbon') == (c.get('finish_label') == 'Visible carbon')
        assert r['make'] == c['make'] and r['category'] == c['source'].split('/')[-3]
        assert set(r['title']) == set(LANG) and all(r['title'].values())
        assert r['checks'] and r['vehicle'] and re.fullmatch('[a-z0-9-]+',r['slug'])
        assert set(r['kits']) <= CARS.keys()
        assert r['slug'] not in r['compare'] and all(ROWS[k]['make'] == r['make'] for k in r['compare'])
        for url in r['projects']:
            kit = REPORTS[url]['programme']
            assert kit in r['kits'] or (kit is None and 'mercedes-gle-w167' in r['kits'])
    files = dict(output())
    assert len(files) == 2 + 3 * (391 + 13 + 3)
    assert {str(p.relative_to(ROOT)) for p in (ROOT / 'parts').rglob('*.md')} == set(files) - {'parts.html'}
    for path, content in files.items():
        assert content == read(path), path
    print('PASS | 391 individual parts | 1173 sheets | 1169 source pages | 38 reports by type | offline comparison')

if __name__ == '__main__':
    for name, contents in output():
        out = ROOT / name
        out.parent.mkdir(exist_ok=True, parents=True)
        out.write_text(contents, encoding='utf-8')
    check()
