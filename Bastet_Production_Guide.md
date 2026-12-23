# Bastet, Minister of War — Production & Editorial Guide

Author: **Ara** · Audience: **ages 6 to adult** · Format: **portrait, 6" × 9"** · 30 chapters in 5 parts · **50-page PDF** (cover + 48 interior pages + back cover).

## 1. Files in this package

| File | What it is |
|---|---|
| Bastet_Minister_of_War_Book.pdf | Full 6×9 book (cover, front matter, 5 part openers, 30 chapters, back matter, back cover). Page 1 = front cover, page 50 = back cover. |
| Bastet_Minister_of_War_Interior_6x9.pdf | Interior only (pages 2–49 of the book PDF, 48 pages, even page count) — for print services that want cover and interior separately. |
| Bastet_Minister_of_War_Manuscript.docx | Editable Word manuscript, same 5-part / 30-chapter order, Heading 1 = part, Heading 2 = chapter, TOC field (right-click → Update Field). |
| Bastet_Minister_of_War_Manuscript.md | Plain Markdown manuscript, same order. |
| Bastet_Cover_Ara.png | 1800 × 2700 px (6×9 in at 300 dpi) front cover with “by Ara” typeset in gold over a royal-purple base band. |
| assets/ | Source illustrations: cover_titled.jpg, cover_clean.jpg (text-free), part1–part5 openers. |
| build scripts | chapters_a.txt / chapters_b.txt (canonical text), lib.py, build_html.py, book.css, build_docs.py, verify_pdf.py, verify_all.py, make_cover.py, render.sh — rerun ./render.sh to rebuild the PDF after text edits. |

## 2. Trim size & print specs

- **Recommended: 6" × 9" trade portrait** (this PDF). Good for a 50–60 page chapter book with spot art.
- **Alternative: 8.5" × 11" portrait** (hardcover/picture-book feel) if you later commission full-page interior art. Raise body text to 12–13pt, keep ~1.4–1.5 line height, and expect roughly 30–36 pages for the same text.
- This proof is at **trim size without bleed**. Part openers I–V and the back cover are designed with art/colour that touches the edge. For print, re-export those pages with **0.125" (3 mm) bleed** (page size 6.125" × 9.25" on KDP; set `@page size` in build_html.py and extend the opener/back-cover backgrounds).
- Keep live text at least **0.25" inside trim** (this layout uses 0.6–0.85" side margins, 0.8" top, 0.85" bottom). The gutter (inside) margin is **0.85"**, the outside margin is **0.6"**, mirrored for left/right pages.

### KDP / IngramSpark checklist
- [ ] Interior PDF at final trim size (6×9, or 6.125×9.25 with bleed), **fonts embedded** (Chrome embeds them; check with `pdffonts`), no cover pages inside the interior file.
- [ ] Chrome embeds the variable Alegreya/Cinzel fonts as Type 3 subsets (all embedded). If a printer’s preflight rejects Type 3 fonts, run the PDF through Ghostscript (pdfwrite) or swap in static font files and rebuild.
- [ ] Even page count; KDP minimum 24 pages for paperback (this interior is 48).
- [ ] Images **300 DPI at printed size**. Part-opener art is 1152–1280 px wide placed ~3.9–4.7" wide (≈245–295 dpi) — acceptable; the cover art (864 × 1152 px source, upscaled to 1800 × 2700) is closer to 140 dpi native, so **regenerate or upscale the cover illustration at ≥1800 px wide before sending to print**.
- [ ] Gutter ≥ 0.375" (KDP minimum for 24–150 pages is 0.375"); this book uses 0.85".
- [ ] Cover as a separate full-wrap PDF/PNG: back + spine + front with 0.125" bleed each side. Leave a 2" × 1.2" clear white area at the lower right of the back cover for the ISBN barcode (placeholder box is included).
- [ ] Fill in ISBN, copyright and dedication placeholders; replace the About the Author placeholder.

