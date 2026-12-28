"""Reports of deadly crises in German places by stated cause, 1600-1650 (letters of Outram 2001, table 1, after Lammert 1890)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "reports")
    w = d[(d["year"] >= 1618) & (d["year"] <= 1648)]
    assert (int(w["hunger"].sum()), int(w["soldiers"].sum()), int(w["plague"].sum())) == (43, 9, 230)
    write_table(d[["year", "plague", "hunger", "soldiers", "other"]], __file__, "reports")
