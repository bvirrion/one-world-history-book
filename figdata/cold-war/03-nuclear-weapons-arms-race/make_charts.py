"""Charts of chapter 3: nuclear tests per year 1945-1991 and the American stockpile 1962-1991."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    write_table(load_cited(__file__, "tests").drop(columns="ledger"), __file__, "tests")
    write_table(load_cited(__file__, "stockpile").drop(columns="ledger"), __file__, "stockpile")
    p = load_cited(__file__, "points").drop(columns="ledger")
    write_table(p[p.year < 1970][["year", "usa"]], __file__, "points_us")
    write_table(p[p.year > 1970][["year", "ussr"]], __file__, "points_ussr")
