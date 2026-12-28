# Progress of third B, Book 3 (chapters 13–20 and 32–39)

Tools (scratch, `/tmp/claude-1000/s/970553487341/scratchpad/hist/3B/`): `./get.sh key url` (robots check, fetch, text in `p/key/t`), `python3 g.py key regex before after max` (search a text), `bash look.sh ch first last` (pages three by three
in `v<ch>/m*.png`), `python3 norm.py` (moves page numbers out of the ledger's source cells: these hold keys only, comma-separated; figures read by a chart are separated by "; ").
Commons queue: one lock for all writers, 10 minutes or more for one file: always in the background, exact file names rather than categories.
Transliteration: Tiglath-pileser, Ashurnasirpal, Sennacherib, Nebuchadnezzar; Hattusili; no diacritics on Akkadian names.

| Ch. | Pages | Maps, charts, pictures | Ledger, readings | State |
|---|---|---|---|---|
| 13 | 11 (+3 solutions) | 1 map, 1 time chart, 2 charts, 1 diagram, 1 table, 1 photograph, 1 scene (stub) | 55 rows; readings/iron.md | done 2026-12-24 |
| 14 | 11 (+3 solutions) | 2 maps, 1 timeline, 1 chart, 1 photograph (Ishtar Gate), 1 waiting for Commons (`%PH`: Lachish relief), 1 scene (stub) | 52 rows; readings/assyria-babylon.md | done 2026-12-24 |
| 15 | 10 (+3 solutions; 11 with the photograph) | 2 maps, 1 timeline, 1 chart, 1 letter diagram, 1 photograph waiting (`%PH`: Mesha stele; no fitting Phoenician ship was found), 1 scene (stub) | 34 rows; readings/phoenicians-israelites-levant.md | done 2026-12-24 |
| 16 | 11 (+3 solutions; 12 with the two photographs) | 1 map (sketched zones), 1 timeline, 2 charts, 1 table, 2 photographs waiting (`%PH`: coin of Croesus, spade coin), 1 scene (stub) | 41 rows; readings/coins-credit-markets.md | done 2026-12-24 |
| 17 | 11 (+3 solutions; 12 with the two photographs) | 1 map, 1 timeline, 1 chart, 1 diagram, 2 photographs waiting (`%PH`: Behistun relief, Cyrus Cylinder), 1 scene (stub) | 57 rows; readings/persian-empire.md | done 2026-12-24 |

**Third stint, 2026-12-24:** repairs of 13–17 done: `unsourced.py` 0 (two paragraphs of the debate box in 14 are covered by the tag after the box); the six photographs inserted, looked at on their page, captions checked against the picture, credits completed
in `CREDITS-B.md` (Mesha: Mbzt, from the file page). Tool change: `get.sh` now goes through `tools/fetch.py`; `look.sh k first last [per] [dpi]`; `mont.sh out size files`.

## Chapter 32 (third stint, 2026-12-24)

Written: 12 pages, 0/0/0, figdata OK, check_chapters 0 findings, unsourced 0, every page looked at. Two photographs queued (terracotta army, bronze weight; `%PH` lines in the text), one grey stub (wall building). Cliopatria draws Handan inside Wei in 260 BC, so Zhao, Wei and Han share one colour. Readings: `sources/readings/warring-states-qin.md`. `gates.sh 3:32` fails only on ledger rows of other writers.

## Chapter 33 (third stint, 2026-12-24)

Written: 11 pages (12 to 13 with the two photographs), 0/0/0, figdata OK, check_chapters 0 findings, unsourced 0, every page looked at. Queued: the pottery manor of Jiaozuo, the edict of Emperor Xuan on strips (`%PH` lines). One stub (ironworks). Cliopatria still gives the corridor to Dunhuang to the Xiongnu in 120 BC (caption says so). Readings: `sources/readings/han-empire.md`.

## Chapter 34 (third stint, 2026-12-24)

Written: 10 pages (11 with the two photographs), 0/0/0, figdata OK, check_chapters 0 findings, unsourced 0, every page looked at. Queued: comet silk of Mawangdui, replica of counting rods (`%PH` lines). One stub (paper workshop). Left out for want of an opened source: seed drill, mouldboard plough. Readings: `sources/readings/science-technology-early-china.md`.

## Chapter 35 (third stint, 2026-12-24)

Written: 11 pages (12-13 with the two photographs). Queued: lion capital of Sarnath, rock of Kalsi (`%PH` lines). One stub (stone-cutter). Edict sites: positions typed by hand from general knowledge, good to about a tenth of a degree; the list and the regions come from Smith et al. 2016. Cliopatria at 250 BC leaves Kandahar out of the Maurya realm (said in the caption). For the reader: Hultzsch's and Livius' dates of the Greek kings differ by up to three years; Hultzsch's are used. Readings: `sources/readings/mauryas-ashoka.md`.

## Chapter 36 (third stint, 2026-12-24)

Written: 11 pages (12 to 13 with the two photographs), 0/0/0, figdata OK, check_chapters 0 findings, unsourced 0, every page looked at. 8 definitions (guild, bodhisattva, Mahayana, Theravada, land grant, puja, Purana, Hinduism). Two maps, one chart (gold in Gupta coins, Tandon 2025), one stub (silk weavers). Queued: coin of Kanishka, temple of Deogarh (`%PH` lines). Rows `anc:kus-*`. For the reader: reign dates are Tandon's (other lists differ by up to fifteen years); Ushavadata's year 42 = AD 120 only if counted in the Shaka era (said "probably"); Cliopatria shows the Shaka satraps apart at 400 and a Gupta strip down the east coast to Kanchi, wider than the inscription supports. Readings: `sources/readings/kushans-guptas.md`.

**State at the end of the third stint:** 13-17 and 32-36 done. To come for this third: 37, 38, 39 (not in this stint; 18-20 are lent to 3A). Ten photographs queued for 32-36: when they arrive, uncomment the `%PH` lines, check each caption against the picture, rebuild, look at the pages again.

## Chapter 38 (fourth stint, 2026-12-24)

Written: 12 pages and 3 of solutions, 0/0/0, figdata OK, gates OK, unsourced 0, every page looked at. 5 definitions (Silk Road, caravan city, monsoon, sea loan, balance of trade). Two maps, a chain diagram, two charts of estimates (customs revenue from the Red Sea; world population about AD 1), one stub (pepper). Queued: gold coins of Pudukottai, green glass cup (`%PH` lines). Rows `anc:slk-*`. For the reader: the last sentence of the Andun passage is read in two ways (ours is one, said in the text); McLaughlin, Wilson, Young and Speidel are known only through Cobb and Wilkinson; Bostock's 550 million is a misreading of the numeral and is used as an exercise. Readings: `sources/readings/silk-roads-indian-ocean.md`.

## Chapter 39 (fourth stint, 2026-12-24)

Written: 12 pages and 3 of solutions, 0/0/0, figdata OK, gates OK, unsourced 0, every page looked at. 5 definitions (Austronesian, outrigger, Lapita, mandala, Indianisation). Two maps, a labelled canoe, one chart of dates, one stub (landing). Queued: drum of Co Loa, Lapita dish (`%PH` lines). Rows `anc:sea-*`. Weekend problem: the Trung sisters in four texts (own translations from the Chinese; Vietnamese names in Vietnamese form, no diacritics). For the reader: the two chapters of the Book of Later Han differ on the month of the sisters' death (said in the problem); Coedes is known only through Vickery; Majumdar's one quoted sentence is modern (1944); Cliopatria's Funan is a guess. Book 4 ch. 34 takes over the far Pacific. Readings: `sources/readings/early-southeast-asia-austronesian.md`.

## Chapter 44 (fourth stint, 2026-12-24, lent by 3C)

Written: 12 pages and 3 of solutions, 0/0/0, figdata OK, gates OK, unsourced 0, every page looked at. 4 definitions (apartment compound; glyph and holy lord; Long Count; huaca). Two maps, a Long Count date in bars and dots, two charts (population estimates, irrigated land), one stub (courtyard). Queued: Feathered Serpent, Stela 31, portrait vessel (`%PH` lines). Rows `anc:tmm-*` in book3B.md. For the reader: the sceptics' view of 378 rests on Stuart's own account and the 2014 discussion (Braswell not opened); the Long Count start is 584,283 with the two-day variant said; population range of Smith and others is the spread of all their scenarios (57,000-125,000), while they trust the higher half; places of the Peru map typed by hand. Readings: `sources/readings/teotihuacan-maya-moche.md`.

## Closing of the third (fourth stint, 2026-12-24)

Closed: 13-17, 32-36, 38, 39, 44. Last builds: `3B` 231 pages, `3 44` 23 pages, both 0 errors, 0 overfull, no undefined reference except those to chapters outside the build. `check_chapters` 0 findings and `unsourced.py` 0 on all thirteen; `gates.sh` fails only on ledger rows of books 5 and 6 that their writers were still typing. Every page of the chapters and solutions looked at in those builds.

**Repairs:** 34 seed drill added (Cui Shi, in the Qimin yaoshu); mouldboard plough left out, no openable source. 36: the weavers' inscription agrees with the page images of Fleet no. 18. 34: the two photographs placed; 32 and 33 too.

**Omissions repaired after the first fresh reader's list** (sources of the debates, tables and quotations read again): 15 end of the Mesha quotation; 16 Silver on periods of state regulation; 17 the Median pretender's mutilation, the reprisals at Miletus, the terms of the King's Peace; 32 what Pines grants to the "totalitarian" side; 33 monopoly debate rebuilt with both cases, Wang Mang's treasury; 35 Raychaudhuri at full strength; 36 local councils, serfdom first in outlying lands; 38 why the Dayuan war began, the slaughter of Luntai; 44 the allies of the conquest side, a remark on the Roman arena removed (row `anc:tmm-seneca` is now unused).

**Photographs still awaited** (uncomment the `%PH` line, look, credit from `CREDITS-B.md`, rebuild, look at the pages): 35 sarnath, kalsi; 36 kanishka, deogarh; 38 coins, cup; 39 drum, lapita; 44 serpent, stela, portrait. Until they come, one exercise stands alone on a page in 35 (35.8) and in 36 (36.8), and two in 44: the pictures will move the breaks, so nothing was squeezed.
