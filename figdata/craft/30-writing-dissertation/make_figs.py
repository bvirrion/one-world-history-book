"""Chapter 30 of Book 9: what people took the sound of Krakatoa for. src/table9.csv: the 99 entries of Table IX of the
Royal Society's report (1888, pp. 80-88), coded by us; src/java.csv: Verbeek's list (1886, pp. 342-347);
src/ceylon.csv: answers about noise in the Surveyor-General's report (same volume, pp. 116-124) and Table IX."""
from pathlib import Path

import numpy as np
import pandas as pd
from atlas import Map

KRAKATOA = (-6.10, 105.42)
SRC = Path(__file__).parent / "src"
NAMED = {"guns", "ship", "attack", "blasting", "thunder", "volcano or guns"}


def table9():
    return pd.read_csv(SRC / "table9.csv")


def java():
    d = pd.read_csv(SRC / "java.csv")
    d["km"] = [miles((a, b), (c, e)) * 1.609344 for a, b, c, e in zip(d.lat, d.lon, d.mlat, d.mlon)]
    d["km_krakatoa"] = [miles(KRAKATOA, (a, b)) * 1.609344 for a, b in zip(d.lat, d.lon)]
    return d


MARK = {
    "none": "\\draw[black!55, fill=white] ({x},{y}) circle[radius=1.5pt];",
    "guns": "\\fill[orange!80!black] ({x},{y}) circle[radius=1.9pt];",
    "ship": "\\node[regular polygon, regular polygon sides=3, fill=omDef, inner sep=1.25pt] at ({x},{y}) {{}};",
    "attack": "\\node[diamond, fill=omThm, inner sep=1.5pt] at ({x},{y}) {{}};",
    "other": "\\fill[omMeth] ({x},{y}) ++(-1.8pt,-1.8pt) rectangle ++(3.6pt,3.6pt);",
    "arrow": "\\draw[omThm, thick, -{{Stealth[length=1.7mm]}}] ({x},{y})--({u},{v});",
    "town": "\\fill[black!85] ({x},{y}) circle[radius=1.4pt];",
    "yes": "\\fill[orange!80!black] ({x},{y}) circle[radius=2.3pt];",
    "no": "\\draw[black, thick, fill=white] ({x},{y}) circle[radius=2.2pt];",
}


def marks(rows, kind):
    """TikZ marks in degrees, one line a place, from the coded tables."""
    return "".join(MARK[kind].format(x=r[0], y=r[1], u=r[2] if len(r) > 2 else "", v=r[3] if len(r) > 2 else "") + "\n"
                   for r in rows.itertuples(index=False))


def put(name, text):
    out = Path(__file__).parent / "out" / f"{name}.tex"
    out.write_text("% written by make_figs.py\n" + text)


def ceylon():
    return pd.read_csv(SRC / "ceylon.csv")


def miles(p, q):
    """Great circle in English miles (radius 3959)."""
    a, b, c, d = map(np.radians, (*p, *q))
    h = np.sin((c - a) / 2) ** 2 + np.cos(a) * np.cos(c) * np.sin((d - b) / 2) ** 2
    return 3959 * 2 * np.arcsin(np.sqrt(h))


def bands(d):
    d = d.assign(band=pd.cut(d.miles, [0, 500, 1000, 1500, 3000], labels=["0-500", "500-1000", "1000-1500", "1500-3000"]))
    d["kind"] = d.answer.where(d.answer.isin(["ship", "attack", "guns", "none"]), "other")
    return d.pivot_table(index="band", columns="kind", values="id", aggfunc="count", fill_value=0, observed=False)


if __name__ == "__main__":
    t = table9().dropna(subset=["lat"])
    txt = ""
    for kind, keep in {"none": ["none"], "guns": ["guns"], "other": ["blasting", "thunder", "unknown", "volcano or guns"],
                       "ship": ["ship"], "attack": ["attack"]}.items():
        txt += marks(t[t.answer.isin(keep)][["lon", "lat"]], kind)
    put("ocean_marks", txt)
    Map(60, 138, -34, 18, width=13.2).land().save(__file__, "ocean")
    Map(105, 115, -9.0, -5.6, width=16.2).land().save(__file__, "java")
    d = java()
    put("java_marks", marks(d[["lon", "lat", "mlon", "mlat"]], "arrow") + marks(d[["lon", "lat"]], "town"))
    c = ceylon()
    put("ceylon_marks", "".join(marks(c[c.answer == a][["lon", "lat"]], a) for a in ("yes", "no")))
    k = Map(78.4, 83.3, 5.7, 10.1, width=8.1).land()
    k.scalebar(100, "ne")
    k.save(__file__, "ceylon")
