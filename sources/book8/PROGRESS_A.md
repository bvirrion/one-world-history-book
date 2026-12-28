# Progress, Book 8, third A (writer 8A, first stint: chapters 1-5)

Started 2026-12-24. Notes and fetched pages of the writer are in a scratch folder and may be gone; everything needed is in `sources/ledger/book8A.md` and `sources/readings/`.

| ch | state | pages | maps | charts | pictures | rows | readings |
|---|---|---|---|---|---|---|---|
| 1 Europe divided | complete | 13 | 2 | 2 | 1 scene (stub), 2 photographs | 51 | yes |
| 2 Course of the Cold War | complete | 11 | 2 | 1 + table | 2 photographs | 44 | yes |
| 3 Nuclear weapons | complete | 10 | 1 | 2 + figure | 1 scene (stub), 2 photographs | 58 | yes |
| 4 Eastern Europe | complete | 12 | 1 | 3 | 1 scene (stub), 2 photographs | 62 | yes |
| 5 Soviet Union after Stalin | complete | 12 | 1 + bars | 2 + table | 1 scene (stub), 2 photographs | 70 | yes |
| 6 Planned economies | complete | 12 | 1 | 3 + figure | 1 scene (stub), 1 photograph | 58 | yes |
| 7 Mao's China | complete | 12 | 1 | 2 | 1 scene (stub), 2 photographs | 53 | yes |
| 8 Great Leap famine | complete | 11 | 1 | 2 + figure | 2 photographs | 49 | yes |
| 9 Korea | complete | 12 | 1 | 2 + table | 1 scene (stub), 2 photographs | 65 | yes |
| 10 Vietnam | complete; one `%PH ` line waits (helicopter) | 12 | 1 | 2 | 1 scene (stub), 1 photograph | 66 | yes |
| 11 Cambodia | complete; two `%PH ` lines wait (tuol-sleng, khao-i-dang) | 10 | 1 | 2 | 2 photographs queued | 72 | yes |
| 12 Forced labour | complete; one `%PH ` line waits (perm) | 10 | 1 | 2 + table | 1 photograph queued | 60 | yes |

**Notes for the next stint (2026-12-24).** Chapters 1-5 are built 0/0/0 and through check_chapters with 0 findings; every page was looked at. Open: the four grey scenes of `images/book8/ai/batch_A.txt` (ch. 1, 3, 4, 5) wait for the generator. Chapter 5 prints the table of Soviet growth (official, Khanin, CIA; Harrison 2002) and the emigration chart: chapter 6 should refer to it, not repeat it. Chapter 5 says "more than a million" left the camps in 1953 (another source: over 1.5 million); the chapter on the camps should check. Looked for and not found, so not printed: monthly airlift tonnage, the Soviet warhead stockpile year by year (only the 1986 peak), Jews who left Poland in 1968, the number of nomenklatura posts, the share of political prisoners in psychiatric hospitals, the year farmers got passports, flats built per year.

**Notes after the third stint (2026-12-24).** Chapters 6-10 are written; 11, 12, 43 and 44 remain for 8A (41 and 42 lent to 8B). To finish 6-10: when a queued photograph arrives, uncomment its `%PH ` line, compare the caption with the picture detail by detail (armistice: who sits at which table; refugee: place and date; helicopter: ship and photographer's service; boat: ship and year), rebuild, look at the page. Lines wait in ch. 6 (1), 7 (2), 8 (2), 9 (2), 10 (2); none had been fetched at 17:05. The grey scenes of batch_A.txt wait for the generator.
Chapter 11 (Cambodia): chapter 10 sends the reader there for the American bombing from 1969, the coup of March 1970, the entry of April 1970 and Vietnam's invasion at the end of 1978; it says only that in a line each. Chapter 12 (camps): owns the comparison of camp numbers; ch. 5 prints "more than a million" released in 1953 (another source: over 1.5 million), ch. 10 prints 200,000 to 250,000 called to re-education and no number of deaths. Chapter 43/44: nothing used up.
Ch. 10 does not use the planned range 0.97 to 1.7 million (PMC2440905 was only ever the robot page): it prints 1.5 million (Library of Congress, Hanoi's embassy) and 1.7 million (Rummel) with his ranges. The rows of SHARED_FACTS and NUMBERS_A on it should be changed. The WebSearch budget ran out during ch. 8-10; known addresses were still fetched. Not opened for ch. 10: Moyar, Lewy (only through Rummel's tables), Hirschman 1995, Obermeyer 2008, Logevall, Lien-Hang Nguyen.

**The third is closed (fourth stint, 2026-12-24).** Chapters 1-12 are written, built together (`tools/build_part.sh 8A`: 0 errors, 0 undefined inside the part, 0 overfull; 217 pages with the lent chapters 41-44), `check_chapters` 0 findings, `unsourced.py` 0 on every chapter; every page was looked at in the last whole build, and the pages changed afterwards (picture sizes in ch. 1, 3, 8, 9) were looked at again. Rows above count the ledger ids printed in the chapter. Chapters 43 and 44 went to 8B.
- After "What the first fresh reader found", the sources of the debates, tables and quotations of all twelve chapters were opened again. Facts added: the lifting of price controls with the currency reform, both sides' reasons for moving Greek villagers and children, the Social Democrats of the Soviet zone (ch. 1); the zero option, Westad's own account of both creeds, Operation Mongoose by name (2); the Soviet counter-proposal to the Baruch plan, who ended the test truce (3); Austria's infant deaths beside Hungary's (4); Khrushchev's campaign against religion (5); missionaries and the Five Antis (7); the Chinese prisoners after the armistice, the North's attacks of 1968, 1983 and 1987 (9); who fired at Kent State (10).
- Photographs still to come: helicopter (10), tuol-sleng and khao-i-dang (11), perm (12). When one arrives: uncomment the `%PH ` line, give the path `images/book8/NAME.jpg`, compare the caption with the picture, rebuild, look at the page and at the end of the exercises (a single exercise must not be left alone on a page: some pictures were made smaller for that in ch. 1, 3, 8, 9).
- The grey scenes of `images/book8/ai/batch_A.txt` (ch. 1, 3, 4, 5, 6, 7, 9, 10) wait for the generator.
- Looked for and not sourced, so not printed: Duch's final sentence, the number of Vietnamese killed under Lon Nol (11); deaths of German prisoners in Soviet captivity (12); the disputed words of Mao at Shanghai in 1959 (8); why Catholics left the North in 1954 (10).
