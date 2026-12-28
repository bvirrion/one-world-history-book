"""Charts of chapter 27: Pegolotti's stages in days, and the horses of the relay by province (Yuan History, juan 101)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "stages").drop(columns="ledger")
    d["pos"] = range(len(d), 0, -1)
    write_table(d[["pos", "days"]], __file__, "stages")
    h = load_cited(__file__, "horses").drop(columns="ledger")
    h["pos"] = range(len(h), 0, -1)
    write_table(h[["pos", "horses", "stations"]], __file__, "horses")
