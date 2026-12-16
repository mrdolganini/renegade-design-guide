"""Generate multilingual kit sheets and the standalone comparison. No network."""
from pathlib import Path
from collections import Counter
import json

ROOT = Path(__file__).resolve().parents[1]
def read(name):
    return (ROOT/name).read_text(encoding='utf-8')

BOOK=json.loads(read('data/body-kits.json'))
CARS={v['slug']:v for v in BOOK['programmes']}
REPORTS=BOOK['projects']
LANGS=['en','de','ru']
NAMES=['English','Deutsch','Русский']
DATE=BOOK['reviewed']
LABELS={
 'title':['Body kit reference','Handbuch für Bodykits','Справочник по обвесам'],
 'source':['RNG listing','RNG-Katalog','Карточка RNG'],
 'selector':['Package selector','Paketkonfigurator','Конфигуратор пакетов'],
 'parts_table':['Parts table','Teiletabelle','Таблица деталей'],
 'description':['Package description','Paketbeschreibung','Описание комплектов'],
 'archive':['Project reports','Projektberichte','Отчёты о проектах'],
 'model':['Programme','Programm','Программа'],
 'options':['Options','Optionen','Опции'],
 'items':['Listed components','Aufgeführte Teile','Перечисленные детали'],
 'add':['In addition to','Zusätzlich zu','В дополнение к'],
 'group':['Package','Paket','Пакет'],
 'total':['Count','Anzahl','Позиций'],
 'extra':['Additional lines grouped by RNG','Weitere zusammengefasste Positionen','Ещё позиций без расшифровки'],
 'inventory':['Full catalogue for this model','Gesamtliste für dieses Modell','Общий перечень для модели'],
 'material':['Materials and finishes','Materialien und Oberflächen','Материалы и отделка'],
 'install':['Installation','Montage','Установка'],
 'compare':['Compare','Vergleichen','Сравнить'],
 'project':['Report','Bericht','Отчёт'],
 'detail':['Documented example','Belegtes Beispiel','Что подтверждено'],
 'study':['Technical study','Technische Studie','Техническое исследование'],
 'intro':['Compare base packages and additions. Counts refer to catalogue lines. A dash means the source gives no separate count.','Grundpakete und Ergänzungen vergleichen. Gezählt werden Katalogpositionen. Ein Strich bedeutet, dass eine gesonderte Anzahl fehlt.','Сравните базовые комплекты и дополнения. Считаем строки каталога. Прочерк означает, что отдельное число позиций не указано.'],
 'limits':['Confirm the exact bumper, trim, finish and installation scope with RNG. A project illustrates one vehicle and does not establish a package tier.','Stoßfänger, Ausstattung, Oberfläche und Montageumfang mit RNG klären. Ein Projekt belegt ein einzelnes Fahrzeug und keine Paketstufe.','Согласуйте с RNG версию бампера, комплектацию, отделку и объём установки. По отдельному проекту нельзя определить уровень пакета.'],
 'scope':['The selector groups some items or describes only the base set. Confirm the order line by line before treating any additional item as included.','Der Konfigurator fasst Positionen zusammen oder beschreibt nur das Grundpaket. Zusätzliche Teile einzeln bestätigen lassen.','Конфигуратор объединяет часть позиций или раскрывает только базовый пакет. Согласуйте дополнительные детали по отдельности.'],
 'none':['No matching example assigned in the 53 reviewed reports.','Kein zugeordnetes Beispiel in den 53 geprüften Berichten.','В 53 проверенных отчётах нет однозначно привязанного примера.'],
 'note':['For table-only entries, named options do not define higher packages. Material choices vary by component.','Bei reinen Tabelleneinträgen ergeben Optionen kein festes höheres Paket. Das Material hängt vom Bauteil ab.','В карточках с таблицей опций не определяем по ним старшие пакеты. Выбор материала зависит от детали.'],
 'guide':['Choose a model to see every named part and the original source.','Modell wählen, um Teile und Originalquelle zu sehen.','Откройте модель, чтобы увидеть перечень деталей и первоисточник.']
}
def nav(l,slug):
    names=[n if l==code else f'[{n}](../{code}/{slug}.md)' for code,n in zip(LANGS,NAMES)]
    return ' · '.join(['[Renegade Design](../../README.md)',*names,DATE])

def table(header, rows):
    return '\n'.join('| '+' | '.join(row)+' |' for row in [header,['---']*len(header),*rows])

def names(v,l):
    return {g['name']:str(g['count'] or '—') for g in v['editions'][l]['groups']}

