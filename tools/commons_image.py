#!/usr/bin/env python3
"""Photographs of real objects, documents, places and works from Wikimedia Commons, with their licence.

    python3 tools/commons_image.py --category "Rosetta Stone"      # its files and sub-categories
    python3 tools/commons_image.py --info "File:Rosetta Stone.JPG"
    python3 tools/commons_image.py --get "File:Rosetta Stone.JPG" 3B anc-writing-rosetta-stone
    python3 tools/commons_image.py --credits 3        # rewrites frontmatter/image-credits-book3.tex (main session)
    python3 tools/commons_image.py --check 3          # every photograph on disk has its row, every row its file

--get accepts only public domain, CC0, CC BY and CC BY-SA files (never NC, ND, GFDL alone or "fair use"), saves
images/book3/<stem>.jpg (JPEG, at most 1600 px wide), adds the row to images/book3/CREDITS-B.md and prints the short
credit for \\omphoto's fourth argument. Commons' search page and its API are closed to robots (robots.txt), so this tool
reads only file and category pages: find a file's name with WebSearch or through a category, never through the API.
One request at a time for all writers (a lock), about one every two seconds;
on HTTP 429 it waits as told. LOOK at the picture before using it: a Commons title is not a source for a fact, and a
file can be mislabelled. For an old painting or a flat document, prefer a file marked public domain.
"""
import fcntl
import glob
import html
import os
import re
import subprocess
import sys
import tempfile
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from datetime import date

WIKI = "https://commons.wikimedia.org/wiki/"
UA = "textbook-image-fetch/1.0"
LOCK = "/tmp/claude-1000/history-commons.lock"
OK = re.compile(r"^(public domain|pdm?\b.*|cc0.*|cc[ -]by(?:[ -]sa)?[ -]\d.*|cc[ -]by(?:[ -]sa)?|no restrictions)$", re.I)
NO = re.compile(r"\bn[cd]\b", re.I)


def fetch(url):
    """One request at a time (a lock); after a 429 or 503 the lock is given back while this file waits, so that one refused
    picture does not hold up the others."""
    os.makedirs(os.path.dirname(LOCK), exist_ok=True)
    for _ in range(2):
        with open(LOCK, "w") as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            try:
                req = urllib.request.Request(url, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=60) as r:
                    data = r.read(60_000_000)
                time.sleep(1.5)
                return data
            except urllib.error.HTTPError as e:
                if e.code not in (429, 503):
                    raise
                wait = e.headers.get("Retry-After", "")
                time.sleep(3)
        time.sleep(min(int(wait) if wait.isdigit() else 30, 45))
    sys.exit("Commons keeps refusing (HTTP 429): try again later")


def text(v):
    v = html.unescape(re.sub(r"<[^>]+>", " ", v or ""))
    return re.sub(r"\s+", " ", v).strip()


def field(page, key):
    """The table cell that follows the template cell <td id="fileinfotpl_key">."""
    m = re.search(r'id="fileinfotpl_%s"[^>]*>.*?</t[dh]>\s*<td[^>]*>(.*?)</td>' % key, page, re.S)
    return text(re.sub(r"<(style|script).*?</\1>", " ", m.group(1), flags=re.S)) if m else ""


def who(v):
    """The author field without the boilerplate of Commons."""
    m = re.search(r"No machine-readable author provided\.?\s*(.+?) assumed", v)
    v = m.group(1) if m else v
    return "unknown author" if re.fullmatch(r"((unknown|anonymous)( author)?[ .]*)+", v, re.I) else v


def info(title):
    title = title if title.startswith("File:") else "File:" + title
    url = WIKI + urllib.parse.quote(title.replace(" ", "_"), safe=":()',!-._")
    try:
        page = fetch(url).decode("utf8", "replace").replace("&#95;", "_")
    except urllib.error.HTTPError as e:
        sys.exit("%s: HTTP %d (check the exact name)" % (url, e.code))
    m = re.search(r'class="fullImageLink"[^>]*>.*?<a href="(https://upload\.wikimedia\.org/[^"?]+)', page, re.S)
    if not m:
        sys.exit("no picture on %s" % url)
    # Wikimedia asks clients to take its ready-made sizes: the smallest one offered of 1600 px or more, else the original
    base = m.group(1).rsplit("/", 1)[1]
    sizes = [(int(w), u) for u, n, w in re.findall(r'(https://[a-z]+\.wikimedia\.org/[^"?\s]*/thumb/[^"?\s]*/([^"?\s/]+)/(?:[a-z0-9]+-)*(\d+)px-[^"?\s]+)', page) if n == base]
    small = min([x for x in sizes if x[0] >= 1600], default=(0, m.group(1)))[1]
    names = list(dict.fromkeys(text(x) for x in re.findall(r'class="licensetpl_short"[^>]*>(.*?)</span>', page, re.S)))
    good = [x for x in names if OK.match(x) and not NO.search(x)]
    cc = [x for x in good if re.match(r"cc[ -]by", x, re.I)]     # a photographer's licence goes before the object's
    size = re.search(r"([\d,]+ × [\d,]+) pixels, file size", text(page[page.find("mw-filepage-resolutioninfo"):][:6000]))
    return {"title": title.replace("_", " "), "page": url, "url": small, "size": size.group(1) if size else "?",
            "licence": (cc or good or names or ["none found"])[0], "all": ", ".join(names), "ok": bool(good),
            "author": who(field(page, "aut")), "date": field(page, "date"), "desc": field(page, "desc"),
            "credit": field(page, "src")}


