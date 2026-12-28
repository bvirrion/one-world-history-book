"""Chapter 42: estimates of the people of the Andes or of the Inca Empire, in millions (ledger med:in-people-reset, med:in-people-koch,
med:in-people-mcewan, med:in-people-noack); beginning of Inca rule in the Upper Loa, two ways (med:in-loa, med:in-loa-trad)."""
from pathlib import Path

PEOPLE = [("Whole Andes: all estimates", 3.0, 33.8), ("Peru and Bolivia: Koch and others", 3, 14), ("Empire: McEwan", 6, 14), ("Empire: Noack", 6, 13)]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "out"
    out.mkdir(exist_ok=True)
    (out / "people.csv").write_text("who,start,end,length\n" + "".join("%s,%s,%s,%.1f\n" % (w, a, b, b - a) for w, a, b in reversed(PEOPLE)))
