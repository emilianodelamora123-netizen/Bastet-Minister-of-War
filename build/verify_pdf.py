# -*- coding: utf-8 -*-
import sys, re, json, subprocess, unicodedata
sys.path.insert(0,'/workspace/bastet-book')
from lib import *
pdf = sys.argv[1]
chs = load_chapters()
txt = subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout
pages = txt.split('\f')
if pages and not pages[-1].strip(): pages=pages[:-1]
N=len(pages)
def squash(s):
    s=unicodedata.normalize('NFKC',s).lower()
    return re.sub(r'[^a-z0-9]','',s)
# locate starts
starts={}
WORDS={'one':1,'two':2,'three':3,'four':4,'five':5}
for i,p in enumerate(pages, start=1):
    if i<=8: continue
    for l in p.split('\n'):
        q=squash(l)
        m=re.fullmatch(r'chapter(\d+)',q)
        if m: starts.setdefault('ch'+m.group(1),i)
        m=re.fullmatch(r'part(one|two|three|four|five)',q)
        if m: starts.setdefault('part%d'%WORDS[m.group(1)],i)
# back matter: after last chapter
last=max(v for k,v in starts.items() if k.startswith('ch'))
for i in range(last+1,N+1):
    p=pages[i-1]
    if 'About the Author' in p: starts.setdefault('about',i)
    if 'Cover Illustration Notes' in p: starts.setdefault('covernotes',i)
starts['backcover']=N
json.dump(starts,open(WD+'/pages.json','w'),indent=1)
print('pages',N,'found',len(starts))
# verify chapters text
order=sorted(starts.items(), key=lambda kv: kv[1])
hdr=re.compile(r'^(BASTET, MINISTER OF WAR|PART [IVX]+ · .*|\s*\d+\s*)$')
def clean_page(p):
    lines=[l for l in p.split('\n') if l.strip()]
    out=[]
    for l in lines:
        s=l.strip()
        q=squash(s)
        if q=='bastetministerofwar' or re.fullmatch(r'part(i|ii|iii|iv|v)(origin|settlingintothepalace|earlylifeinthepalace|family|ministerofwar)',q) or re.fullmatch(r'\d{1,3}',q): continue
        out.append(s)
    return out
ok=True
report=[]
for n in range(1,31):
    s=starts['ch%d'%n]
    nxt=min([v for k,v in starts.items() if v>s] or [N+1])
    e=nxt-1
    body=' '.join(' '.join(clean_page(pages[i-1])) for i in range(s,e+1))
    sq=squash(body)
    ch=chs[n-1]
    want=squash(' '.join(ch['paras']))
    # drop-cap may be extracted out of order; compare with first char removed too
    present = want in sq or want[1:] in sq
    if not present:
        # diagnose: longest common prefix
        k=0
        while k<min(len(want),len(sq)) and want[k]==sq[k]: k+=1
        report.append((n,'MISMATCH at',k,want[max(0,k-20):k+30],'|',sq[max(0,k-20):k+30]))
        ok=False
    # trailing page line count
    lastlines=len(clean_page(pages[e-1]))
    report.append((n,'pages %d-%d'%(s,e),'last page lines',lastlines))
for r in report: print(r)
print('ALL CHAPTERS PRESENT IN PDF IN ORDER:',ok, 'ordered starts:',all(starts['ch%d'%i]<starts['ch%d'%(i+1)] for i in range(1,30)))
