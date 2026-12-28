#!/usr/bin/env python3
"""The chapter gates of the history series: prose, boxes, maps, pictures, exercises, answers.

    python3 tools/check_chapters.py 3B      (or 3, or 3:27)

Stubs ("% STUB") are skipped and counted. A line may carry "% prose-ok: <reason>" to silence the word lists, and
"% after1991-ok: <reason>" to allow a later date. Exit 1 on any finding.

Prose (chapter and solutions):
  straight quotes; curriculum or school-system names; e-mail addresses; the author's account name; drafty "..."; a
  reference into another book; VERDICT words (tragic, glorious, brutal...), ACTIVIST or partisan words (oppressed,
  marginalised, enslavers, inequality...) outside a quotation or a source box; preaching (we must, should have);
  years after 1991 outside "How do we know?", the evidence, measure, debate and source boxes.
Shape (chapter):
  a \\section{How do we know?} with a source box; a chronology or timebars; an ommap (not required in grades 1-2 and
  Book 9, nor with a line "% no-map: reason" agreed by the main session); beforeafter box (grade 10 up, not Book 9); titled boxes; every source box has a title, a reference and a
  "% rights:" comment.
Maps and pictures:
  every \\input map exists; a map that draws borders says "approximate" in its caption and names Cliopatria in its
  source line when it uses it; every picture file exists; /ai/ pictures only through \\omrecon, others only through
  \\omphoto with a credit; charts read a figdata table and have a source line.
Exercises:
  count, stars and documents set of the level (table BANDS); one solution per exercise, same order; the answers of the
  set numbered 1..k; labels unique in the series.
"""
import getpass
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chapters import ROOT, pick  # noqa: E402

BANDS = [  # grades, exercises, star ramp, questions of the documents set
    (range(1, 3), 8, None, None),
    (range(3, 6), 8, None, (5, 8)),
    (range(6, 10), 10, None, (8, 10)),
    (range(10, 13), 10, (3, 4, 3), (10, 14)),
]
UNI = (8, (3, 3, 2), (12, 16))
CURRIC = re.compile(r"\b(baccalaur\w*|Parcoursup|coll[eè]ge (?:class|year|level)|lyc[eé]e|terminale|CAPES|agr[ée]gation|"
                    r"licence d'histoire|A-level|GCSE|AP (?:World|European) History|"
                    r"(?:school|national) curricul\w*|classes? pr[ée]paratoires?|this grade|grade \d+)\b", re.I)
VERDICT = re.compile(r"\b(tragic\w*|traged(?:y|ies)(?! (?:by|of (?:Aeschylus|Sophocles|Euripides)))|shameful\w*|shame of|glorious(?! Revolution)|"
                     r"glory days|heroic\w*|barbaric|barbarous|savage(?:s|ry)?|evil|wicked\w*|infamous\w*|notorious\w*|"
                     r"horrif\w+|horrible|appalling\w*|atrocious\w*|brutal\w*|cruel\w*|monstrous\w*|inspiring|"
                     r"unfortunately|sadly|fortunately|thankfully|regrettabl\w+|rightly|wrongly|backward|primitive|"
                     r"uncivili[sz]ed|civili[sz]ed|dark chapter|stain on|admirabl\w+|senseless|heinous)\b", re.I)
PARTISAN = re.compile(r"\b(marginali[sz]ed|oppress\w*|systemic racism|patriarchy|patriarchal societ\w+|white supremac\w+|enslavers?|"
                      r"enslaved (?:people|peoples|persons?|individuals?)|eurocentr\w+|decoloni[sz]e the|people of colou?r|"
                      r"settler[- ]coloniali\w+|lived experiences?|inequalit\w+|social justice|privilege of being|"
                      r"problematic|erasure|(?-i:the Other(?! [a-z]))|woke|freedom fighters?|bloodthirsty|hordes)\b", re.I)
PREACH = re.compile(r"\b(we must|we should|should have|ought to have|never again|lessons? of history|teaches us that|"
                    r"we can learn from)\b", re.I)
