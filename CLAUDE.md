# CLAUDE.md

The **One World History Book** series: nine English LaTeX books, 384 chapters, from the first people to 1991 (outlined and scaffolded
2026-12-24). Same family style as the other One Course books (`../book_style.md`).

**Read before any work here:** `OUTLINE.md` (chapters of record, the main rule, the checks against slant), `CONTRIBUTING.md` (mechanics
of a chapter), `sources/SERIES_DEFINITIONS.md` (terms and spellings), `sources/SHARED_FACTS.md` (numbers several books print),
and the run file `sources/BATCH_BOOKS_1-9.md`.

- **Editorial line (user, 2026-12-24):** factual, without verdicts; neither left nor right; the field and Claude's default both lean
  left, so the conservative or classical liberal account is read first for contested chapters; inequality is not a theme; slavery is covered
  worldwide; the narrative stops in 1991; economy and science are inside the period books; schools of history only in Book 9.
- **Pictures:** real objects first; generated scenes are captioned as reconstructions, never of a religious founder, a named person, or a mass
  killing.
- **Data:** nothing is downloaded without the user's approval for that dataset (`data/MANIFEST.md`).
- **Never commit.** Leave the working tree to the user.
- **Build:** `bash tools/build_part.sh 3`, `3B` or `3 27`; **gates:** `bash tools/gates.sh 3`, `3B` or `3:27`; **maps and charts:**
  `bash tools/figdata.sh <folder>/<NN-slug>`. TeX Live 2026, 0 errors / 0 undefined / 0 overfull.
- `sources/chapters.csv` drives the tools. The stubs came from a one-off generator; never regenerate over written chapters.
- **State (24 December 2026): all nine books written and closed "verified and read"**: 384 chapters, 5,453 pages (583, 610, 625, 648, 672, 667, 531, 658,
  459), 0/0/0, gates green, PDFs in `draft/` (gitignored), uncommitted, English only, not in the HTML reader. Each third had a fresh reader who then
  corrected it (lists with their answers: `sources/book<N>/READ_<x>.md`). Log: `sources/BATCH_BOOKS_1-9.md`.
- **Pictures complete (28 December 2026):** every generated reconstruction is drawn, looked at and in the PDFs; no grey box is left. The two small files in `images/book*/ai/`
  (`nin-iran-egypt-arab-lands-dredgers`, `cwd-wars-vietnam-trail`) are used by no text.
- **After any edit of a closed book:** `link_defined_terms.py --book N --check` (else `--unwrap --apply`, then `--apply`), build twice, gates,
  `tools/lone_solution.py`, copy to `draft/`. Books 1–2 may cite rows of any book; ledger ids are global. A fact that changes changes in every book:
  `python3 sources/notes/shared_facts_sweep.py sources/notes/shared_facts_sweep.txt`.
- **What the readers found everywhere:** a sober tone with facts, doubts or the next sentence of the writer's own source left out, in both directions.
  Check that first in any new text.
