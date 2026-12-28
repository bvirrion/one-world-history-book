# Progress of Book 1, third A (chapters 1 to 16)

| k | chapter | state | pages (course + exercises) | figures, maps, charts | pictures | scenes to generate |
|---|---|---|---|---|---|---|
| 1 | Yesterday, last year, long ago | written | 8 | 7 drawings | Vindolanda 291, Salisbury clock; Campbell tree | doorpost |
| 2 | When great-grandparents were young | written | 8 | 3 drawings, chart `farm` | Japan school, breaker boys, farm radio; Oakdale school, marbles | washday |
| 3 | Getting around long ago | written | 8 | animals, charts `ocean`, `speed` | caravan, Oseberg ship, Nihonbashi, Rocket, Ford; porter, coach, flyer | mud |
| 4 | Food from field to table | written | 7 | seed, keeping, loaf, world map `plants` | maize of Fuchs, granary; thresh, rice, ice | bread |
| 5 | How we know about the past | written | 7 | five kinds, layers | White Sands, Testaccio, Ur, freedmen's school, Pantheon | heap |
| 6 | Hunters and gatherers | written | 7 | 24-hour clock, food year, spear, world map `camps` | Sungir; needle | lake, snow |
| 7 | Fire and stone tools | written | 8 | knapping, hearth, hand axes | hand axe of Frere; knapper | hearth, spears |
| 8 | Painted caves | written | 8 | paint, clock, four guesses, world map `caves` | Lascaux; hands, San; bison queued | family, painter |
| 9 | Across the whole world | written | 8 | sea level, two answers, who lived when, world map `world` | Lapita dish, Easter Island; skulls | girl, raft |
| 10 | The first farmers and villages | written | 8 | two ears, house, two columns, world map `centres` | teosinte, Çatalhöyük; Jomon pot | reaping, roofs |
| 11 | Mesopotamia | written | 10 | line of the years, river bars, people of Uruk, map `cities` | Standard of Ur (weekend); reeds, ziggurat, game, stele | canal, weavers |
| 12 | Writing and counting | written | 9 | counters, signs, wedges, two years, hieroglyph numbers, name rings, map `places` | Yale tablet, Rosetta Stone, barley tablet (weekend); Edfu | school |
| 13 | Egypt of the pharaohs | written | 10 | map, year of the Nile, pyramid, gods | plough, pyramid, heart on the scales, bakery, mask | washing |
| 14 | The cities of the Indus | written | 9 | map, brick, house cut open, seven cubes, table | lane, well, Great Bath, weights, seal | cat and dog |
| 15 | Early China | written | 8 | map, silk, casting, five signs | owl jug, two oracle bones, pit | king and crack |
| 16 | Copper, bronze and iron | written | 9 | fire in a pit, recipe, map, the walk | malachite, Varna, axe, Nebra disc, ship, bloom | furnace in Nigeria |

Every written chapter: 0 errors, 0 undefined, 0 overfull; `check_chapters` 0 findings; all pages looked at. `unsourced.py` still lists paragraphs
of chapters 1, 3, 5 and 6 that only speak of the invented family, explain a word of the source or repeat a number of the figure: no row needed.

**Pictures.** All that came are set, looked at, captions and credits checked. Still to come: `g2-painted-caves-bison` (the first name gave a 404;
"File:9 Bisonte Magdaleniense polícromo.jpg" is queued; then remove `%PH ` in ch. 8). Not used: `g3-mesopotamia-war` (ch. 11 is long),
`g3-cities-indus-cart` (a metal cart, not clay, find-place unsure), `g3-copper-bronze-iron-ship` (Book 3's photo of the same ship stands in 16),
`g1-yesterday-last-year-long-birthday` (double). CREDITS-A.md lacks two authors: game = Zzztriple2000, axe = Alexandr Laptev (file pages).

**Used again later.** The walk into the past, one step for a hundred years (ch. 1): chronologies of 5 and 6 count in steps; go on in 9 and 10, close with it in 16.
The method box of four questions (ch. 5) can be used on every find. BC is not used before ch. 11: 6 to 10 say "years ago". In ch. 1 the numbers of
the years (Christian era, hijra) are already explained; ch. 11 adds "before" and ch. 12 calendars.
**Terms defined** 1 century, generation, timeline; 2 kerosene lamp, one-room school; 3 caravan, sail, railway; 4 harvest, granary, flour; 5 source, archaeologist,
historian; 6 forager, band, ice age; 7 flint, flake, hand axe, hearth; 8 ochre and charcoal, radiocarbon dating; 9 Homo sapiens, Neanderthal; 10 farmer, domestic animal, pottery;
11 BC, canal, city, slave, law; 12 clay tablet, scribe, hieroglyph (cuneiform in the text only); 13 tax, pharaoh, pyramid, mummy; 14 drain, seal,
undeciphered; 15 ancestor, oracle bone, dynasty; 16 ore, bronze, smith.
**Told already.** 11: the line of the years, middle chronology said once, Nuttuptum and Sin-nada of Ur (12 refers to them). 12: writing on papyrus, Egyptian school,
365 days, Rosetta Stone and Champollion: chapter 13 only recalls them. Weekend answers stand in `\begin{solution}{pb:...}`.
7: an evening at Barnham (told as imagined), make a string. 8: how Lascaux was found (Ravidat, the dog Robot), make a picture move. 9: the morning
of the crossing, a raft. 10: the bones of Abu Hureyra, flour. 11: graves of Ur with their servants, the game. 13: Merer, Harkhuf's dancer, the strike,
Carter's candle. 14: cat and dog on the brick, Sahni and Banerji. 15: the rainbow, Fu Hao, Wu Ding. 16: metal biscuits, Iceman, Varna, Nebra,
Uluburun, the smiths of Taruga, Gbaya and Dokwaza, Homer's hiss. The walk of ch. 1 ends in 16; part B opens with Greeks, India, Rome.
**TikZ trap.** `\foreach ... \mymacro{..}` without braces swallows the next `\node` up to the semicolon and prints it many times (looks bold): always `{ ... }`.

**Doubts for the reader**
- Marjory Fleming's diary: MacBean dates the notebook to 1809, but its heading "Thursday, July 12th" fits 1810; the text says "about 1810, six or seven".
- Ch. 5, freedmen's school: "most of the children had been born as slaves" rests on the date (about 1866) and their size, not on a list of names.
- Ch. 6, "the dog was the first animal to live with us": from anc:dogs and anc:caprines (dog 15,800, sheep and goats 11,000 to 10,500 years ago).
- Ch. 4: England's five for one is what the Husbandry calls usual; for wheat only.

- Ch. 9: the dates of the first people in America are given as disputed; Monte Verde is not told. Ch. 11: "She could probably read" and the fed animals are the excavator's reading.
- Ch. 11: law 230 is left out of the set and named in the solution. The Standard of Ur is printed in 5 and in 11.
- Ch. 12: the clay egg of Nuzi held 48 stones by Oppenheim (1959) and the museum; Woods (OIMP 32) prints 49. What the egg was for is disputed ("perhaps").
- Ch. 12: the list in hieroglyph numbers is invented and says so; the signs of the two name rings are named, not drawn, after Champollion's letter.
- Ch. 16: the origin of the Uluburun tin is given as disputed; the Nebra disc's big round gold is "the Sun, or perhaps the full Moon".
- Ch. 16: the axe photograph shows the blade only. Ch. 15: the caption of the second bone says "something hot", not what it was.

**Next action:** none; part A is written. Open: the bison photograph, the generated scenes, the fresh reader.