def tidy(a):
    """An author field from a CREDITS file as it is printed: no boilerplate of Commons, no bracket left open."""
    a = re.sub(r"creator_role QS:\S+|\s+\d\d:\d\d, .*|\s+Note: .*|(?<=\()\s*, |^-+ ", "", a)
    a = re.split(r"\s+(?:Alternative names|Description\b|Details on|date QS)|\s*\( ?(?:talk|fl ?\.) ?", a)[0]
    a = re.sub(r"^(?:(?:English|Nederlands|user|User)\s*:\s*|printing : )+", "", a.strip())
    a = re.sub(r"^(.+?) \1$", r"\1", a)
    if a.count("(") > a.count(")"):
        head, tail = a.rsplit("(", 1)
        a = a + ")" if re.fullmatch(r"-?\d{4}\s*-?\s*(?:\d{4})?", tail.strip()) else head
    a = re.sub(r"\s*\((?:uploader|author)\)", "", a)
    a = re.sub(r"\((\d{4})\s*-\s*(\d{4})\)", r"(\1--\2)", a)
    a = a.strip(" ,;:/")
    return "unknown author" if re.fullmatch(r"unknown (?:author|artist|photographer)?.*not provided|unknown( artist)?", a, re.I) else a or "author on the file page"


def latin(s, n=70):
    """What pdflatex can print; an author in another script falls back on the file page."""
    keep = "".join(c for c in unicodedata.normalize("NFC", s) if ord(c) < 0x17F or c in "–—’").strip(" ,;()")
    if len(keep) < 0.6 * len(s.strip()) or not keep:
        return "author on the file page" if s.strip() else "unknown author"
    keep = keep.replace("—", "-").replace("–", "-").replace("’", "'")
    return keep if len(keep) <= n else keep[:n].rsplit(" ", 1)[0]


def tex(s):
    s = re.sub(r"([&%$#_{}])", r"\\\1", s.replace("\\", " ").replace("~", " ").replace("^", " "))
    return re.sub(r'"([^"]*)"', r"``\1''", s).replace('"', "")


def short(i):
    lic = "public domain" if re.match(r"(public domain|pd|no restr)", i["licence"], re.I) else i["licence"]
    if lic == "public domain":
        return "Wikimedia Commons, public domain."
    return "%s, Wikimedia Commons, %s." % (tex(latin(i["author"])), tex(lic))


def show(i):
    for k in ("title", "page", "size", "licence", "all", "author", "date", "desc", "credit"):
        print("%-8s %s" % (k, i[k][:500]))
    print("usable  ", "yes" if i["ok"] else "NO (licence)")


def rows(b):
    out = []
    for f in sorted(glob.glob("images/book%s/CREDITS-*.md" % b)):
        for ln in open(f, encoding="utf8"):
            c = [x.strip() for x in ln.strip().strip("|").split("|")]
            if ln.startswith("| ") and len(c) == 6 and c[0] not in ("file", "---"):
                out.append(c)
    return out


