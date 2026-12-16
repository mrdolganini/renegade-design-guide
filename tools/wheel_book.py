"""Generate and validate the three wheel reference editions. Python 3.9+, offline."""
import json
import re
from pathlib import Path
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
LANGS = ('en', 'de', 'ru')
LANG_NAMES = ('English','Deutsch','Русский')
BOOK = json.loads((ROOT/'data/wheel-reference.json').read_text(encoding='utf-8'))
CARS = {r['slug']:r for r in BOOK['programmes']}
REPORTS = BOOK['projects']
DATE = BOOK['reviewed']
LABELS = {
    'base': ('Base','Basis','Базовая версия'),
    'winter': ('Winter','Winter','Зима'),
    'market': ('Selected markets','Einzelne Märkte','Отдельные рынки'),
    'nontrack': ('Excludes ceramic Track Package','Ohne Keramikbremse des Track Package','Кроме керамики Track Package'),
    'terrain': ('GR Sport and off-road versions','GR Sport und Geländeversionen','GR Sport и внедорожные версии'),
    'fitted': ('Forged wheels fitted','Schmiedefelgen montiert','Кованые диски установлены'),
    'planned': ('Change planned','Wechsel geplant','Замена запланирована'),
    'stock': ('Factory wheels retained','Serienräder beibehalten','Сохранены штатные диски'),
    'other': ('Other wheel brand','Andere Felgenmarke','Другой бренд дисков'),
    'option': ('Optional item','Als Option erwähnt','Упомянуты как опция'),
    'family': ('WK2 only, trim unknown','Nur WK2, Variante offen','Указан WK2, версия неизвестна'),
    'body': ('Bodywork documented, wheels unconfirmed','Karosserie belegt, Felgen offen','Описан кузов, диски не подтверждены'),
    'unspecified': ('Wheel type unconfirmed','Felgentyp offen','Тип дисков не подтверждён'),
    'wide': ('Arch extensions','Radlaufverbreiterungen','Расширители арок'),
    'spacer25': ('25 mm spacers at the time','Damals 25 mm Distanzscheiben','На дату отчёта проставки 25 мм'),
    'stockspacers': ('Stock wheels with spacers at the time','Damals Serienräder mit Distanzscheiben','На дату отчёта штатные диски с проставками'),
    'satin': ('Satin black, personalised caps','Satinschwarz, personalisierte Deckel','Чёрный сатин, именные колпачки'),
    'production': ('In production at the time','Damals in Fertigung','На дату отчёта в производстве'),
    'prague': ('Satin Black, no spacers required for this set','Satin Black, hier ohne Distanzscheiben','Satin Black, для этого комплекта без проставок'),
    'future': ('Forged set discussed','Schmiedesatz besprochen','Обсуждался кованый комплект'),
    'duo': ('Two-tone','Zweifarbig','Двухцветные'),
    'title': ('Forged wheel reference','Handbuch für Schmiedefelgen','Справочник по кованым дискам'),
    'archive': ('Project evidence','Projektberichte','Отчёты о проектах'),
    'project': ('Project','Projekt','Проект'),
    'vehicle': ('Vehicle','Fahrzeug','Модель'),
    'record': ('What the report confirms','Im Bericht belegt','Что указано в отчёте'),
    'front': ('Front','Vorne','Спереди'),
    'rear': ('Rear','Hinten','Сзади'),
    'factory': ('Factory references reported by RNG','Serienangaben laut RNG','Штатные размеры по данным RNG'),
    'bore': ('Centre bore, mm','Mittenloch, mm','ЦО, мм'),
    'sizes': ('RNG diameter range','RNG-Durchmesser','Диаметры RNG'),
    'form': ('Enquiry form only','Nur Anfrageformular','Только форма заявки'),
    'source': ('Manufacturer listing','Herstellerseite','Карточка производителя'),
    'compare': ('Compare','Vergleichen','Сравнить'),
    'study': ('Technical study','Technische Studie','Техническое исследование'),
    'variant': ('Version / size','Variante / Größe','Версия / размер'),
    'no_data': ('No factory rows verified here. Request both axle specifications.','Keine bestätigten Serienzeilen. Maße für beide Achsen anfordern.','Штатные параметры не подтверждены. Запросите размеры обеих осей.'),
    'banner': ('The English banner also advertises 21–24″. The range shown here comes from the model-specific table. Confirm your choice with RNG.','Das englische Banner nennt auch 21–24″. Hier gilt die Angabe aus der Modelltabelle. Auswahl bei RNG bestätigen lassen.','Баннер английской страницы также показывает 21–24″. Здесь указан диапазон из таблицы конкретной модели. Уточните выбранный диаметр у RNG.'),
    'method': ('Diameters come from the model table. An asterisk marks enquiry choices only. Factory rows describe selected configurations. A dash means the value is unconfirmed in this reference.','Durchmesser stammen aus der Modelltabelle. Ein Stern kennzeichnet die reine Formularauswahl. Die Serienzeilen zeigen ausgewählte Varianten. Ein Strich steht für einen offenen Wert.','Диаметры взяты из таблиц конкретных моделей. Звёздочка означает только выбор в форме заявки. Приведены отдельные штатные варианты. Прочерк означает, что значение в справочнике не подтверждено.'),
    'limit': ('Confirm the year, version, brakes, arch extensions, axle loads and tyres with RNG. Request a written front and rear specification before ordering.','Baujahr, Version, Bremsanlage, Radlaufverbreiterungen, Achslasten und Reifen mit RNG klären. Vor Bestellung Maße je Achse schriftlich anfordern.','Сверьте с RNG год, версию, тормоза, расширители арок, осевые нагрузки и шины. Перед заказом запросите письменную спецификацию для передней и задней оси.'),
    'evidence': ('Figures describe the report date. A diameter can be planned. A forged wheel mention alone leaves its supplier open.','Stand zum Berichtstermin. Ein Durchmesser kann geplant sein. Die Bezeichnung Schmiedefelge allein lässt den Hersteller offen.','Состояние на дату отчёта. Диаметр может относиться к планам. Упоминание кованых дисков само по себе не подтверждает производителя.'),
    'missing': ('No wheel installation assigned to this variant in the reviewed reports.','In den geprüften Berichten ist dieser Variante kein Radeinbau zugeordnet.','В проверенных отчётах установка дисков на эту версию не подтверждена.'),
    'terms': ('PCD is the bolt pattern. ET is offset in mm. Each row is independent. A missing value stays open.','PCD bezeichnet den Lochkreis, ET die Einpresstiefe in mm. Jede Zeile einzeln lesen. Fehlende Werte bleiben offen.','PCD — разболтовка, ET — вылет в мм. Каждую строку рассматривайте отдельно. Пропущенные значения требуют уточнения.'),
}
def local(key,lang):
    return LABELS[key][LANGS.index(lang)] if key in LABELS else key

