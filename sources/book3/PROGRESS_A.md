# Book 3, third A: progress (writer's log)

Tools of the first writer (scratch, may be gone): `rget.sh` (robots, then fetch), `led.py` (append sources and rows to the ledger).
Known noise in the gates: `check_chapters.py` flags every "the other" as the partisan word "the Other" (its regex ignores case); other thirds' ledger rows.

## 1. Human origins: done 2026-12-24
11 pages (chapter 2 to 12 of the test build), 2 maps, 2 charts (IntCal20 correction; first presence by region), species bars, 2 photographs, 45 rows. Not contested politically.
- New since the plan: Monte Verde redated in 2026 to 4,200-8,200 years (University of Wyoming release), printed beside the old date; White Sands mud dates of 2025.
- Al Wusta, Ust'-Ishim, Omo's newer date (233,000) not used: the last one was not opened.
- The Conclusions of the 2025 papers on Madjedbebe (Allen and O'Connell; reply by Veth and others) were not opened (403).

(Update, later the same day: `check_chapters.py` no longer flags "the other"; `gates.sh 3:1` to `3:5` all print OK.)

## 2. Hunter-gatherer societies: written, built, gates OK 2026-12-24; two photographs missing
11 printed pages (test build 2-12), map, chronology, 2 charts, 1 scene. Contested: `sources/readings/hunter-gatherer-societies.md`.
- Plan errors: PMC3670352 should be PMC3670368; Mezhyrich is about 18,000 years old; Lascaux 21,500-21,000 years (reindeer bones).
- Nataruk: the objection was read in Arizona State University's release, not in Nature (closed). The text, exercise 8 and its answer follow it.
- Not opened: Pinker's and Keeley's books, North and Thomas 1977, Kaplan 2000 (known through reviews or papers that quote them).

## 3. The origins of farming: written, built, gates OK 2026-12-24; one or two photographs missing
10 printed pages, 2 maps, 1 chart (world population), 1 debate, 1 measure box. Contested: `sources/readings/origins-farming.md`.
- World population about 10,000 BC printed as 1 to 10 million, as in SHARED_FACTS.
- Mehrgarh: farming from about 5000 BC (new dates), not 7000. Chapter 9 and Books 1 and 4 must agree.
- The grain of one family (measure box) is a model with invented inputs and says so.

## 4. The first villages and chiefs: written, built, gates OK 2026-12-24; three photographs missing
10 printed pages, 2 maps, time bars, 1 chart (skull wounds with ranges), 1 measure box, 1 scene. Contested: `sources/readings/first-villages-chiefs.md`.
- Defines lineage, megalith, corvée, chiefdom. Document C has two invented works (20 t stone, long mound), labelled as models.
- Hoare is quoted from the Stourhead catalogue of 1840; no open scan of *Ancient Wiltshire* (1812) was found.
- Bush Barrow about 1950 BC is the Wiltshire Museum's date; Göbekli Tepe ends about 8200 BC.
- Flannery and Marcus, Graeber and Wengrow, Service and Earle: read through reviews and one open paper, not the books.

## 5. The first metals: written, built, gates OK 2026-12-24; two photographs missing
10 printed pages, 2 maps, time bars, 1 chart (hardness), a drawing (smelting pit, lost wax), 1 debate, 1 measure box, 1 scene. Not contested politically.
- Defines smelting, slag, alloy, bronze, lost-wax casting, oxhide ingot, Bronze Age. Oxhide ingots 20-40 kg (Sabatini 2016).
- Uluburun "about 1320 BC", 10 t of copper, 1 t of tin (Powell and others 2022): chapter 12 owns the voyage and must print the same.
- Not used: the tin bronze foil of Pločnik (its date is disputed and the dispute was not opened); hoards; the first swords' date.
- The hardness chart shows eight named objects from one study; it is a sample chosen by that paper's text.

## Egyptian dates used in chapters 1 to 5 (Shaw's *Oxford History*)
Old Kingdom about 2686-2160 BC (New York University's table, key ISAWCHRON) or 2125 (Art Institute of Chicago, key ARTIC): the two lists differ at the end. Khufu 2589-2566, Middle Kingdom 2055-1650, New Kingdom 1550-1069,
Thutmose III 1479-1425, Ramesses II 1279-1213, Dynasty 20 1186-1069. Printed so far: "Middle Kingdom, about 2055-1650", "about 1450 BC" (Rekhmire), "12th century BC" (Ramesses III). The reign of Ramesses III itself (1184-1153) is not in either
list; chapter 12 needs a source for it.

## Ledger: Wikipedia removed 2026-12-24
All 19 Wikipedia keys are gone from `book3A.md`; each printed fact has another source that was opened, or was cut or reworded. Nothing left to replace.

## Photographs still wanted (writer's queue stopped; none arrived)
`python3 tools/commons_image.py --get "<file>" 3A <stem>`, then replace the comment line in the chapter by `\begin{omfigure}\omphoto{images/book3/<stem>.jpg}{<width>}{<caption>}{<credit>}\end{omfigure}` (chapter 1 shows two side by side), look at the page and rebuild.
| chapter, comment line | file on Commons | stem | caption (check against the picture) |
|---|---|---|---|
| 2 `%PHOTOS` | File:Sunghir-tumba paleolítica.jpg (else File:Twin burial model - Sungir - Vladimir Palaty.jpg) | anc-hunter-gatherer-societies-sungir | A grave of Sungir, Russia, about 34,000 years old. The beads lie where the clothes were. |
| 2 `%PHOTOS` | File:Lascaux painting.jpg | anc-hunter-gatherer-societies-lascaux | Bulls and horses on a wall of the cave of Lascaux, France. |
| 3 `%PHOTOS` | File:Maize-teosinte.jpg | anc-origins-farming-teosinte | Teosinte, the wild parent, and maize. |
| 4 `%GOBEKLI` | File:Göbekli Tepe, Urfa.jpg | anc-first-villages-chiefs-gobekli-tepe | A round building at Göbekli Tepe with its pillars. |
| 4 `%CATAL` | File:CatalHoyukSouthArea.JPG | anc-first-villages-chiefs-catalhoyuk | Houses under excavation at Çatalhöyük, wall against wall. |
| 4 `%BUSH` | File:Gold lozenge from Wilsford G5, Bush Barrow.jpg | anc-first-villages-chiefs-bush-barrow | The gold plate from Bush Barrow. |
| 5 `%VARNA` | File:20140611 Varna 02.jpg | anc-first-metals-varna | Grave 43 of Varna with its gold (a reconstruction in a museum?). |
| 5 `%ULUBURUN` | File:Bodrum Museum Uluburun shipwreck reconstruction in 2015 3703.jpg | anc-first-metals-uluburun | The hold of the Uluburun ship, rebuilt in the Bodrum museum, with rows of oxhide ingots. |

## For the next stint
- Next chapter: 6 (the plan is in PLAN_A). `images/book3/ai/batch_A.txt` holds three prompts (chapters 2, 4, 5); grey stubs are in place.
- `omfigure` is not a float: write a caption as `\par\smallskip{\small ...}`. `\enquote` is undefined.
- `\timebar` centres a label that is wider than its bar; use `{\rlap{\hspace{4mm}label}}`.

# Second stint, 2026-12-24

## Repairs of chapters 1 to 5
Unsourced paragraphs given their rows (what `unsourced.py` still names in 3:1 and 3:3 is a caution on method and the invented farm model). Photographs placed: Lascaux and Sungir (ch. 2), teosinte (ch. 3), Göbekli Tepe, Çatalhöyük, Bush Barrow (ch. 4), Uluburun (ch. 5). `anc-first-metals-varna.jpg` shows only a museum's front: not used; `anc-first-metals-varna-grave` is queued instead (`%PH` line in ch. 5).

## 6. Sumer and Akkad: written, built, 11 pages, two photographs awaited (`%PH`), one scene stub
2 maps, time bars, 2 charts (hire in barley, Euphrates by month), 2 debates, 1 measure. Contested: `sources/readings/sumer-akkad.md`. 5,400 (CDLI) against 54,000 (Barton) is used in the weekend problem.

## 7. Writing, number and measurement: written, built, 11 pages, two photographs awaited (`%PH`)
World map, chronology, 1 chart (what was written), 2 TikZ figures, 2 debates, 1 measure, 1 method. Not contested politically. Rhind Papyrus and Champollion's letter read on the page.

## 8. Old and Middle Kingdom Egypt: written, built, 11 pages, one photograph awaited (`%PH`), one scene stub
Map, time bars, 2 charts (flood heights of the Palermo Stone, read from Breasted; pyramid volumes), 2 debates, 1 measure. Contested: `sources/readings/old-middle-kingdom-egypt.md`.
- End of the Old Kingdom printed with its three dates: 2181 (Egypt's ministry), 2160 (NYU), 2125 (Chicago). Senwosret I 1956-1911, Senwosret III 1870-1831, Pepi II 2278-2184 (ARTIC).
- Breasted's word for Nubians is replaced by [Nubian] in document D, and the caption says so.
- `Cliopatria` shows Lower Nubia in the Middle Kingdom only from its map of 1800 BC: the map uses that year.

## 9. The Indus civilisation: written, built, 10 pages, three photographs awaited (`%PH`, they bring it to 11), one scene stub
Map, time bars, 2 charts (cubical weights; areas of three cities), house scheme, 1 debate, 1 evidence (the "massacre"). Contested: `sources/readings/indus-civilisation.md`.
- Green's article was read only in its abstract and opening; Wheeler and Dales only through Down To Earth. Neither may be quoted further without the texts.
- Ghaggar-Hakra: fed by the monsoon (Giosan). The name Sarasvati is not used; 3B may need it in chapter 20.

## 10. China from Erlitou to the Zhou: written, built, 10 pages, three photographs awaited (`%PH`, they bring it to 11), one scene stub
Map (Shang 1200 BC in Zhou 1000 BC), time bars, 2 charts (Fu Hao's tomb; seven proposed dates of the conquest), piece-mould scheme, four signs, 2 debates (Xia; captives or slaves), 1 measure (kinship). Contested: `sources/readings/china-erlitou-zhou.md`.
- Conquest "about 1046 BC" (SHARED_FACTS); the text says that some prefer 1045. Western Zhou kings after Eno (Shaughnessy's dates): Kang 1005-978, exile of Li 842, You killed 771.
- The Li gui is translated by us from the transcription in the Chinese Wikisource; four disputed signs are left out and marked.
- Taught here and not to be repeated in 32: Mandate of Heaven, sixty-day round, kinsmen sent out as lords, phonetic compounds of the script.

## End of the second stint
- Chapter 3 brought to 11 pages (method box on goat bones, evidence box on Ohalo). Chapter 4: the `\rlap` label is gone; `\timebar` now places a wide label beside its bar by itself.
- Queued photographs not yet served (12): place them when they arrive: remove `%PH `, take the credit from `images/book3/CREDITS-A.md`, compare picture and caption, rebuild. Chapters 5, 6, 7, 8, 9, 10.
- Next: chapters 11 and 12 (plans in PLAN_A).

# Third stint, 2026-12-24

## Repairs of chapters 5 to 10
The twelve waiting photographs are placed; captions corrected after looking at the pictures (Mohenjo-daro, Li gui, YBC 7289, barley tablet, Standard of Ur). Rows added: anc:barley-tablet, anc:meketre, anc:scapula, anc:ybc-back, anc:ur-standard. All six rebuilt, 0/0/0.

## 11. The first Andean and Mesoamerican societies: written, built, 11 pages, three photographs queued (`%PH`: Caral, Lanzón, head 6; they bring it to 12), one scene stub
Two maps, time bars, 2 charts (maize in samples; volumes), plan and section in TikZ, 2 debates (fish or maize; mother culture), 1 measure (person-days). Contested: `sources/readings/first-andean-mesoamerican-societies.md`.
- Captions of the three photographs were written without seeing them: compare.
- Blomster's side of 2005 is known only through its opponents and Neff's article of 2021. Population of Caral not printed (no source).
- The definition of the Formative (about 1800 BC to AD 250) and the ball game belong here; the calendar, writing and the Maya are left to 44.
- Chapter 12 (late-bronze-age-collapse): written, 11 pages without its three photographs (lion-gate, linear-b, captives; `%PH` blocks in place), 0/0/0, unsourced 0, check_chapters 0, figdata tests OK, all pages looked at. Doubts: Drews, Cline and Maran known through reviews and through Knapp and Manning; the Ugarit letters after Archaeology magazine; march distance, ration and donkey load are named assumptions.
- Chapter 18 (steppe-peoples, lent by 3B): written, 10 pages without its three photographs (comb, carpet, buckle; `%PH` blocks), one scene prompt in batch_A (`anc-steppe-peoples-camp`), 0/0/0, unsourced 0, check_chapters 0, figdata tests OK, all pages looked at. Doubts: Barfield and Di Cosmo through a review and an article; Shiji translations are ours.
- Chapter 19 (kush-nok-bantu-expansion, lent by 3B): written, 10 pages without its two photographs (naga, nok; `%PH` blocks), one scene prompt in batch_A (`anc-kush-nok-bantu-expansion-village`), 0/0/0, unsourced 0, check_chapters 0, figdata tests OK, all pages looked at. Doubts: Koile 2022 and Fortes-Lima 2024 through abstracts and press releases; Carey 2019 through its abstract.
- Chapter 12, sources: the three OpenStax rows were removed (its page forbids use by language models); the sentences on the Hyksos, Hittites, Crete, Hatshepsut and Akhenaten were rewritten after ARCE, Livius, Dartmouth and Breasted.

## 20 Vedic India and the cities of the Ganges (lent by 3B): text finished, photographs and scene to come
12 pages without photographs; 0/0/0, gates OK, unsourced 0, figdata test OK, every page looked at in the last build but one (after it only three map labels moved, map page looked at again). About 40 rows in book3A.md. Readings: `sources/readings/vedic-india-cities-ganges.md`.
Queued, with `%PH` blocks: `-pgw` (Sonkh showcase), `-rajgir` (old city walls), `-sanchi` (relief on gate 1). Check on arrival: pattern and colour of the sherds; that the wall is the rough one and not a modern repair; what the Sanchi relief shows (tree, wheel, throne or footprints: then name the one that is seen). Scene `anc-vedic-india-cities-ganges-town` in batch_A, stub made.
Doubts for the reader: B. B. Lal and Kazanas are named through Elst; Danino, Thapar, Witzel, Erdosy not read (hosts closed, search budget used up); painted grey ware and iron dates rest on Parpola's encyclopaedia article and Tewari's abstract; ramparts are Cunningham's lengths of the 1860s, not areas, because no modern list was reachable; "assembly of equals" for gana-sangha is ours.

## After chapter 20
12 rebuilt after the change of sources, gates OK, pages 2 to 7 looked at. 5 to 11, 18, 19 rebuilt, gates OK; contact sheets of all pages of 5 to 11 looked at: no layout defect.
Still to come for 11, 12, 18, 19, 20: 14 photographs of the queue (`grep '^3A' sources/photo_queue.txt`), then remove `%PH `, take the credit from `images/book3/CREDITS-A.md`, compare each caption with its picture, rebuild, look.

# Fourth stint, 2026-12-24

## 37 Indian mathematics, astronomy and medicine (lent by 3B): text finished, photographs and scene to come
11 pages without its two photographs, 0/0/0, check_chapters 0, unsourced 0, figdata tests OK, every page looked at. 53 rows `anc:im-...`; readings `sources/readings/indian-mathematics-astronomy-medicine.md`.
Queued, with `%PH` blocks: `-zero` (Bakhshali detail), `-pillar` (Delhi). Check on arrival: that dots are visible; that the pillar stands in the Qutb court. Scene `anc-indian-mathematics-astronomy-medicine-practice` in batch_A, stub made.
Doubts for the reader: Pingree known through Mak and Duke; the answer of Plofker and others to the dating of 2017 not reachable; Sebokht's words after Datta and Singh (Ginsburg's English of 1917); Srinivasan's article read as page images only.
38 and 39 were given back to 3B by the coordinator and not started.

## Closing the third (1-12, 18-20, 37)
Builds: `3A` 173 pages, 18: 22, 19: 22, 20: 24, 37: 23 (whole PDFs of a chapter build, contents and solutions included), all 0 errors, 0 undefined missing, 0 overfull. unsourced.py 0 and check_chapters 0 for each of the sixteen chapters. Every page looked at after the last change to it.
Read once from the left and once from the right, and against one another. Changed on the way:
- 1: ledger tag on the DNA caution; map label "Irhoud" no longer crossed by the arrow. 3: the family-field model now starts from a sourced need (250 to 300 kg, row anc:model-field); the other numbers are said to be invented.
- 5 and 12: the two sword counts of the Uluburun cargo (13,750 in an exercise, almost 5,000 by an estimate) are now explained in the solution. 12: Hammurabi spelt as in the other chapters.
- 6, 8, 9, 11, 19, 20, 37: stranded lines, crowded time axes and empty page ends repaired; short cuts only, no fact added.
- 11: the three photographs are placed (Caral, Lanzón, head 6), captions corrected after looking at them.
- 20: Witzel's shared words, Thapar 1968 (both from Frontline, 13 October 2000) and a paragraph on the political use of the question (Phule, Hindu nationalists). Danino: no permitted page reached.
Still waiting (13 photographs, `%PH` in place): 12 lion-gate, linear-b, captives; 18 comb, carpet, buckle; 19 naga, nok; 20 pgw, rajgir, sanchi; 37 zero, pillar. Each will move the page breaks of its chapter: rebuild and look again. In 37 the caption of the zero says "thick dots", to be checked. AI scenes are still grey stubs.