### Cover wrap & spine
- **Spine width = page count × paper thickness.** Published KDP values: white paper 0.002252", cream 0.0025", premium colour 0.002347" (confirm against the current KDP template).
- **Wrap width = 2 × trim width + spine + 2 × 0.125" bleed. Wrap height = trim height + 2 × 0.125".**
- Example (48 interior pages, cream paper): spine = 48 × 0.0025 = **0.12"**; wrap = 2×6 + 0.12 + 0.25 = **12.37" × 9.25"**. With IngramSpark use their template generator (they require ≥ 0.125" spine text safety).
- Under ~100 pages the spine is too thin for spine text; leave it plain purple.

## 3. Typography & palette

| Element | Font | Size / notes |
|---|---|---|
| Body | **Alegreya** | 11 pt on 1.55 line height, justified, 1.15 em first-line indent, widows/orphans ≥ 3 |
| Chapter titles, part titles, drop caps | **Cinzel Decorative** (bold) | 20 pt chapter titles, 26 pt part titles; 3-line drop cap on longer first paragraphs, 2-line or inline cap on very short ones |
| Eyebrows, running heads, labels | **Cinzel** | 6.6–9 pt, wide letter-spacing, small caps look |
| First line of each chapter | Alegreya small caps | Chapters 25–27 start with a small-caps “Scene one.” label instead of a drop cap |
| Barcode placeholder | Libre Franklin | 6.6 pt |
| Cover “by Ara” | Cormorant Garamond Bold Italic | 250 px, gold gradient with purple glow/shadow on a deep purple base band |

