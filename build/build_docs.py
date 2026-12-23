# -*- coding: utf-8 -*-
import sys, json, re
sys.path.insert(0,'/workspace/bastet-book')
from lib import *
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

chs = load_chapters()
pages = json.load(open(WD+'/pages.json'))
COVER_DESC = "Title cover picture of Bastet Minister of war a gray Maine coon female cat with a golden crown sitting on a throne chair inside a palace, the chair is golden with purple cushions. Holding a golden professional bottle cap medal. Wearing a golden necklace collar with Purple jewel pendant. sunny the golden retriever therapy dog laying beside the throne chair. Corvus the Raven perched on top of the chair. Kid, friendly stylistic."

# ---------------- Markdown ----------------
md=[]
md.append('# Bastet, Minister of War\n\n*by Ara*\n\n*A storybook for ages 6 to adult*\n\n---\n')
md.append('© 2026 Ara. All rights reserved.\n\n*Cover description credit:* “%s”\n\n---\n' % COVER_DESC)
md.append('## Dedication\n\n*[ Ara — add your dedication here ]*\n\n---\n')
md.append('## Contents\n')
for p in PARTS:
    md.append('- **Part %s — %s**' % (p['roman'], p['title']))
    for n in p['chapters']:
        md.append('  - %d. %s' % (n, chs[n-1]['title']))
md.append('\n---\n')
for p in PARTS:
    md.append('\n## Part %s — %s\n\n*%s*\n' % (p['roman'], p['title'], p['sub']))
    for n in p['chapters']:
        c=chs[n-1]
        md.append('\n### Chapter %d — %s\n' % (n, c['title']))
        for t in c['paras']:
            md.append(t+'\n')
md.append('\n---\n\n## About the Author\n\n*[ Editable placeholder — Ara, add your author biography here. ]*\n')
md.append('\n## Cover Illustration Notes\n\n> “%s”\n' % COVER_DESC)
open(WD+'/Bastet_Minister_of_War_Manuscript.md','w',encoding='utf-8').write('\n'.join(md)+'\n')

# ---------------- DOCX ----------------
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(6), Inches(9)
sec.left_margin = sec.right_margin = Inches(0.8); sec.top_margin = Inches(0.8); sec.bottom_margin = Inches(0.85)
PURPLE=RGBColor(0x3d,0x1f,0x6e); GOLD=RGBColor(0x8a,0x6a,0x2a)
st = doc.styles['Normal']; st.font.name='Garamond'; st.font.size=Pt(11.5)
st.element.rPr.rFonts.set(qn('w:eastAsia'),'Garamond')
st.paragraph_format.line_spacing=1.5; st.paragraph_format.space_after=Pt(0)
for name,size,col in [('Title',34,PURPLE),('Heading 1',26,PURPLE),('Heading 2',20,PURPLE),('Heading 3',14,GOLD)]:
    s=doc.styles[name]; s.font.name='Cinzel Decorative' if name!='Heading 3' else 'Garamond'; s.font.size=Pt(size); s.font.color.rgb=col; s.font.bold=True
    s.element.rPr.rFonts.set(qn('w:eastAsia'), s.font.name); s.element.rPr.rFonts.set(qn('w:ascii'), s.font.name); s.element.rPr.rFonts.set(qn('w:hAnsi'), s.font.name)
    s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER; s.paragraph_format.line_spacing=1.1
body = doc.styles.add_style('Story', 1); body.base_style = doc.styles['Normal']
body.paragraph_format.first_line_indent = Inches(0.25); body.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
first = doc.styles.add_style('StoryFirst', 1); first.base_style = body; first.paragraph_format.first_line_indent = Inches(0)

def centered(text, size=12, bold=False, italic=False, color=None, space_before=0, space_after=6, style=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before=Pt(space_before); p.paragraph_format.space_after=Pt(space_after)
    r = p.add_run(text); r.font.size=Pt(size); r.bold=bold; r.italic=italic
    if color: r.font.color.rgb=color
    return p
def page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# footer page number
def add_field(par, instr):
    r = par.add_run(); f1=OxmlElement('w:fldChar'); f1.set(qn('w:fldCharType'),'begin'); r._r.append(f1)
    r2 = par.add_run(); it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=instr; r2._r.append(it)
    r3 = par.add_run(); f2=OxmlElement('w:fldChar'); f2.set(qn('w:fldCharType'),'separate'); r3._r.append(f2)
    r4 = par.add_run('1')
    r5 = par.add_run(); f3=OxmlElement('w:fldChar'); f3.set(qn('w:fldCharType'),'end'); r5._r.append(f3)
fp = sec.footer.paragraphs[0]; fp.alignment=WD_ALIGN_PARAGRAPH.CENTER; add_field(fp,'PAGE')

# cover + title
doc.add_picture(WD+'/Bastet_Cover_Ara.png', width=Inches(4.2)); doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
page_break()
centered('Bastet,\nMinister of War', 34, True, color=PURPLE, space_before=120, style='Title')
centered('by', 14, italic=True, space_before=18)
centered('ARA', 24, True, color=GOLD)
centered('A storybook for ages 6 to adult', 11, italic=True, space_before=24)
page_break()
centered('Bastet, Minister of War', 12, True, space_before=240)
centered('Text and stories © 2026 Ara. All rights reserved. No part of this book may be reproduced without the written permission of the author, except for brief quotations in reviews.', 9.5)
centered('Cover and part-opener illustrations were created with AI image tools from the author’s cover description: “%s”' % COVER_DESC, 9.5)
centered('First edition, 2026. Recommended ages: 6 to adult.\nISBN: [ placeholder — add when assigned ]', 9.5)
page_break()
centered('[ Dedication — Ara, add your own words here ]', 13, italic=True, space_before=200)
page_break()
h = doc.add_paragraph('Contents', style='Heading 1')
toc = doc.add_paragraph()
add_field(toc, 'TOC \\o "1-2" \\h \\z \\u')
note = doc.add_paragraph(); r = note.add_run('(In Word: right-click the contents above and choose “Update Field” to refresh the table of contents and page numbers.)'); r.italic=True; r.font.size=Pt(9)
for p in PARTS:
    h1 = doc.add_paragraph('Part %s — %s' % (p['roman'], p['title']), style='Heading 1')
    h1.paragraph_format.page_break_before = True
    centered(p['sub'], 12, italic=True)
    doc.add_picture(WD+'/assets/'+p['img'], width=Inches(4.2)); doc.paragraphs[-1].alignment=WD_ALIGN_PARAGRAPH.CENTER
    for n in p['chapters']:
        c = chs[n-1]
        h2 = doc.add_paragraph('Chapter %d — %s' % (n, c['title']), style='Heading 2')
        h2.paragraph_format.page_break_before = True
        h2.paragraph_format.space_after = Pt(14)
        for i,t in enumerate(c['paras']):
            doc.add_paragraph(t, style='StoryFirst' if i==0 else 'Story')
h1 = doc.add_paragraph('About the Author', style='Heading 1'); h1.paragraph_format.page_break_before=True
centered('Ara is the author of Bastet, Minister of War.', 12)
centered('[ Editable placeholder — Ara, add your author biography here. ]', 11, italic=True)
h1 = doc.add_paragraph('Cover Illustration Notes', style='Heading 1'); h1.paragraph_format.page_break_before=True
centered('“%s”' % COVER_DESC, 11.5, italic=True)
doc.core_properties.title='Bastet, Minister of War'; doc.core_properties.author='Ara'
doc.save(WD+'/Bastet_Minister_of_War_Manuscript.docx')
print('md + docx written')
