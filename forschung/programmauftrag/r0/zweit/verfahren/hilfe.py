import csv,sys,re
from pathlib import Path
p=sys.argv[1]
h,*r=csv.reader(open(p+'/bogen.csv'),delimiter=';')
fields={l.split(';')[0] for l in open('felder')}
pages={}
for x in r:pages.setdefault(int(x[1]),[]).append(x)
if len(sys.argv)>2:
 for page,rs in pages.items():
  if int(sys.argv[2])<=page<=int(sys.argv[-1]):
   print('\n#',page,'N',len(rs))
   for n,x in enumerate(rs,1):print(n,x[3])
else:
 result={}
 for line in Path(p+'/codes').read_text().splitlines():
  if not line.strip():continue
  page,*words=line.split()
  page=int(page)
  if page in result:print('Doppelt',page)
  result[page]=words
  if len(words)!=len(pages[page]):print('Fehler',page,len(words),'statt',len(pages[page]))
  for n,w in enumerate(words,1):
   if w in 'K B X F'.split():continue
   if not re.fullmatch('(?:[MAEZPW][A-Z]{2})+',w) or any(w[i+1:i+3] not in fields for i in range(0,len(w),3)):print('Codefehler',page,n,w)
 print(len(result),'Seiten',sum(map(len,result.values())),'/',len(r),'nächste fehlende Seiten',sorted(pages.keys()-result.keys())[:5])
