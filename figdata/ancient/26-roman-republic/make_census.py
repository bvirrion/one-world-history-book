"""Roman citizens registered at the census, 293 to 136 BC (Livy and the ancient summaries of his lost books)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "census")
    d["thousands"] = d.citizens.astype(int) / 1000
    d["year"] = d.year.astype(int)
    assert len(d) == 11 and d.year.is_monotonic_increasing
    write_table(d[["year", "thousands"]], __file__, "census")
