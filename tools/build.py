"""Rebuild index.html from the catalogue and guide Markdown with Python 3."""
from pathlib import Path
import json,re,html
ROOT=Path(__file__).resolve().parents[1]
def read(path):
    return (ROOT/path).read_text(encoding="utf-8")
def render(path):
    def link(m):
        label,url=m.groups()
        if url.startswith('https://'):
            return '<a target="_blank" rel="noopener" href="'+url+'">'+label+' ↗</a>'
        if url.startswith('../catalog/'):
            return '<a href="#filter-'+url.split('/')[-1][:-3]+'">'+label+'</a>'
        if url.endswith('.md'):
            return '<a href="#guide-'+url[:-3]+'">'+label+'</a>'
        return '<a href="#rim">'+label+'</a>'
    chunks=read(path).split('\n\n')[2:-1]
    result=''
    for chunk in chunks:
        s=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,html.escape(chunk))
        if s.startswith('## '):
            result+='<h3>'+s[3:]+'</h3>'
        elif s.startswith('|'):
            rows=s.splitlines()
            result+='<table>'
            for row in rows[:1]+rows[2:]:
                result+='<tr>'+''.join('<td>'+cell.strip()+'</td>' for cell in row.strip('|').split('|'))+'</tr>'
            result+='</table>'
        elif s.startswith('    '):
            result+='<pre>'+s+'</pre>'
        elif s.startswith('- '):
            result+='<ul>'+''.join('<li>'+row[2:]+'</li>' for row in s.splitlines())+'</ul>'
        else:
            result+='<p>'+s+'</p>'
    return result
def build():
    data={name:json.loads(read('data/'+name+'.json')) for name in ['catalog','builds','guides']}
    for g in data['guides']:
        g['html']=render('guides/'+g['slug']+'.md')
    return read('tools/template.html').replace('%%SNAPSHOT%%',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
if __name__=='__main__':
    (ROOT/'index.html').write_text(build(),encoding='utf-8')