def table(header, rows):
    return '\n'.join('| '+' | '.join(cells)+' |' for cells in [header,['---']*len(header),*rows])

def nav(lang,slug):
    names=[n if lang==l else f'[{n}](../{l}/{slug}.md)' for l,n in zip(LANGS,LANG_NAMES)]
    return ' · '.join(['[Renegade Design](../../README.md)',*names,DATE])

def fmt(n):
    return f'{n:g}' if n is not None else '—'

def axle(z):
    if not z:
        return '—'
    fields=[]
    if z['width_in'] is not None:
        fields.append(f"{fmt(z['width_in'])}J×{z['diameter_in']}")
    if z['offset_mm'] is not None:
        fields.append('ET'+fmt(z['offset_mm']))
    if z['tyre']:
        fields.append(z['tyre'])
    return ' · '.join(fields)

def refrow(r,l):
    link=f"[{r['vehicle']}]({r['slug']}.md)"
    return [link, diameter(r), r['pcd'] or '—',fmt(r['bore_mm'])]

def diameter(r):
    a=r['diameters_in']
    return f'{a[0]}–{a[-1]}″'+('*' if r['source_section']=='enquiry' else '')

def evidence(items,l,full=False):
    tr=lambda key:local(key,l)
    rows=[]
    for p in items:
        key=p['programme']
        title=f"[{CARS[key]['vehicle']}]({key}.md)" if key else 'Jeep Grand Cherokee WK2'
        facts=[tr(p['wheel_status']),tr(p['detail'])]
        rows.append(([title] if full else [])+[f"[{p['city']}]({p['source']})",fmt(p['diameter_in']), ' · '.join(filter(None,facts))])
    return table(([tr('vehicle')] if full else [])+[tr('project'),'Ø ″',tr('record')],rows)

