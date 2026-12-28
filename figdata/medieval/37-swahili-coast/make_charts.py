"""Chapter 37: average share of African ancestry in burials, per cent (Brielle and others 2023); the rest is Persian and Indian."""
from pathlib import Path

ROWS = [("Mtwapa", 57), ("Manda", 32), ("Songo Mnara", 67), ("Kilwa", 74)]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "out" / "ancestry.csv"
    out.parent.mkdir(exist_ok=True)
    out.write_text("site,african,asian\n" + "".join("%s,%d,%d\n" % (a, b, 100 - b) for a, b in ROWS))
