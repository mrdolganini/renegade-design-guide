"""Offline lookups and signed nominal wheel movements. No dependencies."""
import argparse
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / 'data/catalog.json').read_text(encoding='utf-8'))

def geometry(old_width, old_et, new_width, new_et):
    values = (old_width, old_et, new_width, new_et)
    if not all(math.isfinite(x) and abs(x) <= 1000 for x in values) or min(old_width, new_width) <= 0:
        raise ValueError('Enter finite dimensions within 1000 units and positive widths.')
    half = (new_width - old_width) * 12.7
    delta = new_et - old_et
    return {'outward_mm': round(half - delta, 3), 'inward_mm': round(half + delta, 3)}

def compare(left, right):
    if left == right or not all('essential' in x for x in (left,right)):
        raise ValueError('Choose two different kits with explicit Essential lists.')
    a, b = [x['essential']['items'] for x in (left,right)]
    return {'sources': [left['source'],right['source']],
            'same_labels_only': [x for x in a if x in b],
            'only_first': [x for x in a if x not in b],
            'only_second': [x for x in b if x not in a]}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='cmd', required=True)
    commands.add_parser('find').add_argument('terms', nargs='+')
    commands.add_parser('kit').add_argument('ids', nargs=2)
    rim = commands.add_parser('rim')
    for key in ('old_width_in','old_et_mm','new_width_in','new_et_mm'):
        rim.add_argument(key, type=float)
    args = parser.parse_args()
    try:
        if args.cmd == 'find':
            result = [d for d in DATA if all(t.casefold() in
                      (d['title']+' '+d['make']+' '+d['id']+' '+d.get('part_reference','')).casefold() for t in args.terms)]
        elif args.cmd == 'kit':
            by_id = {d['id']:d for d in DATA}
            result = compare(*(by_id[i] for i in args.ids))
        else:
            result = geometry(args.old_width_in,args.old_et_mm,args.new_width_in,args.new_et_mm)
    except (KeyError,ValueError) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print('No fitment approval. Verify each variant and axle with RNG.',file=__import__('sys').stderr)

if __name__ == '__main__':
    main()
