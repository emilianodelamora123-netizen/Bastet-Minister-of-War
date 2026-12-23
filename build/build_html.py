# -*- coding: utf-8 -*-
import sys, json, os, html, math
sys.path.insert(0,'/workspace/bastet-book')
from lib import *

chs = load_chapters()
pages = json.load(open(WD+'/pages.json')) if os.path.exists(WD+'/pages.json') else {}
def pg(key): return pages.get(key, 0)
E = html.escape

COVER_DESC = "Title cover picture of Bastet Minister of war a gray Maine coon female cat with a golden crown sitting on a throne chair inside a palace, the chair is golden with purple cushions. Holding a golden professional bottle cap medal. Wearing a golden necklace collar with Purple jewel pendant. sunny the golden retriever therapy dog laying beside the throne chair. Corvus the Raven perched on top of the chair. Kid, friendly stylistic."

# ---------- svg symbols ----------
def cap_path(cx=12, cy=12, teeth=14, ro=10.8, ri=9.3):
    pts=[]
    for i in range(teeth*2):
        r = ro if i%2==0 else ri
        a = math.pi*i/teeth
        pts.append("%.2f,%.2f" % (cx+r*math.cos(a), cy+r*math.sin(a)))
    return "M"+" L".join(pts)+"Z"

SYMBOLS = '''
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="paw" viewBox="0 0 24 24"><g fill="currentColor"><path d="M12 12.6c-3.1 0-5.7 2.6-5.7 5 0 1.6 1.2 2.3 2.7 2.3 1 0 1.9-.5 3-.5s2 .5 3 .5c1.5 0 2.7-.7 2.7-2.3 0-2.4-2.6-5-5.7-5z"/><ellipse cx="4.6" cy="10" rx="1.9" ry="2.5" transform="rotate(-18 4.6 10)"/><ellipse cx="8.8" cy="5.6" rx="2" ry="2.7" transform="rotate(-8 8.8 5.6)"/><ellipse cx="15.2" cy="5.6" rx="2" ry="2.7" transform="rotate(8 15.2 5.6)"/><ellipse cx="19.4" cy="10" rx="1.9" ry="2.5" transform="rotate(18 19.4 10)"/></g></symbol>
<symbol id="crown" viewBox="0 0 24 24"><g fill="currentColor"><path d="M3 18.5l-1-11 5.2 4.2L12 4.5l4.8 7.2L22 7.5l-1 11z"/><rect x="3" y="19.6" width="18" height="2" rx="1"/><circle cx="2" cy="7" r="1.5"/><circle cx="12" cy="4" r="1.6"/><circle cx="22" cy="7" r="1.5"/></g></symbol>
<symbol id="cap" viewBox="0 0 24 24"><path d="CAPPATH" fill="currentColor"/><circle cx="12" cy="12" r="6.6" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="1"/><g fill="#fff" fill-opacity=".6"><path d="M12 8.2l1 2.3 2.5.3-1.9 1.7.6 2.5L12 13.7l-2.2 1.3.6-2.5-1.9-1.7 2.5-.3z"/></g></symbol>
</defs></svg>
'''.replace('CAPPATH', cap_path())

def ico(name, cls=''):
    return '<svg class="ico %s" viewBox="0 0 24 24"><use href="#%s"/></svg>' % (cls, name)

def divider(i):
    name = ['paw','crown','cap'][i%3]
    return '<div class="divider"><span class="rule"></span>%s<span class="rule"></span></div>' % ico(name)

