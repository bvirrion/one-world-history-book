"""Population of England 1086-1450 and Rogers's grain prices 1312-1323."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    for name in ("population", "prices"):
        write_table(load_cited(__file__, name).drop(columns=["ledger"]), __file__, name)
