"""Cross-check the four fieldbook editions against the build directory."""
from pathlib import Path
import json
from collections import Counter
root=Path(__file__).resolve().parents[1]
folder=root/'fieldbook'
rows=json.loads((folder/'records.json').read_text())
sources={r['source']for r in json.loads((root/'data/builds.json').read_text())}
ids={r['project_id']for r in rows}
assert len(rows)==len(set(r['record_id']for r in rows))==40 and len(ids)==10
for lang in ['ar','en','de','ru']:
    article=(folder/(lang+'.md')).read_text()
    if lang=='ar':assert article.count('dir="rtl"')==30
    edition=[r for r in rows if r['language']==lang]
    assert set(r['project_id']for r in edition)==ids
    for r in edition:
        assert r['report_url'] in sources and r['report_url'] in article
        assert r['compare_with'] in ids and r['compare_with']!=r['project_id']
        assert all(r[k] in article for k in ('question','answer','ask_before_ordering'))
        assert (folder/'photos'/(r['project_id']+'.jpg')).stat().st_size>10000
    assert Counter(r['wheel_status']for r in edition)==dict(fitted=5,planned=2,optional=1,undocumented=2)
    assert sum(r['mentioned_diameter_in'] is not None for r in edition)==5
    assert sum(r['wheel_status']=='fitted' and r['mentioned_diameter_in'] is not None for r in edition)==3
print('PASS | 10 builds, 40 linked cases, 10 photos, 4 languages, 30 RTL blocks')
