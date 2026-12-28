"""Chapter 39: the last date carved in stone in seventeen cities (Gill and others 2007, Table 2; Tonina from their text)
and the four droughts whose dates are printed by James and others 2025 (stalagmite Tzab06-1, record 871-1021, error 6 years).
Chichen Itza is left out: Table 2 has 890, but James and others know a last date of 998."""
from pathlib import Path

LAST = [("Naachtun", 761), ("Yaxha", 793), ("Palenque", 799), ("Yaxchilan", 808), ("Piedras Negras", 810), ("Copan", 820), ("Naranjo", 820),
        ("Oxpemul", 830), ("Machaquila", 841), ("Ucanal", 849), ("Caracol", 859), ("Tikal", 869), ("Ceibal", 889), ("Uaxactun", 889),
        ("Uxmal", 906), ("Tonina", 909), ("Calakmul", 909)]
DROUGHTS = [(893, 897), (899, 905), (912, 916), (929, 942)]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "out"
    out.mkdir(exist_ok=True)
    (out / "last.csv").write_text("city,year\n" + "".join("%s,%d\n" % r for r in LAST))
    (out / "droughts.csv").write_text("start,end\n" + "".join("%d,%d\n" % r for r in DROUGHTS))
    before = sum(y < 871 for _, y in LAST)
    print("cities whose last date is older than the cave record:", before, "of", len(LAST))
