"""Charts of chapter 41: nuclear tests a year, 1945 to 1991; parts on one chip, 1964 to 1989."""
from cited import load_cited
from figout import write_table


def tests():
    return load_cited(__file__, "tests")


def chips(kind):
    d = load_cited(__file__, "chips")
    return d[d.kind == kind][["year", "parts"]].sort_values("year").reset_index(drop=True)


if __name__ == "__main__":
    write_table(tests().drop(columns=["ledger"], errors="ignore"), __file__, "tests")
    write_table(chips("memory"), __file__, "memory", float_format="%.0f")
    write_table(chips("processor"), __file__, "processor", float_format="%.0f")
