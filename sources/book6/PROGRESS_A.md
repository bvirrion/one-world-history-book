# Progress, Book 6, third A (chapters 1–5, 19–26; chapter 27 is written by 6C)

| ch. | state | pages (chapter) | gates | open |
|---|---|---|---|---|
| 1 | written, closed, looked at in the last build | 13, both pictures in | green | - |
| 2 | written, closed, looked at in the last build | 12, both pictures in | green | - |
| 3 | written, closed, looked at in the last build | 11, both pictures in | green | - |
| 4 | written, closed, looked at in the last build | 12, both pictures in | green | - |
| 5 | written, closed, looked at in the last build | 11, both pictures in | green | - |
| 19 | written, closed, looked at in the last build | 12, both pictures in | green | - |
| 20 | written, closed, looked at in the last build | 12, both pictures in | green | - |
| 21 | written, closed, looked at in the last build | 12, both pictures in | green | - |
| 22 | written, closed, looked at in the last build | 13, both pictures in | green | - |
| 23 | written, closed, looked at in the last build | 12, both pictures in | green | - |
| 24 | written, closed, looked at in the last build | 11 | green | banknote, yenice in the photo queue |
| 25 | written, closed, looked at in the last build | 12 | green | refugees, constitution, hejaz in the photo queue |
| 26 | written, closed, looked at in the last build | 11 | green | coffee, iquique in the photo queue |

Readings: `sources/readings/french-revolution-1789-1794.md`, `directory-napoleon.md`, `haitian-revolution.md`, `independence-spanish-america-brazil.md`, `congress-system-1848.md`, `united-states-1789-1861.md`, `american-civil-war-reconstruction.md`, `united-states-becomes-largest.md`, `unification-italy-germany.md`, `russia-1801-1914.md`.

## Notes for the next writer
- Pictures: `\omphoto` lines whose file has not arrived are commented out with `%PH ` at the start of the line; remove the prefix when the file is in `images/book6/`.
- Cliopatria, 1812: "First French Empire" has a polygon along the road to Moscow and "Confederation of the Rhine" 1809–1813 is in fact Prussia (Berlin, Königsberg, Silesia). See `figdata/nineteenth/02-directory-napoleon/make_maps.py`.
- `cited.py`: one ledger id per CSV row, numbers in the value cell separated by "; ".
- Long chapter titles: `\chaptermark{Short title}` after `\chapter`.
- Cliopatria, 1815-1819: "German Confederation" is in fact Prussia; "Austrian Empire" holds a polygon over Tuscany. See `figdata/nineteenth/05-congress-system-1848/make_maps.py`.
- Pictures of 2026-12-24: arrived and in print: three-orders and assignat (ch. 1), civil-code and goya (ch. 2). Still to fetch with `python3 tools/commons_image.py --get "File:..." 6A <name>`, then fill `{CREDIT}` / `{{CREDIT}}` and take `%PH ` away: toussaint and citadelle (3), morelos-coin and acta-1821 (4), barricades and kennington (5). Look at each picture against its caption.
- Cliopatria, 1858: "German Confederation" is still Prussia and Tuscany lies under "Austrian Empire". See `figdata/nineteenth/22-unification-italy-germany/make_maps.py`.
- Two maps side by side in one `ommap`: `\end{tikzpicture}\hfill\begin{tikzpicture}[font=\footnotesize]` between the two `\input`s.
- Two polities one on top of the other mix their colours at the default opacity: give the upper one `opacity=1` (ch. 23).
- Pictures still to come: ch. 24 to 26 (seven). Their `%PH` lines already hold the full path; look at the picture, check the caption, take the prefix away.

## Stint 4

- **24 austria-hungary-balkans**: written, 12 pp + 3 of solutions, 0/0/0, chapter gate 0, unsourced 0, all pages looked at. Set "What happened at Doxato?".
  Two photographs asked (banknote, yenice).
- **25 ottoman-empire-tanzimat-1914**: written, 12 pp + 3, 0/0/0, chapter gate 0, unsourced 0, all pages looked at. Set "Sivas, 12 November 1895". Three
  photographs asked (refugees, constitution, hejaz). Armenians 1894-96: no Ottoman total found, only town figures (Lepsius, Gölbaşı); the 1911 Britannica
  gives 20,000-25,000 in one article and over 200,000 in another, both printed. Cliopatria draws Egypt and Tripolitania apart from the empire.
- **26 latin-americas-export-economies**: written, 11 pp + 3, 0/0/0, chapter gate 0, unsourced 0, all pages looked at. Two photographs asked (coffee, iquique).
- **The third is closed** (2026-12-24): build 211 pp, 0/0/0; every page looked at; each chapter read as a left and as a right reader. Edits of that read, each with
  its row: closed churches of 1793 (1), Rome annexed and the pope taken away (2), Rossi's murder (5), the end of Lincoln's letter to Greeley (20), the armed strikers
  and the dead of Homestead, the burnt railway property of 1894 (21), the generals shot on 18 March 1871 (22), slavery ended and new taxes in Turkestan, murders of
  officials before Stolypin's courts (23), the bombs of Salonica (24).
- To do when the seven pictures arrive: check each against its caption, take `%PH ` away, rebuild, look at the pages of ch. 24 to 26 again: a picture will move the
  exercises of ch. 24, which now just fill their page.
- `\omphoto` accepts `0.36\linewidth, trim=l b r t, clip` as its width (Garibaldi in ch. 22: the print has wide margins).
- Two articles of the 1911 Britannica disagree on the Armenians of 1894-96; Cliopatria moves Atacama to Chile only after 1884 and has no Paraguay in 1870.
- Sources not found: an Italian colono's letter, the Argentine electoral law of 1912, the Prinetti decree, a count of the victims of Russian revolutionaries in 1905-07.
