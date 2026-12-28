"""People counted in Domesday Book, 1086, in five groups, thousands."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "domesday")
    d["people"] = d["people"].astype(float)
    g = d.groupby("group", sort=False)["people"].sum().reset_index()
    g["row"] = range(1, len(g) + 1)
    g["thousands"] = (g.people / 1000).round(0)
    assert list(g.group) == ["villagers", "cottagers", "free", "slaves", "lords"]
    write_table(g[["row", "thousands"]], __file__, "domesday")
