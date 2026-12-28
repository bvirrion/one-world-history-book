"""Chapter 4: wheat bought by a month's unskilled wage (computed from cited wages and prices); settled area on the lower Diyala plain."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "wages").drop(columns=["ledger"])
    d["wheat_kg"] = (d["wage"] / d["wheat"]).round(0).astype(int)
    for city, name in (("Fustat", "wages_fustat"), ("Baghdad", "wages_baghdad")):
        write_table(d[d["city"] == city][["year", "wage", "wheat", "wheat_kg"]].reset_index(drop=True), __file__, name)
    s = load_cited(__file__, "diyala").drop(columns=["ledger"])
    s.insert(0, "pos", range(1, len(s) + 1))
    write_table(s, __file__, "diyala")