def cards(l):
    tr=lambda key:local(key,l)
    header=[tr('vehicle'),'RNG Ø','PCD',tr('bore')]
    index=[f"# Renegade Design · {tr('title')}",nav(l,'README'),
           f"[53 · {tr('archive')}]({ARCHIVE}.md) · [JSON](../../data/wheel-reference.json)",
           tr('method'),tr('terms'),tr('limit')]
    for make in sorted({v['make'] for v in CARS.values()}):
        group=[refrow(v,l) for v in CARS.values() if v['make']==make]
        index.extend(['## '+make,table(header,group)])
    yield 'README','\n\n'.join(index)
    archive=[f"# {tr('archive')} · Renegade Design",nav(l,ARCHIVE),f"[{tr('title')}](README.md)",tr('evidence')]
    for status in ('fitted','other','planned','stock','option','unspecified','family','body'):
        items=[p for p in REPORTS if p['wheel_status']==status]
        archive.extend([f"## {tr(status)} · {len(items)}", evidence(items,l,True)])
    yield ARCHIVE,'\n\n'.join(archive)
    for k,r in CARS.items():
        other=CARS[r['other']]
        paragraphs=[f"# {r['vehicle']} · {tr('title')}",nav(l,k),
            f"[{tr('title')}](README.md) · [{tr('source')}]({r['links'][l]})",
            r['note'][l], '## Renegade Design',
            table([tr('form' if r['source_section']=='enquiry' else 'sizes'),'PCD',tr('bore')],[refrow(r,l)[1:]])]
        if r['banner_difference']:
            paragraphs.append(tr('banner')+f" [EN]({r['links']['en']})")
        paragraphs.append('## '+tr('factory'))
        rows=[]
        for item in r['factory']:
            f,b=item['front'],item['rear']
            dims=list(dict.fromkeys(str(a['diameter_in'])+'″' for a in (f,b) if a))
            label=' · '.join(filter(None,[' / '.join(dims),tr(item['variant'])]))
            rows.append([label,axle(f),axle(b)])
        if rows:
            paragraphs.extend([table([tr('variant'),tr('front'),tr('rear')],rows),tr('terms')])
        else:
            paragraphs.append(tr('no_data'))
        paragraphs.append(tr('limit'))
        projects=[p for p in REPORTS if p['programme']==k]
        paragraphs.append('## '+tr('archive'))
        if projects:
            paragraphs.extend([tr('evidence'),evidence(projects,l)])
        else:
            paragraphs.append(tr('missing'))
        links=[f"[{tr('archive')}]({ARCHIVE}.md)",f"[{tr('compare')} · {other['vehicle']}]({other['slug']}.md)"]
        if 'study' in r:
            links.insert(0,f"[{tr('study')}](../../library/{l}/{r['study']}.md)")
        paragraphs.append(' · '.join(links))
        yield k,'\n\n'.join(paragraphs)

ARCHIVE='projects'
def render():
    for l in LANGS:
        for name,text in cards(l):
            yield ROOT/'wheels'/l/(name+'.md'), text+'\n'
    template=(ROOT/'tools/wheel-reader.html').read_text(encoding='utf-8')
    data=json.dumps([BOOK,LABELS],ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    yield ROOT/'wheel-reference.html',template.replace('/*DATA*/',data)

def validate():
    catalogue={x['id']:x for x in json.loads((ROOT/'data/catalog.json').read_text()) if x['kind']=='wheel-application'}
    assert len(BOOK['programmes'])==len(CARS)==len(catalogue)==80
    assert {r['id'] for r in CARS.values()}==set(catalogue)
    sources={x['source'] for x in json.loads((ROOT/'data/builds.json').read_text())}
    assert {x['source'] for x in REPORTS}==sources and len(sources)==len(REPORTS)==53
    assert Counter(p['wheel_status'] for p in REPORTS)==dict(fitted=22,body=19,planned=4,stock=3,other=2,option=1,unspecified=1,family=1)
    for p in REPORTS:
        assert p['programme'] in CARS or p['wheel_status']=='family'
    for k,r in CARS.items():
        listing=catalogue[r['id']]
        assert r['links']==dict(en=listing['source'],**listing['alternates'])
        assert set(r['note'])==set(LANGS) and r['other'] in CARS and r['other']!=k
        assert bool(r['factory'])==(r['source_section']=='fitment')
        if not r['factory']:
            assert r['make']=='Land Rover' and r['pcd'] is None and r['bore_mm'] is None
        for line in r['factory']:
            assert line['front'] or line['rear']
            for side in ('front','rear'):
                a=line[side]
                if a and a['tyre']:
                    assert re.fullmatch(r'(LT)?\d+/\d+ R'+str(a['diameter_in']),a['tyre'])
    assert sum(len(r['factory']) for r in CARS.values())==219
    assert sum(bool(r['pcd']) for r in CARS.values())==74
    assert sum(bool(r['bore_mm']) for r in CARS.values())==62
    assert sum(bool(r['banner_difference']) for r in CARS.values())==20
    assert CARS['bmw-m4-g82']['vehicle'].startswith('BMW M4')
    assert CARS['bmw-xm']['factory'][1]['front']['width_in'] is None
    assert CARS['zeekr-8x']['pcd'] is None
    assert CARS['tesla-cybertruck']['diameters_in'][-1]==24
    assert any(p['city']=='Seoul' and p['diameter_in']==26 for p in REPORTS)

def check():
    validate()
    for path,text in render():
        assert path.read_text(encoding='utf-8')==text, path
    print('PASS | 80 wheel programmes × 3 languages | 219 factory rows | 53 reports | offline comparison')

if __name__=='__main__':
    validate()
    for path,text in render():
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(text,encoding='utf-8')
