# -*- coding: utf-8 -*-
import re, html, json, math

WD = '/workspace/bastet-book'
LEAD_IN = "Here’s chapter five expanded. "

PARTS = [
 dict(n=1, roman='I', word='One', title='Origin', sub='A kitten, a pet shop, and a kingdom of rats', img='part1_origin.jpg', chapters=[1,2,3]),
 dict(n=2, roman='II', word='Two', title='Settling into the Palace', sub='A throne, a fire, and an empire that moved in', img='part2_settling.jpg', chapters=[4]),
 dict(n=3, roman='III', word='Three', title='Early Life in the Palace', sub='Moths, medals, a patient dog, and a raven who steals toast', img='part3_early_life.jpg', chapters=list(range(5,25))),
 dict(n=4, roman='IV', word='Four', title='Family', sub='A baby boy, a nursery window, and a promise', img='part4_family.jpg', chapters=[25,26,27]),
 dict(n=5, roman='V', word='Five', title='Minister of War', sub='The border, the sealed door, and the wall', img='part5_minister.jpg', chapters=[28,29,30]),
]

def load_chapters():
    raw = open(WD+'/chapters_a.txt',encoding='utf-8').read() + open(WD+'/chapters_b.txt',encoding='utf-8').read()
    chs=[]
    for block in raw.split('@@ ')[1:]:
        head, _, body = block.partition('\n')
        n, title, src = [x.strip() for x in head.split('|')]
        paras=[l.rstrip() for l in body.split('\n') if l.strip()]
        chs.append(dict(n=int(n), title=title, src=src, paras=paras))
    # Chapter 6: strip the stray prompt lead-in
    c6=chs[5]
    assert c6['paras'][0].startswith(LEAD_IN)
    c6['paras'][0]=c6['paras'][0][len(LEAD_IN):]
    assert [c['n'] for c in chs]==list(range(1,31))
    return chs

def part_of(n):
    for p in PARTS:
        if n in p['chapters']: return p

def smart(s):
    out=[]; prev=' '
    for ch in s:
        if ch=='"':
            out.append('“' if (prev.isspace() or prev in '([—–-' ) else '”')
        elif ch=="'":
            out.append('’')
        else: out.append(ch)
        prev=ch
    return ''.join(out)

def wc(s): return len(re.findall(r"\S+", s))
