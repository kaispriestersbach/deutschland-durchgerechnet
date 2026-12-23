from pathlib import Path
import subprocess as sp, json, os, re, html
here=Path(__file__).resolve().parent
os.chdir(here.parent)
sources=json.loads(Path('quellen.json').read_text())
def convert(s):
    return sp.run(['pandoc','-f','markdown-simple_tables-multiline_tables-smart','-t','html5','--wrap=none'],input=s,text=True,capture_output=True,check=True).stdout
pages=[]
for name in ['Konzept-0.3','Phase-0','Entwicklungsplan-0.3']:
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
    content+=f'<section id="s{n}" class="p{n}"><header><b>Deutschland durchgerechnet</b><span>{label} / {n:02}</span></header><div class="body"><h1>{title}</h1>{body}</div><footer><span>Forschungskonzept · Arbeitsfassung 0.3</span><span>{n:02} / {len(pages)}</span></footer></section>\n'
out='''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Deutschland durchgerechnet · Konzept und Entwicklungsplan · KI-Experiment</title><link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'%3E%3Crect width='40' height='40' rx='8' fill='%23102e36'/%3E%3Cpath fill='%238bd9bd' d='M6 20h7v12H6zM17 7h7v25h-7z'/%3E%3Cpath fill='%23ffb16b' d='M28 13h6v19h-6z'/%3E%3C/svg%3E"><meta name="theme-color" content="#102e36">
<meta name="description" content="Wie lässt sich Politik im Alltag untersuchen? Das Konzept zum KI-Experiment von Kai Spriestersbach mit Quellen und zwei interaktiven Beispielen.">
<meta property="og:type" content="website">
<meta property="og:locale" content="de_DE">
<meta property="og:site_name" content="Deutschland durchgerechnet">
<meta property="og:title" content="KI-Experiment · Sieben Wahlprogramme im Vergleich – Forschungskonzept">
<meta property="og:description" content="Wie lässt sich Politik im Alltag untersuchen? Das Konzept zum KI-Experiment von Kai Spriestersbach mit Quellen und zwei interaktiven Beispielen.">
<meta property="og:url" content="https://kaispriestersbach.github.io/deutschland-durchgerechnet/konzept/Deutschland-durchgerechnet.html">
<meta property="og:image" content="https://kaispriestersbach.github.io/deutschland-durchgerechnet/assets/og/konzept.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="627">
<meta property="og:image:alt" content="KI-Experiment · Forschungskonzept von Kai Spriestersbach. Wie wirkt Politik im Alltag? Ein aufgeschlagenes Buch mit einem Balkendiagramm.">
<link rel="stylesheet" href="../assets/projekt.css">
<style>'''+(here/'stil.css').read_text()+'''</style></head>
<body id="oben">
<nav class="site-nav" aria-label="Projekt">
  <div class="wrap">
    <a class="brand" href="../index.html">KI-Experiment <span class="byline">Kai Spriestersbach</span></a>
    <div class="pages">
      <a href="../index.html">Startseite</a>
      <a href="../demo.html">Wahldemo</a>
      <a href="../konzept/Deutschland-durchgerechnet.html" aria-current="page">Forschungskonzept</a>
    </div>
    <a class="repo" href="https://github.com/kaispriestersbach/deutschland-durchgerechnet">
      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" stroke-width="1.8" aria-hidden="true">
        <path d="M9 22v-3c-4 1-4-2-6-2.5M9 22v-3c0-1 .2-1.6.8-2.2-4.1-.6-7-2.1-7-7 0-1.6.6-3 1.8-4.2-.3-1-.4-2.4.2-3.6 1.2 0 2.8.8 4 1.7a15 15 0 0 1 6.4 0C16.4 2.8 18 2 19.2 2c.6 1.2.5 2.6.2 3.6a5.8 5.8 0 0 1 1.8 4.2c0 4.9-2.9 6.4-7 7 .6.6.8 1.3.8 2.2v3"/>
      </svg>
      GitHub <span aria-hidden="true">↗</span>
    </a>
  </div>
</nav>
<div class="mast">
  <div class="wrap">
    <p class="eyebrow">Ursprünglicher Plan · Version 0.3</p>
    <h1>Forschungskonzept</h1>
    <p>Hier dokumentiere ich den ursprünglichen Plan für mein KI-Experiment. Welche Teile schon gerechnet sind und welche Fragen offen bleiben, zeigt der <a href="../index.html#forschung">aktuelle Projektstand</a>.</p>
  </div>
</div>
<nav class="reader" aria-label="Lesefassung">
  <div class="wrap">
    <details><summary>Kapitel auswählen</summary><div>'''+links+'''</div></details>
    <span id="position" aria-label="Leseposition">01 / 46</span>
    <button onclick="window.print()">Drucken</button>
  </div>
</nav>
<main>'''+content+'''</main>
<div class="site-end" role="contentinfo">
  <div class="wrap">
    <span>Deutschland durchgerechnet · Kai Spriestersbach</span>
    <a href="../index.html#beispiel">Rechenbeispiel</a>
    <a href="../index.html#forschung">Forschungsstand</a>
    <a href="#oben">Nach oben ↑</a>
  </div>
</div>
<script>'''+(here/'beispiele.js').read_text()+'''</script></body></html>'''
Path('Deutschland-durchgerechnet.html').write_text(out)
