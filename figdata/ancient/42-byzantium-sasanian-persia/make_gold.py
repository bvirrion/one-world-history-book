"""Gold: the reserve of 518, the fleet of 468 and the prices of peace with Persia, in thousands of Roman pounds."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "gold")
    d["order"] = range(1, len(d) + 1)
    d["thousands"] = d["pounds"] / 1000
    write_table(d[["order", "thousands"]], __file__, "gold")