LATER = re.compile(r"(?<![\d.,{])(199[2-9]|20[0-2]\d)(?![\d,.]*\d|\s*(?:~|\\,)?(?:BC|km|m\b|years|men|people|tonnes))")
MASKBOX = re.compile(r"\\begin\{(source|evidence|measure|debate|ommap|omchart)\}.*?\\end\{\1\}", re.S)
QUOTE = re.compile(r"``.*?''", re.S)
CMD = re.compile(r"\\(?:label|ref|cref|Cref|pageref|index|input|includegraphics|url|href|omterm|place|region|sea|bc|bcrange|est|num|qty|usd|gbp)"
                 r"\s*(?:\[[^\]]*\])?\{[^{}]*\}(?:\{[^{}]*\})*")
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
EXO = re.compile(r"\\begin\{exercise\}\[\s*\$((?:\\star\s*)+)\$\s*\]")
GROUP = r"\{((?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*)\}"
PREFIX = {**{"g%d" % i: 1 for i in range(1, 10)}, "g10": 2, "g11": 2, "g12": 2,
          "anc": 3, "med": 4, "emo": 5, "nin": 6, "war": 7, "cwd": 8, "crf": 9}


def nocomment(src):
    return "\n".join(re.sub(r"(?<!\\)%.*", "", ln) for ln in src.splitlines())


def blank(m):
    return re.sub(r"[^\n]", " ", m.group(0))


def line(src, pos):
    return src.count("\n", 0, pos) + 1


def prose(path, book, out, is_sol):
    raw = path.read_text(encoding="utf8")
    rawlines = raw.splitlines()
    src = nocomment(raw)
    rel = path.relative_to(ROOT)

    def say(n, msg):
        out.append("%s:%d: %s" % (rel, n, msg))
    for n, ln in enumerate(src.splitlines(), 1):
        if '"' in re.sub(r'\\"[A-Za-z{\\]', "", ln):
            say(n, "straight \" in prose (write ``...'')")
        if "..." in ln and "\\foreach" not in ln:
            say(n, 'drafty "..." (use \\dots)')
        for e in EMAIL.findall(ln):
            say(n, "e-mail address %r" % e)
        if re.search(r"\b" + re.escape(getpass.getuser()) + r"\b", ln):
            say(n, "the author's account name")
    if src.count("``") != src.count("''"):
        say(1, "%d opening and %d closing quotation marks" % (src.count("``"), src.count("''")))
    for m in re.finditer(r"\\(?:cref|Cref|ref|pageref)\{([^}]*)\}", src):
        for key in m.group(1).split(","):
            p = key.strip().split(":")
            if len(p) >= 3 and PREFIX.get(p[1], book) != book:
                say(line(src, m.start()), "reference into another book (%s): write it in prose" % key.strip())
    plain = CMD.sub(blank, QUOTE.sub(blank, re.sub(r"\\begin\{source\}.*?\\end\{source\}", blank, src, flags=re.S)))
    for rx, what in ((CURRIC, "curriculum or school-system name"), (VERDICT, "verdict word"),
                     (PARTISAN, "partisan or activist word"), (PREACH, "preaching")):
        for m in rx.finditer(plain):
            n = line(plain, m.start())
            if "prose-ok" not in rawlines[n - 1]:
                say(n, "%s %r" % (what, m.group(0)))
    if book != 9 and not is_sol:
        later = MASKBOX.sub(blank, src)
        i = later.find("\\section{How do we know?}")
        if i >= 0:
            j = later.find("\\section", i + 5)
            j = len(later) if j < 0 else j
            later = later[:i] + re.sub(r"[^\n]", " ", later[i:j]) + later[j:]
        later = re.sub(r"\\(?:omphoto|omrecon|omimg|input|label|index)" + r"(?:\{(?:[^{}]|\{[^{}]*\})*\})+", blank, later)
        for m in LATER.finditer(later):
            n = line(later, m.start())
            if "after1991-ok" not in rawlines[n - 1]:
                say(n, "a date after 1991 (%s): the story stops in 1991" % m.group(1))


