"""Greek ships at Salamis, city by city, after Herodotus."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "ships")
    d["ships"] = d["ships"].astype(int)
    d["row"] = range(1, len(d) + 1)
    assert d.ships.sum() == 366
    write_table(d[["row", "ships"]], __file__, "ships")
