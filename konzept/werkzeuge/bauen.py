from pathlib import Path
import subprocess as sp, json, os, re, html
here=Path(__file__).resolve().parent
os.chdir(here.parent)
sources=json.loads(Path('quellen.json').read_text())
def convert(s):
    return sp.run(['pandoc','-f','markdown-simple_tables-multiline_tables-smart','-t','html5','--wrap=none'],input=s,text=True,capture_output=True,check=True).stdout
pages=[]
for name in ['Konzept','Phase-0','Entwicklungsplan']:
    md=Path(name+'.md').read_text().split('\n[Q')[0]
    for part in re.split('^# ',md,flags=re.M)[1:]:
        title,body=part.strip().split('\n',1)
        body=re.sub(r'\[Q(\d+)\]',lambda m:'<a class="ref" href="'+html.escape(sources[int(m[1])-1]['url'])+'">Q'+m[1]+'</a>',body)
        pages.append((title,convert(body)))
assert len(pages)==40 and len(sources)==48
for idx,name in enumerate(['Programme und Arbeitsmarkt','Rechenmodelle und Lebenslagen','Betreuung und Wohlbefinden','Wirkungsstudien und Methoden','Recherche und Reformstudien','Modelle und Evaluation']):
    body=''
    for num,o in enumerate(sources[8*idx:8*(idx+1)],8*idx+1):
        body+=f'<article><b>Q{num:02}</b><div><a href="{html.escape(o["url"])}">{html.escape(o["name"])}</a><br>{html.escape(o["note"])}</div></article>'
    pages.append((name,body))
links=''
content=''
for n,(title,body) in enumerate(pages,1):
    label=('Überblick' if n<5 else 'Rechenproben' if n<7 else 'Soziale Wirkungen' if n<11 else 'Forschungsdesign' if n<19 else 'Phase 0' if n<31 else 'Entwicklungsplan' if n<41 else 'Quellen')
    if n in [1,5,7,11,19,31,41]:links+=f'<strong>{label}</strong>'
    links+=f'<a href="#s{n}"><span>{n:02}</span>{title}</a>'
    if n in [5,6]:body+='<div class="experiment" id="e'+str(n)+'"></div>'
    content+=f'<section id="s{n}" class="p{n}"><header><b>Deutschland durchgerechnet</b><span>{label} / {n:02}</span></header><div class="body"><h1>{title}</h1>{body}</div><footer><span>Forschungskonzept · Arbeitsfassung 0.2</span><span>{n:02} / {len(pages)}</span></footer></section>\n'
out='''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Deutschland durchgerechnet · Konzept und Entwicklungsplan</title><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' rx='8' fill='%23102e36'/%3E%3Cpath fill='%238bd9bd' d='M6 20h7v12H6zM17 7h7v25h-7z'/%3E%3Cpath fill='%23ffb16b' d='M28 13h6v19h-6z'/%3E%3C/svg%3E"><style>'''+(here/'stil.css').read_text()+'''</style></head>
<body><nav><details><summary>Kapitel auswählen</summary><div><a href="../index.html">← Zur Startseite</a><a href="../demo.html">Zur Wahldemo</a>'''+links+'''</div></details><button onclick="window.print()">Drucken</button></nav><main>'''+content+'''</main><script>'''+(here/'beispiele.js').read_text()+'''</script></body></html>'''
Path('Deutschland-durchgerechnet.html').write_text(out)

