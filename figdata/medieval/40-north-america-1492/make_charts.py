"""Chapter 40: when the towns stood (years from the ledger rows named), and shares of the dead with deadly or visible wounds."""
from pathlib import Path

SPANS = [  # name, from, to ; ledger rows med:na-chaco, med:na-mv, med:na-hohokam, med:na-cahokia/-cah-count, med:na-iroq
    ("Chaco: great houses", 850, 1130), ("Cahokia: town with mounds", 1050, 1350), ("Mesa Verde: cliff dwellings", 1180, 1300),
    ("Sonoran Desert: platform mounds", 1100, 1450)]
WOUNDS = [("California; 6278 people; wounds of points or blades", 7.4), ("Illinois; 264 graves; adults who died by violence", 33), ("Crow Creek; share of the village killed", 60)]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "out"
    out.mkdir(exist_ok=True)
    (out / "spans.csv").write_text("name,start,end,length\n" + "".join("%s,%d,%d,%d\n" % (n, a, b, b - a) for n, a, b in SPANS))
    (out / "wounds.csv").write_text("place,share\n" + "".join("%s,%s\n" % w for w in WOUNDS))
