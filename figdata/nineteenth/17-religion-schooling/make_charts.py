"""Chapter 17 of Book 6: people unable to read and write; staff of the Protestant missions."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "illiteracy").drop(columns="ledger")
    for key, name in (("US other", "us-other"), ("US white", "us-white"), ("Italy", "italy")):
        write_table(d.loc[d.country == key, ["year", "pct"]], __file__, name)
    s = load_cited(__file__, "staff").drop(columns="ledger")
    p = s.pivot(index="group", columns="year", values="thousands")
    p = p.loc[["Lay men", "Single women", "Local ministers", "Ordained missionaries"]].reset_index()
    p.columns = ["group", "y1895", "y1907"]
    p.insert(0, "pos", range(1, len(p) + 1))
    write_table(p[["pos", "y1895", "y1907"]], __file__, "staff")
    r = load_cited(__file__, "religions").drop(columns="ledger")
    r = r.iloc[::-1].reset_index(drop=True)
    r["pos"] = range(1, len(r) + 1)
    write_table(r[["pos", "millions"]], __file__, "religions")
