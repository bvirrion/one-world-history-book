"""American farm homes in 1919: how many out of a hundred had what (Ward 1920)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    f = load_cited(__file__, "farm")
    f["y"] = range(len(f), 0, -1)
    write_table(f[["y", "homes"]], __file__, "farm")