def main(a):
    if len(a) == 2 and a[0] == "--category":
        c = a[1] if a[1].startswith("Category:") else "Category:" + a[1]
        try:
            page = fetch(WIKI + urllib.parse.quote(c.replace(" ", "_"), safe=":()',!-._")).decode("utf8", "replace")
        except urllib.error.HTTPError as e:
            sys.exit("%s: HTTP %d" % (c, e.code))
        for kind in ("Category", "File"):
            found = dict.fromkeys(re.findall(r'href="/wiki/(%s:[^"?#]+)"' % kind, page))
            for f in found:
                f = html.unescape(urllib.parse.unquote(f)).replace("_", " ")
                if f != c and not re.search(r"\.(ogg|webm|pdf|djvu|stl|mp3|wav|ogv|oga|svg)$", f, re.I):
                    print(f)
        return 0
    if len(a) == 2 and a[0] == "--info":
        show(info(a[1]))
        return 0
    if len(a) == 4 and a[0] == "--get":
        m = re.fullmatch(r"(\d)([ABCM])", a[2])
        if not m or not re.fullmatch(r"[a-z0-9-]+", a[3]):
            sys.exit("usage: --get 'File:...' 3B <stem of lower-case letters, digits and hyphens>")
        b, t = m.groups()
        i = info(a[1])
        show(i)
        if not i["ok"]:
            sys.exit("refused: licence %r" % i["licence"])
        dest = "images/book%s/%s.jpg" % (b, a[3])
        if os.path.exists(dest):
            sys.exit("%s exists" % dest)
        with tempfile.TemporaryDirectory() as tmp:
            # with its extension: without it ffmpeg can stop at the small preview inside a camera's JPEG
            raw = os.path.join(tmp, "in" + os.path.splitext(urllib.parse.urlsplit(i["url"]).path)[1].lower())
            open(raw, "wb").write(fetch(i["url"]))
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-frames:v", "1", "-vf",
                            "scale='min(1600,iw)':-2", "-q:v", "3", "-pix_fmt", "yuvj420p", dest], check=True)
        full = int((re.match(r"[\d,]+", i["size"]) or ["0"])[0].replace(",", ""))
        got = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", dest],
                                 capture_output=True, text=True).stdout.strip().split(",")[0] or 0)
        dims = [int(x.replace(",", "")) for x in re.findall(r"[\d,]+", i["size"])]
        now = [int(x) for x in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", dest],
                                              capture_output=True, text=True).stdout.strip().split(",")[:2]]
        if len(dims) == 2 and abs(now[0] / now[1] - dims[0] / dims[1]) > 0.05 * dims[0] / dims[1]:
            os.remove(dest)
            sys.exit("saved picture is %s, the file page says %s: turned or cut, not kept" % (now, dims))
        if got < min(full, 1600) * 0.9:
            os.remove(dest)
            sys.exit("saved picture is %d px wide, the file has %d: not kept" % (got, full))
        log = "images/book%s/CREDITS-%s.md" % (b, t)
        new = not os.path.exists(log)
        with open(log, "a", encoding="utf8") as f:
            if new:
                f.write("# Photograph credits, Book %s, third %s (written by tools/commons_image.py)\n\n"
                        "| file | title | author | licence | page | accessed |\n|---|---|---|---|---|---|\n" % (b, t))
            f.write("| %s | %s | %s | %s | %s | %s |\n" % (os.path.basename(dest), *(x.replace("|", "/") for x in (
                i["title"], latin(i["author"]), i["licence"], i["page"])), date.today().isoformat()))
        print("\nsaved   %s (%d kB)\ncredit  %s" % (dest, os.path.getsize(dest) // 1000, short(i)))
        return 0
    if len(a) == 2 and a[0] == "--credits":
        b, rs = a[1], rows(a[1])
        L = ["%% Written by tools/commons_image.py --credits %s from images/book%s/CREDITS-*.md; do not edit by hand." % (b, b),
             "\\chapter*{Image Credits}", "",
             "The maps, timelines, diagrams and charts in this book are original. Scenes marked \\emph{Reconstruction} were made with",
             "an image generator and show how a place or an event may have looked; they are not evidence."]
        if rs:
            L += ["", "The photographs come from Wikimedia Commons. Each keeps its own licence.", "",
                  "\\begin{itemize}\\footnotesize\\raggedright"]
            for f, title, author, lic, page, _ in rs:
                name = latin(re.sub(r"^File:|\.\w{3,4}$", "", title), 90)
                name += ")" * (name.count("(") - name.count(")"))  # latin() strips a closing bracket at the end
                if name.startswith(("author on", "unknown")):
                    name = f[:-4].replace("-", " ")
                L.append("\\item %s. %s; %s. \\href{%s}{File page}." % (
                    tex(name if max(map(ord, name)) < 0x17F else latin(name)), tex(tidy(latin(author))), tex(lic), page.replace("%", "\\%").replace("#", "\\#")))
            L.append("\\end{itemize}")
        open("frontmatter/image-credits-book%s.tex" % b, "w", encoding="utf8").write("\n".join(L) + "\n")
        print("%d credits" % len(rs))
        return 0
    if len(a) == 2 and a[0] == "--check":
        have = {os.path.basename(p) for p in glob.glob("images/book%s/*.jpg" % a[1])}
        listed = [r[0] for r in rows(a[1])]
        bad = ["CC licence without an author: " + r[0] for r in rows(a[1])
               if re.match(r"cc[ -]by", r[3], re.I) and re.search(r"unknown|machine-readable|on the file page", r[2], re.I)] + \
              ["no credit row: " + x for x in sorted(have - set(listed))] + \
              ["row without file: " + x for x in sorted(set(listed) - have)] + \
              ["two rows: " + x for x in sorted({x for x in listed if listed.count(x) > 1})]
        print("\n".join(bad + ["photographs of Book %s: %d, %d problem(s)" % (a[1], len(have), len(bad))]))
        return 1 if bad else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