# ---------- CSS ----------
def page_css():
    css = []
    css.append('@page { size: 6in 9in; margin: 0; background:#fdf9ef; }')
    css.append('@page cover { margin: 0; }')
    css.append('@page opener { margin: 0; }')
    css.append('@page front { margin: .8in .65in .85in .65in; background:#fdf9ef; }')
    # plain pages (toc / back matter) with mirrored margins + footer folio
    for side,(ml,mr) in {'left':('.6in','.85in'),'right':('.85in','.6in')}.items():
        for nm in ['plain','b1','b2','b3','b4','b5']:
            bg = '#f4effa' if nm=='b5' else '#fdf9ef'
            css.append('@page %s:%s { margin: .8in %s .85in %s; background:%s; }' % (nm, side, mr, ml, bg))
            pos = 'left' if side=='left' else 'right'
            if nm=='plain':
                css.append('@page plain:%s { @bottom-center { content: counter(page); font-family:"Alegreya"; font-size:9pt; font-variant-numeric:lining-nums; color:#5b3a8a; margin-top:.25in; } }' % side)
            else:
                css.append('@page %s:%s { @bottom-center { content: counter(page); font-family:"Alegreya"; font-size:9pt; font-variant-numeric:lining-nums; color:%s; margin-top:.25in; } }' % (nm, side, '#3c2c78' if nm=='b5' else '#5b3a8a'))
                if side=='left':
                    txt = 'BASTET, MINISTER OF WAR'
                else:
                    p = PARTS[int(nm[1])-1]
                    txt = 'PART %s · %s' % (p['roman'], p['title'].upper())
                css.append('@page %s:%s { @top-center { content: "%s"; font-family:"Cinzel"; font-size:6.6pt; letter-spacing:.22em; color:%s; margin-bottom:.18in; } }' % (nm, side, txt, '#3c2c78' if nm=='b5' else '#8a6a2a'))
    return '\n'.join(css)

STATIC_CSS = open(WD+'/book.css', encoding='utf-8').read()

# ---------- sections ----------
H = []
H.append('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><base href="file:///workspace/bastet-book/"><title>Bastet, Minister of War — Ara</title><style>')
H.append(page_css()); H.append(STATIC_CSS); H.append('</style></head><body>')
H.append(SYMBOLS)

# 1 cover
H.append('<section class="cover"><img src="Bastet_Cover_Ara.png" alt="Cover"></section>')
# 2 frontispiece
H.append('<section class="front frontis"><div class="frame"><img src="assets/cover_clean.jpg" alt="Frontispiece"></div>%s</section>' % '<div class="orn-row">%s%s%s</div>' % (ico('paw'),ico('crown'),ico('paw')))
# 3 half title
H.append('<section class="front halftitle"><div class="center-v"><div class="orn-row">%s</div><h1>Bastet,<br>Minister of War</h1></div></section>' % ico('crown'))
# 4 dedication
H.append('<section class="front dedication"><div class="center-v"><div class="orn-row">%s</div><p class="ded-label">For</p><p class="ded-line">[ Dedication — Ara, add your own words here ]</p></div></section>' % ico('paw'))
# 5 title page
H.append('<section class="front titlepage"><div class="center-v"><div class="orn-row big">%s</div><h1>Bastet,<br>Minister of War</h1>%s<p class="by">by</p><p class="author">Ara</p><p class="ages">A storybook for ages 6 to adult</p><div class="orn-row small">%s%s%s</div></div></section>' % (ico('crown'), '<div class="divider wide"><span class="rule"></span>'+ico('cap')+'<span class="rule"></span></div>', ico('paw'),ico('paw'),ico('paw')))
# 6 copyright
H.append('''<section class="front copyright"><div class="bottom-v">
<p><strong>Bastet, Minister of War</strong></p>
<p>Text and stories © 2026 Ara. All rights reserved. No part of this book may be reproduced without the written permission of the author, except for brief quotations in reviews.</p>
<p>Cover and part-opener illustrations were created with AI image tools from the author’s cover description (“%s”).</p>
<p>First edition, 2026.<br>Author: Ara<br>Recommended ages: 6 to adult</p>
<p>ISBN: [ placeholder — add when assigned ]<br>Library of Congress Control Number: [ placeholder ]</p>
</div></section>''' % E(COVER_DESC))

# 7-8 TOC
def toc_row(label, title, page, cls=''):
    title = title.replace('—','<span class="em">—</span>')
    return '<div class="trow %s"><span class="tn">%s</span><span class="tt">%s</span><span class="tl"></span><span class="tp">%s</span></div>' % (cls, label, title, page)
T = ['<section class="plain toc"><h2 class="toc-title">Contents</h2><div class="divider"><span class="rule"></span>%s<span class="rule"></span></div>' % ico('crown')]
for p in PARTS:
    T.append(toc_row('Part %s' % p['roman'], E(p['title']), pg('part%d'%p['n']), 'part'))
    for n in p['chapters']:
        c = chs[n-1]
        T.append(toc_row(str(n), E(c['title']), pg('ch%d'%n), 'brk' if n==17 else ''))
T.append(toc_row('', 'About the Author', pg('about'), 'back'))
T.append(toc_row('', 'Cover Illustration Notes', pg('covernotes'), 'back'))
T.append('</section>')
H.append(''.join(T))