def sheets(l):
    def t(k):
        return LABELS[k][LANGS.index(l)] if k in LABELS else k
    def line(v):
        counts=names(v,l)
        return [f"[{v['vehicle']}]({v['slug']}.md)"]+[counts.get(k,'—') for k in ('Essential','Signature','Ultimate')]
    def report(rows,full=False):
        data=[]
        for r in rows:
            slug=r['programme']
            model=f"[{CARS[slug]['vehicle']}]({slug}.md)" if slug else 'Mercedes-Benz GLE V167'
            data.append(([model] if full else [])+[f"[{r['city']}]({r['source']})",r['detail'][l]])
        return table(([t('model')] if full else [])+[t('project'),t('detail')],data)
    archive=f"[53 · {t('archive')}](projects.md)"
    home=f"[{t('title')}](README.md)"
    columns=[t('model'),'Essential','Signature','Ultimate']
    intro=['# Renegade Design · '+t('title'),nav(l,'README'),archive+' · [JSON](../../data/body-kits.json)',t('guide')+' '+t('intro'),t('note')]
    for make in sorted({v['make'] for v in CARS.values()}):
        intro.extend(['## '+make,table(columns,[line(v) for v in CARS.values() if v['make']==make])])
    yield 'README',intro
    ordered=sorted(REPORTS,key=lambda r:(r['programme'] or 'mercedes-gle',r['city']))
    yield 'projects',['# Renegade Design · '+t('archive'),nav(l,'projects'),home,t('limits'),report(ordered,True)]
    for k,v in CARS.items():
        e=v['editions'][l]
        src=' · '.join(f"[{n}]({v['editions'][code]['source']})" for code,n in zip(LANGS,NAMES))
        info=[f"# {v['vehicle']} · {t('title')}",nav(l,k),home+' · '+archive,e['check']]
        if 'alert' in e:
            info.append('**'+e['alert']+'**')
        info.extend(['## '+t(e['basis']),f"[{t('source')}]({e['source']}) · "+src])
        rows=[]
        for g in e['groups']:
            items=' · '.join(g['listed'])
            if g['includes']:
                items=f"**{t('add')} {g['includes']}** — "+items
            if g['unnamed']:
                items+=f" · *{t('extra')} — {g['unnamed']}*"
            rows.append([t(g['name']),str(g['count'] or '—'),items])
        info.extend([table([t('group'),t('total'),t('items')],rows),t('intro')])
        if e['basis']=='parts_table':
            info.append(t('note'))
        if e['catalogue_list']:
            info.extend(['### '+t('inventory'),t('scope'),'\n'.join('- '+item for item in e['catalogue_list'])])
        info.extend(['## '+t('material'),e['materials'],'## '+t('install'),e['installation'],t('limits')])
        info.append('## '+t('archive'))
        matches=[r for r in ordered if r['programme']==k]
        info.append(report(matches) if matches else t('none'))
        info.extend(['## '+t('compare'),table(columns,[line(v),line(CARS[v['compare']])])])
        if v.get('study'):
            info.append(f"[{t('study')}](../../library/{l}/{v['study']}.md)")
        yield k,info

def render():
    for l in LANGS:
        for name,blocks in sheets(l):
            yield ROOT/'body-kits'/l/(name+'.md'),'\n\n'.join(blocks)+'\n'
    payload=json.dumps([BOOK,LABELS],ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
    yield ROOT/'body-kits.html',read('tools/body-reader.html').replace('/*DATA*/',payload)

def validate():
    catalogue={x['id']:x for x in json.loads(read('data/catalog.json')) if x['kind']=='kit'}
    assert set(catalogue)=={v['id'] for v in CARS.values()}
    assert len(BOOK['programmes'])==len(CARS)==53
    assert len({v['make'] for v in CARS.values()})==16
    assert len(REPORTS)==len({r['source'] for r in REPORTS})==53
    assert {r['source'] for r in REPORTS}=={p['source'] for p in json.loads(read('data/builds.json'))}
    for r in REPORTS:
        assert r['programme'] in CARS or r['city']=='Berlin'
        assert set(r['detail'])==set(LANGS)
    for k,v in CARS.items():
        row=catalogue[v['id']]
        assert v['compare'] in CARS and v['compare']!=k
        assert set(v['editions'])==set(LANGS)
        for l,e in v['editions'].items():
            assert e['source']==dict(en=row['source'],**row['alternates'])[l]
            assert e['groups'][0]['name']=='Essential'
            assert e['materials'] and e['installation'] and e['check']
            if e['catalogue_list']:
                assert len(e['catalogue_list'])==e['total']
            previous=None
            for g in e['groups']:
                assert g['listed'] and all(g['listed'])
                n=len(g['listed'])+g['unnamed']
                if g['includes']:
                    assert previous['name']==g['includes']
                    n+=previous['count']
                if k in ('jeep-wk2','dodge-durango') and g['name']=='Ultimate':
                    assert 'R22' in g['listed'][-1]
                    n-=1
                if g['count'] is None:
                    assert k=='mercedes-w223-fl' and g['name']=='Ultimate'
                else:
                    assert g['count']==n,(k,l,g)
                previous=g
            if e['basis']=='parts_table':
                assert sum(g['count'] for g in e['groups'])==e['total']
            if k!='tesla-cybertruck':
                assert names(v,l)==names(v,'en')
    assert Counter(v['editions']['en']['basis'] for v in CARS.values())==dict(selector=39,parts_table=13,description=1)
    assert sum(int(names(v,'en')['Essential']) for v in CARS.values())==192
    assert names(CARS['tesla-cybertruck'],'ru')=={'Essential':'3'}
    assert names(CARS['toyota-lc300'],'en')==dict(Essential='4',Signature='5',Ultimate='6')
    assert 'Signature' not in names(CARS['audi-rs7-4k'],'en')

def check():
    validate()
    for path,text in render():
        assert path.read_text(encoding='utf-8')==text, path
    print('PASS | 53 body kit programmes × 3 languages | 53 reports | 192 base lines | offline reader')

if __name__=='__main__':
    validate()
    for path,text in render():
        path.parent.mkdir(parents=True,exist_ok=True)
        path.write_text(text,encoding='utf-8')