def shape(r, out):
    path = r["path"]
    raw = path.read_text(encoding="utf8")
    src = nocomment(raw)
    rel = path.relative_to(ROOT)
    book = int(r["book"])
    grade = int(r["folder"][6:]) if r["folder"].startswith("grade-") else None

    def say(msg, pos=None):
        out.append("%s%s: %s" % (rel, "" if pos is None else ":%d" % line(src, pos), msg))
    if "\\label{ch:%s:%s}" % (r["prefix"], r["slug"]) not in src:
        say("the chapter label is not ch:%s:%s" % (r["prefix"], r["slug"]))
    i = src.find("\\section{How do we know?}")
    if i < 0:
        say("no \\section{How do we know?}")
    if "\\begin{source}" not in src:
        say("no source box")
    if "\\begin{chronology}" not in src and "\\begin{timebars}" not in src:
        say("no timeline (chronology or timebars)")
    if "\\begin{ommap}" not in src and "% no-map:" not in raw and book != 9 and (grade is None or grade > 2):
        say("no map")
    if "\\begin{beforeafter}" not in src and book != 9 and (grade is None or grade >= 10):
        say("no beforeafter box")
    for env in ("theorem", "proposition", "lemma", "corollary", "proof", "notation"):
        if "\\begin{%s}" % env in src:
            say("%s environment: history has none" % env)
    for env in ("debate", "evidence", "measure"):
        for m in re.finditer(r"\\begin\{" + env + r"\}(\[[^\]]*\])?", src):
            if not m.group(1) or not m.group(1)[1:-1].strip():
                say("%s box without a [Title]" % env, m.start())
    for m in re.finditer(r"\\begin\{source\}" + GROUP + r"\s*" + GROUP, src):
        if not m.group(1).strip() or not m.group(2).strip():
            say("source box without title or reference", m.start())
    for m in re.finditer(r"\\begin\{source\}.*?\\end\{source\}", raw, re.S):
        if not re.search(r"%\s*rights:\s*\S", m.group(0)):
            out.append("%s:%d: source box without a '%% rights:' comment" % (rel, line(raw, m.start())))
    # maps
    for m in re.finditer(r"\\begin\{ommap\}" + GROUP + r"\s*" + GROUP + r"(.*?)\\end\{ommap\}", src, re.S):
        cap, srcline, body = m.groups()
        f = re.search(r"\\input\{(figdata/[^}]+\.tex)\}", body)
        if not f:
            say("map without its figdata base (\\input{figdata/...})", m.start())
            continue
        p = ROOT / f.group(1)
        if not p.exists():
            say("missing map %s (run its make_maps.py)" % f.group(1), m.start())
            continue
        head = p.open(encoding="utf8").readline()
        if "borders" in head and "approximate" not in cap.lower():
            say("a map with borders needs 'approximate' in its caption", m.start())
        if "Cliopatria" in head and "Cliopatria" not in srcline:
            say("the source line must name Cliopatria", m.start())
        if not srcline.strip():
            say("map without a source line", m.start())
    # pictures
    for m in re.finditer(r"\\(omphoto|omrecon|omimg|includegraphics)(?:\[[^\]]*\])?\{([^}]*)\}(.*)", src):
        kind, f = m.group(1), m.group(2)
        ai = "/ai/" in f
        if kind in ("omimg", "includegraphics"):
            say("%s: use \\omphoto (real) or \\omrecon (generated)" % kind, m.start())
        if (kind == "omrecon") != ai and kind in ("omphoto", "omrecon"):
            say("\\%s with %s" % (kind, f), m.start())
        if not (ROOT / f).exists() and not (ROOT / "images" / f).exists():
            say("missing picture %s" % f, m.start())
        if kind == "omphoto":
            g = re.match(r"\\omphoto" + (GROUP + r"\s*") * 4, src[m.start():])
            if not g or not g.group(4).strip():
                say("\\omphoto without a credit", m.start())
    # charts
    for m in re.finditer(r"\\begin\{omchart\}" + GROUP + r"\s*" + GROUP + r"(.*?)\\end\{omchart\}", src, re.S):
        if not m.group(2).strip():
            say("chart without a source line", m.start())
        tabs = re.findall(r"\{(figdata/[^}]+\.csv)\}", m.group(3))
        if not tabs or re.search(r"\\addplot[^;]*?coordinates", m.group(3), re.S):
            say("a chart reads its numbers from a figdata table", m.start())
        for t in tabs:
            if not (ROOT / t).exists():
                say("missing table %s" % t, m.start())
    for m in re.finditer(r"\\begin\{axis\}", src):
        if not re.search(r"\\begin\{omchart\}(?:(?!\\end\{omchart\}).)*$", src[:m.start()], re.S):
            say("an axis outside an omchart", m.start())
    # exercises
    ex, ramp, qs = UNI if grade is None else next((a, b, c) for g, a, b, c in BANDS if grade in g)
    stars = [m.group(1).count("\\star") for m in EXO.finditer(src)]
    if len(stars) != src.count("\\begin{exercise}"):
        say("an exercise without [$\\star$]")
    if len(stars) != ex:
        say("%d exercises, this level has %d" % (len(stars), ex))
    if stars != sorted(stars):
        say("stars decrease: %s" % "".join(map(str, stars)))
    if ramp and tuple(stars.count(k) for k in (1, 2, 3)) != ramp:
        say("star ramp %s, this level has %s" % (tuple(stars.count(k) for k in (1, 2, 3)), ramp))
    probs = re.findall(r"\\begin\{problem\}(.*?)\\end\{problem\}", src, re.S)
    sol = nocomment(r["sol"].read_text(encoding="utf8"))
    nq = 0
    if len(probs) != (1 if qs else 0):
        say("%d documents sets, this level has %d" % (len(probs), 1 if qs else 0))
    if probs and qs:
        depth = 0
        for m in re.finditer(r"\\(begin|end)\{(?:enumerate|itemize)\}|\\item\b", probs[0]):
            if m.group(1):
                depth += 1 if m.group(1) == "begin" else -1
            elif depth == 1:
                nq += 1
        if not qs[0] <= nq <= qs[1]:
            say("documents set of %d questions, this level has %d to %d" % (nq, *qs))
    want = re.findall(r"\\label\{((?:exo|pb):[^}]*)\}", src)
    got = re.findall(r"\\begin\{solution\}\{([^}]*)\}", sol)
    if want != got:
        say("exercises and solutions do not match: %s" % sorted(set(want) ^ set(got) or {"order"})[:4])
    if nq and got:
        body = sol[sol.rfind("\\begin{solution}"):]
        nums = [int(x) for x in re.findall(r"\\textbf\{(\d+)\.\}", body)]
        if nums != list(range(1, nq + 1)):
            say("answers of the documents set numbered %s, wants 1 to %d" % (nums, nq))


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    rows, out, stubs = pick(argv[1]), [], 0
    for r in rows:
        if "% STUB" in r["path"].read_text(encoding="utf8"):
            stubs += 1
            continue
        prose(r["path"], int(r["book"]), out, False)
        prose(r["sol"], int(r["book"]), out, True)
        shape(r, out)
    seen = {}
    for p in sorted((ROOT / "parts").rglob("*.tex")):
        for x in re.findall(r"\\label\{([^}]+)\}", nocomment(p.read_text(encoding="utf8"))):
            if x in seen and any(q in (r["path"], r["sol"]) for r in rows for q in (p, seen[x])):
                out.append("%s: label %s already in %s" % (p.relative_to(ROOT), x, seen[x].relative_to(ROOT)))
            seen.setdefault(x, p)
    for o in out:
        print(o)
    print("check_chapters %s: %d chapters, %d stubs, %d finding(s)" % (argv[1], len(rows), stubs, len(out)))
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
