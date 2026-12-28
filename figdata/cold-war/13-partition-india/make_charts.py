"""Two charts of cited numbers: religion by province in the census of 1941, and people moved under the armies in 1947."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "provinces").drop(columns="ledger")
    d["muslim"] /= 1e6
    d["other"] /= 1e6
    write_table(d, __file__, "provinces")
    e = load_cited(__file__, "evacuation").drop(columns="ledger")
    e["east"] /= 1e6
    e["west"] /= 1e6
    write_table(e, __file__, "evacuation")
