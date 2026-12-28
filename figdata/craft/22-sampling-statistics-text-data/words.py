"""Counting words in a few short texts: the script behind the tables of chapter 22."""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEXTS = ["usa-1776", "haiti-1804", "new-zealand-1835", "texas-1836", "liberia-1847",
         "ireland-1919", "korea-1919", "india-1930", "vietnam-1945", "israel-1948"]
GROUPS = {
    "right": {"right", "rights"},
    "free": {"free", "freedom", "liberty", "liberties"},
    "people": {"people", "peoples"},
    "god": {"god", "creator", "providence", "almighty", "divine"},
}


def words(text):
    """Words in small letters; an apostrophe or hyphen inside a word belongs to it."""
    text = text.lower().replace("\u2019", "'")
    return re.findall(r"[a-z]+(?:['-][a-z]+)*", text)


def load(name):
    return words((HERE / "src" / "texts" / f"{name}.txt").read_text(encoding="utf8"))


def count(ws, group):
    return sum(w in group for w in ws)


def per_thousand(ws, group):
    return 1000 * count(ws, group) / len(ws)


def shared(a, b, n=5):
    """Runs of n words of text a that also stand in text b, joined where they overlap."""
    known = {tuple(b[i:i + n]) for i in range(len(b) - n + 1)}
    hit = [False] * len(a)
    for i in range(len(a) - n + 1):
        if tuple(a[i:i + n]) in known:
            hit[i:i + n] = [True] * n
    runs, now = [], []
    for w, h in zip(a, hit):
        if h:
            now.append(w)
        elif now:
            runs.append(" ".join(now)); now = []
    if now:
        runs.append(" ".join(now))
    return runs


if __name__ == "__main__":
    us = load("usa-1776")
    for t in TEXTS:
        w = load(t)
        print(f"{t:18}{len(w):6}", *(f"{g} {count(w, s)} ({per_thousand(w, s):.1f})" for g, s in GROUPS.items()))
        if t != "usa-1776":
            r = shared(w, us)
            print("     ", sum(len(x.split()) for x in r), r)
