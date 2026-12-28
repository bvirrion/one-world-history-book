"""Silver taken from the Persian kings, beside a year's revenue of Ptolemy II (thousands of talents)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "treasure")
    d["thousands"] = d.thousands.astype(float)
    assert len(d) == 4
    d.insert(0, "row", range(1, 5))
    write_table(d[["row", "thousands"]], __file__, "treasure")
