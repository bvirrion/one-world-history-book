"""Armies of the Xiongnu and the Han as Sima Qian gives them, in thousands."""
from cited import load_cited
from figout import write_table


def armies():
    d = load_cited(__file__, "armies")
    d["x"] = range(1, len(d) + 1)
    for c in ("xiongnu", "han"):
        d[c] = d[c].astype(int) // 1000
    return d[["year", "x", "xiongnu", "han"]]


if __name__ == "__main__":
    write_table(armies(), __file__, "armies")
