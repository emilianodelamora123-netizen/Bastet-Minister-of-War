# -*- coding: utf-8 -*-
import sys, re, json, subprocess, unicodedata
sys.path.insert(0,'/workspace/bastet-book')
from lib import *
from docx import Document
chs = load_chapters()
pdf = WD+'/Bastet_Minister_of_War_Book.pdf'
def squash(s): return re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKC',s).lower())
res={}
# ---- MD
md=open(WD+'/Bastet_Minister_of_War_Manuscript.md',encoding='utf-8').read()
parts=re.split(r'(?m)^### Chapter (\d+) — (.*)$', md)
# parts[0] preamble, then (num,title,body)*
md_ok=True; md_ch=[]
for i in range(1,len(parts),3):
    n=int(parts[i]); title=parts[i+1].strip()
    body=parts[i+2]
    body=re.split(r'(?m)^## ', body)[0]
    body=body.split('\n---')[0]
    paras=[l.strip() for l in body.split('\n') if l.strip()]
    md_ch.append((n,title,paras))
md_ok = [c[0] for c in md_ch]==list(range(1,31)) and all(md_ch[k][1]==chs[k]['title'] and md_ch[k][2]==chs[k]['paras'] for k in range(30))
print('MD: 30 chapters, exact order & exact paragraphs:', md_ok, '| part headings:', re.findall(r'(?m)^## (Part .*)$', md))
# ---- DOCX
d=Document(WD+'/Bastet_Minister_of_War_Manuscript.docx')
cur=None; dx=[]; dparts=[]
for p in d.paragraphs:
    if p.style.name=='Heading 1' and p.text.startswith('Part'): dparts.append(p.text); cur=None
    elif p.style.name=='Heading 1': cur=None
    elif p.style.name=='Heading 2':
        m=re.match(r'Chapter (\d+) — (.*)',p.text); cur=[int(m.group(1)),m.group(2),[]]; dx.append(cur)
    elif cur is not None and p.style.name in ('Story','StoryFirst'): cur[2].append(p.text)
docx_ok = [c[0] for c in dx]==list(range(1,31)) and all(dx[k][1]==chs[k]['title'] and dx[k][2]==chs[k]['paras'] for k in range(30))
print('DOCX: 30 chapters, exact order & exact paragraphs:', docx_ok, '|', dparts)
# ---- word counts
wcs=[wc(' '.join(c['paras'])) for c in chs]
print('Word counts per chapter:', wcs, 'total', sum(wcs))
print('MD words (chapter bodies):', sum(wc(' '.join(c[2])) for c in md_ch), '| DOCX words:', sum(wc(' '.join(c[2])) for c in dx))
# ---- PDF
out=subprocess.run(['python3',WD+'/verify_pdf.py',pdf],capture_output=True,text=True).stdout
print('PDF:', [l for l in out.split('\n') if l.startswith('ALL CHAPTERS')][0])
starts=json.load(open(WD+'/pages.json'))
txt=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout.split('\f')
if not txt[-1].strip(): txt=txt[:-1]
N=len(txt)
# PDF word count of chapters
# blank-page check
blank=[i+1 for i,t in enumerate(txt) if len(t.strip())<3]
print('PDF pages:',N,'| pages with no extractable text (expect cover 1 + frontispiece 2):',blank)
# TOC check
toc=' \n'.join(txt[6:8])
bad=[]
lines=[l for l in toc.split('\n') if l.strip()]
def find(title,key):
    q=squash(title)
    for l in lines:
        m=re.search(r'(\d+)\s*$',l.strip())
        if m and squash(re.sub(r'\d+\s*$','',l)).endswith(q) :
            return int(m.group(1))
    return None
chk=0
for n in range(1,31):
    t=chs[n-1]['title']; got=None
    for l in lines:
        m=re.match(r'^\s*%d\s+(.*?)\s*\.*\s*(\d+)\s*$'%n,l)
        if m and squash(m.group(1))==squash(t): got=int(m.group(2))
    if got is None: got=find(t,'ch%d'%n)
    if got!=starts['ch%d'%n]: bad.append((n,t,got,starts['ch%d'%n]))
    else: chk+=1
for p in PARTS:
    got=None
    for l in lines:
        m=re.match(r'^\s*PART\s+%s\s+(.*?)\s*\.*\s*(\d+)\s*$'%p['roman'],l.strip(),re.I)
        if m and squash(m.group(1))==squash(p['title']): got=int(m.group(2))
    if got!=starts['part%d'%p['n']]: bad.append(('part',p['n'],got,starts['part%d'%p['n']]))
    else: chk+=1
for lab,key in [('About the Author','about'),('Cover Illustration Notes','covernotes')]:
    got=find(lab,key)
    if got!=starts[key]: bad.append((lab,got,starts[key]))
    else: chk+=1
print('TOC entries matching actual pages: %d / 37; mismatches: %s' % (chk,bad))
# page-number footer check: each chapter start page prints its folio
fol=[]
for n in range(1,31):
    pgn=starts['ch%d'%n]; lines_=[l.strip() for l in txt[pgn-1].split('\n') if l.strip()]
    fol.append(lines_[-1]==str(pgn))
print('Printed folio equals PDF page on all 30 chapter-opening pages:', all(fol))