**Palette:** royal purple #3d1f6e (titles) / #5b2d9a (drop caps) · warm gold #c9962f (ornaments) / #8a6a2a (small caps, eyebrows) · cream paper #fdf9ef.
**Part V shift (the emotional arc):** the Part V opener is a full-bleed twilight page (#140a30 → #25134f → #0f0824) with glowing gold #e9c46a type and a violet glow around the art; Part V chapter pages use a cool lavender paper tone (#f4effa), indigo titles (#2a1a5e) and indigo running heads, so the shift from cozy cream to twilight is felt without making body text hard to read.
**Ornaments:** inline SVG paw, crown and bottle-cap icons used for chapter dividers and end marks (cycled by chapter number).
**Running heads/feet:** left pages show “BASTET, MINISTER OF WAR”, right pages show the part name; centred page number in the foot. Cover, frontispiece, half-title, dedication, title, copyright and the part-opener pages carry no printed number (they still count in the page sequence; printed folio = PDF page number).

## 4. Page map (matches the final PDF exactly)

Printed folio = PDF page number. Every chapter starts on a new page; chapters never share a page.

| Section | Page(s) | Words |
|---|---|---|
| Front cover | 1 | — |
| Frontispiece (clean cover art) | 2 | — |
| Half-title | 3 | — |
| Dedication (placeholder) | 4 | — |
| Title page | 5 | — |
| Copyright page | 6 | — |
| Contents | 7–8 | — |
| **Part I opener — Origin** | 9 | — |
| 1. Bastet Origin Story | 10 | 55 |
| 2. The Nursery | 11 | 111 |
| 3. The Rats | 12–13 | 535 |
| **Part II opener — Settling into the Palace** | 14 | — |
| 4. Moving In | 15 | 184 |
| **Part III opener — Early Life in the Palace** | 16 | — |
| 5. Attack of the Moths | 17 | 164 |
| 6. The Victory Parade | 18–19 | 315 |
| 7. Therapy Dog | 20 | 133 |
| 8. Therapy Dog, Part 2 | 21 | 77 |
| 9. Bath Time | 22 | 125 |
| 10. The Sweater | 23 | 100 |
| 11. Vet Visit | 24 | 152 |
| 12. The Leash | 25 | 149 |
| 13. Pigeon | 26 | 136 |
| 14. Raccoon, Duke of the Garden | 27 | 167 |
| 15. Corvus the Raven | 28 | 105 |
| 16. Date Night | 29 | 129 |
| 17. Halloween | 30 | 127 |
| 18. Bastet’s Birthday | 31 | 102 |
| 19. Medal Collection | 32 | 154 |
| 20. The Medal She Didn’t Earn | 33 | 145 |
| 21. Christmas Present | 34 | 120 |
| 22. The Duckling | 35–36 | 528 |
| 23. No One Crosses Bastet | 37 | 267 |
| 24. Bastet at the Zoo | 38 | 109 |
| **Part IV opener — Family** | 39 | — |
| 25. The Baby Boy — Scene One | 40 | 225 |
| 26. The Baby Boy — Scene Two | 41 | 267 |
| 27. The Baby Boy — Scene Three | 42 | 207 |
| **Part V opener — Minister of War** | 43 | — |
| 28. The Border | 44 | 244 |
| 29. The Sealed Door | 45 | 250 |
| 30. The Wall | 46–47 | 528 |
| About the Author | 48 | — |
| Cover Illustration Notes | 49 | — |
| Back cover | 50 | — |

Total story words: **5910**. Longest chapters: Ch 22 The Duckling, Ch 30 The Wall, Ch 3 The Rats.

### Suggested spot-illustration ideas (for future expansion)

Use the existing purple/gold/cream storybook palette and the clean cover art as the character reference (gray Maine Coon Bastet, golden retriever Sunny, glossy raven Corvus).

1. **Bastet Origin Story** — Queen Ara carrying a bundle wrapped in purple silk up the throne steps to the delighted king.
2. **The Nursery** — A cage of tumbling kittens with a plastic ball; one small gray kitten braced in the corner by the water dish.
3. **The Rats** — Dusk in the courtyard: Bastet on the low stone steps addressing a crowd of cats; rat tails peeking from drainpipes.
4. **Moving In** — Bastet asleep on the golden throne, paper crown crooked, moving boxes everywhere, the emperor and queen on the steps by the fire.
5. **Attack of the Moths** — Moths over the library; Gemini’s strategy map floating in the koi pond; Bastet on the central table.
6. **The Victory Parade** — The parade float with a throne of cushions; a tiny red dented bottle cap on her sash while the golden medal glints on the steps.
7. **Therapy Dog** — Bastet on the throne, tail lashing, as Sunny licks her nose.
8. **Therapy Dog, Part 2** — The dead-mouse peace offering at Sunny’s paws; later, Sunny asleep with his head on Bastet’s paw.
9. **Bath Time** — A wet, furious cat launching out of the tub; the calm victory seat with the toy duck.
10. **The Sweater** — The red-and-gold sweater hanging from a nail like a trophy; a smug bare cat asleep on the throne.
11. **Vet Visit** — The carrier on the clinic table; a sulky cat in the carrier refusing to look at the emperor.
12. **The Leash** — The red leash draped over the throne armrest; Bastet sitting on the leash.
13. **Pigeon** — Pigeon on a windowsill with a loaf-letter; Bastet approving with a single blink.
14. **Raccoon, Duke of the Garden** — A staring contest with the raccoon; a flour-white ghost cat leaving paw prints across the throne room.
15. **Corvus the Raven** — Corvus on the tower with the medal; Bastet mid-leap, a mile short.
16. **Date Night** — Bastet on the throne like a disapproving landlord; the paper crown; a trail of crumbs to the kitchen.
17. **Halloween** — Bastet in a cardboard box declaring herself a tank; the bat-wing cape floating in the koi pond.
18. **Bastet’s Birthday** — The fish cake, the tiny paper crown, Bastet on the emperor’s lap.
19. **Medal Collection** — The string of bottle-cap medals like a general’s sash; Bastet asleep on the display case.
20. **The Medal She Didn’t Earn** — A rainy window, a soda cap pressed into her paw; the medal under her chin at night.
21. **Christmas Present** — A gold crown sliding over her eyes; the red bow flying across the room.
22. **The Duckling** — The duckling following Bastet down the pond path; the line of ducklings returning to the mother duck.
23. **No One Crosses Bastet** — Bastet leading a line of dogs through the market square at dusk (keep it silhouette and gentle for younger readers).
24. **Bastet at the Zoo** — A waving polar bear; Bastet sitting on the frozen fish; the penguin zookeeper in a tiny hat handing over keys.
25. **The Baby Boy — Scene One** — The east-tower windowsill; Bastet curled around the crib like a wall; the baby’s sneeze.
26. **The Baby Boy — Scene Two** — The long gold stripe of sunlight; Bastet purring beside the baby with claws sheathed.
27. **The Baby Boy — Scene Three** — Screens glowing blue with a rotating DNA strand; Bastet small and still in the lab.
28. **The Border** — Cold stone, an empty bowl, wind in Bastet’s cloak.
29. **The Sealed Door** — A torchlit sealed door; the unrolled faded map; the golden cube in the dust.
30. **The Wall** — Bastet on the keep steps before the torchlit garrison; chalk marks on the wall; the empty northern road.

## 5. Editorial & continuity notes

*Everything below is flagged, not changed — the book text keeps the author’s words. The only text edit is item 1.*

### Edit made to the text
1. **Chapter 6 (The Victory Parade):** the stray prompt lead-in **“Here’s chapter five expanded. ”** was removed from the first paragraph. The chapter now opens “After repelling a swarm of moths…”. No other word was changed. (The DOCX and MD also have it removed, and the chapter’s display title was set to “The Victory Parade”.)

### Continuity
2. **Medal count — Ch 19 vs Ch 20.** Ch 19 (*Medal Collection*) ends with Bastet adding a **twelfth** medal for recovering the stolen one; Ch 20 (*The Medal She Didn’t Earn*) opens “Bastet had eleven medals. The twelfth came on a rainy Tuesday…”. Easy fix: in Ch 20 call the rainy-Tuesday medal the **thirteenth** (“Bastet had twelve medals. The thirteenth came on…”), or change Ch 19 to say she had ten and added an eleventh.
3. **Ch 20 “the dusty pouch”** — no earlier chapter introduces a pouch.
4. **First medal.** Ch 3 ends with a medal for the rat campaign (“another one for the collection”); Ch 4 already has a bottle-cap medal on her collar; Ch 5 calls it “freshly stolen”; Ch 19 says the first medal was “earned for chasing off the moth”; Ch 6’s parade has a golden medal left behind and a red bottle cap added. Consider one consistent origin for the first bottle-cap medal.
5. **Characters used before they are introduced.** Ch 5 (moths) already features Sunny, Corvus, Gemini and Stellara, but Ch 7 presents the first dog-therapy session with Sunny as new, and Ch 15 introduces Corvus. If the order stays, add a short “you may remember…” line in Ch 7/Ch 15, or move those chapters earlier.
6. **Ch 1 vs Ch 2 origin.** Ch 1 has Ara return from an errand with “a bundle of joy… our princess”; Ch 2 is a kitten in a pet shop who bites a hand and is called “perfect”. Both can be read as the same story told two ways, but a one-line bridge (or marking Ch 1 as the royal legend) would help.
7. **Birthday timing.** Ch 3 begins a year after the pet shop, but Ch 18 (*Bastet’s Birthday*) is her “first birthday”, placed later in the book. Ch 19 also says “by the end of the year…”.
8. **Titles for the rulers vary:** “the king”, “the emperor”, “the king and queen”, “Emperor Emiliano” (Ch 5), “Queen Ara” (Ch 1, 3, 17) and the narrator “Ara” — Ch 16 lists “the king and queen… Ara in silver, the emperor in velvet”, so king = emperor. Ch 13 and Ch 21 say “king”; Ch 4, 9, 10, 11, 12 say “emperor”. Pick one for kids to follow.
9. **Ch 9 toy duck / Ch 22 duckling:** a possible callback (the duck that “saved the empire”) — not an error, just an opportunity.
10. **Ch 26 “one very confused parrot”** — a parrot appears nowhere else. **Ch 25 “Meta”** appears once and is never introduced.
11. **Ch 24 “Antarctica zoo” with polar bears.** Polar bears live in the Arctic and penguins in Antarctica; fine as whimsy, but flag it if you want the geography accurate.
### Voice & grammar (flagged, not changed)
12. **Ch 17 (Halloween)** uses first person — “Bastet stared at the net, then **at me**” — while every other chapter is third person (Queen Ara may be the narrator; if so, say so, or change to “at Queen Ara”).
13. **Ch 26 (Scene Two)** speaks to the reader: “The baby has a name now — **you chose it**…”. Second-person address appears nowhere else.
14. **Ch 25–27 use “the baby boy” but Ch 26 says “on their back… their”** while Ch 27 says “him”. Standardise the pronoun.
15. **Tense shifts.** Most chapters are past tense; Ch 6, 12 (last paragraph), 21, 23, 24, 25, 26 and 27 are in present tense. Consider making each chapter internally consistent.
16. **Ch 5 “Geminis strategy map”** → *Gemini’s*. **Ch 17 “bat wing Cape”** → *bat-wing cape* (capital C is accidental). **Ch 9** “The third attempt, he added a toy duck” → *On the third attempt…*. **Ch 1** has unquoted dialogue (“Queen Ara said let’s have a child…”, “At once said the king.”, “Look it’s our princess.”) and some missing commas; it is also a single run-on paragraph.
17. **Ch 27** begins with the label “Scene three.” and Ch 25/26 with “Scene one./two.” — these are kept in the text (typeset as a small-caps run-in) but they duplicate the chapter titles “The Baby Boy — Scene One/Two/Three”. Decide whether to keep the labels or let the titles do the work.
18. **Quotes and dashes.** The source mixes straight quotes (Ch 5, Ch 17) with curly quotes, and spaced em dashes (“ — ”) with unspaced ones (“plan—a”, “her—another”, “terms—”). The PDF converts straight quotes to curly for print typography; the DOCX and MD keep the text exactly as supplied. Spelling of Maine Coon, “bottle cap” (two words) and “Minister of War” (capitalised in Ch 11, lower-case in Ch 6 “the minister of war”) is also inconsistent.
19. **Source titles** were inconsistently cased and some had trailing spaces (“Moving in ”, “Bath time ”, “Medal she didn’t earn ”). The book standardises them to Title Case (“Moving In”, “The Medal She Didn’t Earn”) and renames “Sweater”→“The Sweater”, “Leash”→“The Leash”, “Part 2”→“Therapy Dog, Part 2”, “Raccoon Duke of the garden”→“Raccoon, Duke of the Garden”, “Bastet Birthday”→“Bastet’s Birthday”, “Here’s chapter five expanded”→“The Victory Parade”.
### Tone arc & age range (6 to adult)
20. **Parts I–IV are cozy and funny; Part V is military drama.** Ch 28 (arrests a guard who fed a wounded soldier; “Not to play nurse”), Ch 29 (a blast, a sealed door, a mystery cube) and Ch 30 (siege prep: “kill zones”, “bleed for”) shift tone, vocabulary and Bastet’s body (she suddenly has hands, a cloak, boots and the title “Commander”). The book already marks this shift visually (dark twilight opener, lavender pages). Recommended additions: a two-sentence reader note at the Part V opener (“The story grows up from here — read together if you like”), and keep the part title page as a breathing pause.
21. **Smooth Ch 24 → Ch 25.** Ch 24 (*Bastet at the Zoo*, polar bear and penguin zookeeper) ends on a pure gag and Ch 25 begins with a hushed three-hour wait outside a birth-room door. Consider a short bridge sentence or move the zoo chapter earlier in Part III so Part IV opens on the quiet mood that its illustration sets.
22. **Sensitive content to review for the youngest readers:** Ch 23 (rabid dogs “never seen again”), Ch 27 (DNA lab; “You made him out of pieces… the pieces were chosen”) and Part V generally.
### Layout notes
23. Every chapter starts on a new page. Short chapters (Ch 1, 21, 24) leave white space; if you want less, add the spot illustrations above to those pages. No chapter ends with an orphaned one-line page (shortest closing page: 5 lines, Ch 6).
24. Chrome prints the running head on chapter-opening pages as well. For a stricter trade look, suppress it there in the print-service build.

## 6. Rebuild & verify

- `./render.sh` rebuilds src_html/book.html and the PDF with headless Chrome (`--no-pdf-header-footer`, real `@page` 6in × 9in, `:left/:right` mirrored margins and margin-box folios).
- `python3 verify_pdf.py src_html/test.pdf` finds each chapter start page, writes pages.json, and checks every chapter’s words against the canonical text. Rerun `build_html.py` afterwards so the Contents page picks up the new numbers, then verify again until pages.json stops changing.
- `python3 verify_all.py` checks PDF, DOCX and MD in one go, plus the Contents page numbers.
