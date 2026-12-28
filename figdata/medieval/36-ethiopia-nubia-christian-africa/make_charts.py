"""Chapter 36: non-Muslims in Egypt, per cent (Saleh 2018: villages with a church 1200 and 1500; census 1848-1868)."""
from pathlib import Path

ROWS = [("641", 100), ("1200", 16), ("1500", 3), ("1848--68", 7)]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "out" / "egypt.csv"
    out.parent.mkdir(exist_ok=True)
    out.write_text("year,share\n" + "".join("%s,%d\n" % r for r in ROWS))
