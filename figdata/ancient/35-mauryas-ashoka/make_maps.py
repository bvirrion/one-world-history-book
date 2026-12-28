"""Chapter 35: the Maurya realm at 250 BC as Cliopatria draws it, and the places where edicts were found (list: Smith et al. 2016, figure 1)."""
from pathlib import Path

import pandas as pd
from atlas import Map

HERE = Path(__file__).parent


def sites():
    return pd.read_csv(HERE / "src" / "sites.csv")


if __name__ == "__main__":
    m = Map(60, 92, 5, 37, width=11.5).land().polity("Maurya Empire", -250, "mapA", 0.3)
    m.polity("Seleucid Empire", -250, "mapB", 0.35)
    m.rivers(["Indus", "Ganges"]).scalebar(500, "se").save(__file__, "realm")
    shape = {"rock": "circle[radius=1.5pt]", "pillar": "+(-1.6pt,-1.6pt) rectangle +(1.6pt,1.6pt)"}
    col = {"rock": "omThm!85!black", "pillar": "omDef!80!black"}
    lines = [rf"\fill[{col[s.kind]}] ({s.lon},{s.lat}) {shape[s.kind]};" for s in sites().itertuples()]
    (HERE / "out" / "sites.tex").write_text("\n".join(lines) + "\n")
