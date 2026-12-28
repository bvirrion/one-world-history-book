"""Chapter 41: cloth tribute per payment (ledger med:az-tribute), estimates of the city's people (med:az-citypop, med:az-citypop-low),
and who the skulls were (med:az-skulls)."""
from pathlib import Path

TRIBUTE = [("Tochpan (Gulf coast)", 4240), ("Petlacalcatl (round the lake)", 4000), ("Acolhuacan (round the lake)", 4000), ("Quauhnahuac (south)", 3400),
           ("Cuetlaxtlan (Gulf coast)", 3360), ("Tochtepec (south-east)", 2800), ("Coayxtlahuacan (south)", 2000), ("Xoconochco (Pacific coast)", 0)]
CITY = [("Morgan", 30, 30), ("Nichols and Evans", 50, 50), ("Jim\\'enez", 75, 95), ("Sanders and Parsons", 100, 200), ("Calnek; Smith", 150, 200),
        ("Dodds Pennock", 250, 250), ("Orozco y Berra", 300, 300), ("Soustelle", 500, 1000)]

if __name__ == "__main__":
    out = Path(__file__).resolve().parent / "out"
    out.mkdir(exist_ok=True)
    (out / "tribute.csv").write_text("province,loads\n" + "".join("%s,%d\n" % r for r in reversed(TRIBUTE)))
    (out / "city.csv").write_text("who,start,end,length\n" + "".join("%s,%d,%d,%d\n" % (w, a, b, max(b - a, 6)) for w, a, b in reversed(CITY)))
    assert sum(v for _, v in TRIBUTE[1:3]) == 8000
