"""Deaths in a hundred cases of smallpox, caught or given: Nettleton 1722, Boylston 1726, Jurin 1724 (counts of the time)."""
from cited import load_cited
from figout import write_table

NATURAL = {"England": "England 1722", "Boston": "Boston 1721", "Letters": "Letters to Jurin"}
GIVEN = {"Boston2": "Boston 1721", "Letters2": "Letters to Jurin", "Halifax2": "Halifax 1722"}

if __name__ == "__main__":
    d = load_cited(__file__, "inoculation")
    d["rate"] = (100 * d["dead"] / d["cases"]).round(1)
    d["y"] = range(len(d), 0, -1)
    assert d[d.place.isin(NATURAL)]["rate"].min() > 6 * d[d.place.isin(GIVEN)]["rate"].max()
    write_table(d[d.place.isin(NATURAL)][["y", "rate"]], __file__, "natural")
    write_table(d[d.place.isin(GIVEN)][["y", "rate"]], __file__, "given")