# parts + chapters
for p in PARTS:
    pn = p['n']
    items = ''.join('<li><span class="n">%d</span><span class="t">%s</span></li>' % (n, E(chs[n-1]['title'])) for n in p['chapters'])
    cols = ' two' if len(p['chapters'])>6 else ''
    H.append('''<section class="opener p%d">
<div class="op-inner">
<div class="op-eyebrow">%s Part %s %s</div>
<h2 class="op-title">%s</h2>
<p class="op-sub">%s</p>
<div class="op-img"><img src="assets/%s" alt=""></div>
<div class="op-chapters%s"><div class="op-label">%s</div><ol>%s</ol></div>
</div></section>''' % (pn, ico('crown','sm'), E(p['word']), ico('crown','sm'), E(p['title']), E(p['sub']), p['img'], cols, 'In this part' , items))
    for n in p['chapters']:
        c = chs[n-1]
        paras=[]
        for i,t in enumerate(c['paras']):
            t = E(smart(t), quote=False).replace('—','<span class="em">—</span>')
            cls=''
            if i==0:
                if n in (25,26,27):
                    # keep the author's "Scene x." label as a small-caps run-in
                    lab, rest = t.split('. ',1)
                    t = '<span class="scene">%s.</span> %s' % (lab, rest)
                    cls='first scenefirst'
                else:
                    L=len(c['paras'][0])
                    cls='first' + (' dc3' if L>=200 else (' dc2' if L>=110 else ' dc1'))
            if i==len(c['paras'])-1:
                t += ' <span class="endmark">%s</span>' % ico(['paw','crown','cap'][n%3])
            paras.append('<p class="%s">%s</p>' % (cls, t))
        H.append('<section class="chapter b%d" id="ch%d"><div class="eyebrow">%s <span>Chapter %d</span> %s</div><h2 class="ch-title">%s</h2>%s<div class="body">%s</div></section>' % (pn, n, ico('crown','sm'), n, ico('crown','sm'), E(smart(c['title'])), divider(n), ''.join(paras)))

# back matter
H.append('''<section class="plain about"><div class="center-v top"><div class="orn-row">%s</div><h2 class="bm-title">About the Author</h2>%s
<p class="ctr"><strong>Ara</strong> is the author of <em>Bastet, Minister of War</em>.</p>
<p class="note">[ Editable placeholder — Ara, add your author biography, a photo, and your website or contact details here. ]</p></div></section>''' % (ico('paw'), divider(1)))
H.append('''<section class="plain covernotes"><div class="center-v top"><div class="orn-row">%s</div><h2 class="bm-title">Cover Illustration Notes</h2>%s
<p class="lead">The cover was created from the author’s own description:</p>
<blockquote>“%s”</blockquote>
<p class="small">The cover art and the five part-opener paintings (Origin, Settling into the Palace, Early Life in the Palace, Family, and Minister of War) were generated with AI image tools in a storybook style, using a royal purple, warm gold and cream palette. The cover lettering “by Ara” was added in typography after the artwork was made.</p></div></section>''' % (ico('crown'), divider(2), E(COVER_DESC)))
# back cover
H.append('''<section class="backcover"><div class="bc-inner">
<div class="bc-orn">%s</div>
<h1>Bastet,<br>Minister of War</h1>
<div class="bc-rule"><span></span>%s<span></span></div>
<div class="blurb">
<p>Bastet is a gray cat who bit the hand that reached for her and was called perfect. She rallied an army of cats against the rats, and claimed the palace throne before the paint was dry.</p>
<p>She has fought moths, baths, sweaters, and a raven named Corvus who steals her bottle cap medals and the emperor’s toast. She made an alliance with a golden retriever named Sunny, walked a lost duckling home, and waited at a tower window for a baby boy.</p>
<p>And when the borders, a sealed door, and the wall are tested, the Minister of War gives the order.</p>
</div>
<p class="tag">Thirty tales of a very small commander and a very large empire.</p>
<div class="bc-bottom"><div class="ages">Ages 6 to Adult</div><div class="barcode">ISBN / BARCODE<br>PLACEHOLDER</div></div>
<p class="bc-by">by Ara</p>
</div></section>''' % (ico('crown'), ico('paw')))
H.append('</body></html>')
open(WD+'/src_html/book.html','w',encoding='utf-8').write('\n'.join(H))
print('html written', sum(len(x) for x in H))
