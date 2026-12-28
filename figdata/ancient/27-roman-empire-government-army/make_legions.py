"""The 25 legions of AD 23 by place of garrison (Tacitus, Annals 4.5)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "legions")
    d["legions"] = d.legions.astype(int)
    assert d.legions.sum() == 25
    d["y"] = range(len(d), 0, -1)
    write_table(d[["y", "area", "legions"]], __file__, "legions")
