"""Charts of chapter 38: opium shipped to China (cited table); population of China (cited table and Maddison)."""
from cited import load_cited
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    c = load_cited(__file__, "opium")
    c["thousand"] = c["chests"].astype(float) / 1000
    write_table(c[["year", "thousand"]], __file__, "opium")
    d = maddison(["CHN"], since=1820, until=1913).dropna(subset=["pop"])
    d["million"] = d["pop"] / 1000
    write_table(d[["year", "million"]], __file__, "people")
