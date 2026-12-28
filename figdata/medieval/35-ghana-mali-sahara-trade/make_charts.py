"""Chapter 35: price of a camel load of salt along the road, 1352 (Ibn Battuta IV, 378)."""
from pathlib import Path

ROWS = [("Walata", 8, 10), ("Mali, usual price", 20, 30), ("Mali, highest", 40, 40)]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "out" / "salt.csv"
    out.parent.mkdir(exist_ok=True)
    out.write_text("place,low,extra\n" + "".join("%s,%d,%d\n" % (n.replace(",", ";"), a, b - a) for n, a, b in ROWS))
