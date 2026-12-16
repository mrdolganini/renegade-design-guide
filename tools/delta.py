"""List new or missing URLs. Read official sitemaps only when requested."""
import argparse
import json
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from compare import DATA, ROOT

MAPS={'en':'https://rng-t.com/sitemap_en.xml',
      'de':'https://rng-t.com/sitemap_de.xml',
      'ru':'https://rng-t.ru/sitemap_ru.xml'}

def inventory(lang,xml):
    root=ET.fromstring(xml)
    current=set()
    for entry in root.findall('{*}url'):
        u=entry.findtext('{*}loc','').strip()
        info=urllib.parse.urlparse(u)
        if info.scheme!='https' or info.netloc!=urllib.parse.urlparse(MAPS[lang]).netloc:
            raise ValueError('Unexpected URL in sitemap')
        parts=info.path.strip('/').split('/')
        if lang=='de':
            if parts[0]!='de':
                continue
            parts=parts[1:]
        if len(parts)<2:
            continue
        if parts[0] in ('accesories','body_kit','forged-wheels','wheels') or (lang=='en' and parts[0]=='our-clients'):
            current.add(u)
    if not current:
        raise ValueError('No matching URLs, check sitemap format before proceeding')
    expected={d['source'] if lang==d['locale'] else d['alternates'].get(lang) for d in DATA}
    expected.discard(None)
    if lang=='en':
        expected.update(x['source'] for x in json.loads((ROOT/'data/builds.json').read_text(encoding='utf-8')))
    return dict(count=len(current),added=sorted(current-expected),missing=sorted(expected-current))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    source=parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--live',action='store_true',help='GET three official sitemaps')
    source.add_argument('--folder',type=Path,help='Read local en.xml, de.xml, ru.xml')
    args=parser.parse_args()
    report={}
    for lang,url in MAPS.items():
        if args.live:
            with urllib.request.urlopen(url,timeout=30) as reply:
                xml=reply.read(8_000_000)
        else:
            xml=(args.folder/(lang+'.xml')).read_bytes()
        report[lang]=inventory(lang,xml)
    print(json.dumps(report,indent=2,ensure_ascii=False))
    return 2 if any(d['added'] or d['missing'] for d in report.values()) else 0
if __name__=='__main__':
    sys.exit(main())
