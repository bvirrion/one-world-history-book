"""Executions for religion in England by year: Mary I (Freeman 2005) and Elizabeth I (Pollen 1909)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    for name, total in (("mary", 284), ("elizabeth", 186)):
        d = load_cited(__file__, name)
        assert int(d["n"].sum()) == total
        write_table(d[["year", "n"]], __file__, name)
