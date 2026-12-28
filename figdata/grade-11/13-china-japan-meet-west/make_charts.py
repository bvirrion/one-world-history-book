"""Charts of chapter 27 of Book 2: income per person in Japan and China (Maddison Project Database 2023); children at school in Japan."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def income(iso):
    d = maddison([iso], since=1850, until=1913).dropna(subset=["gdppc"])
    return d[["year", "gdppc"]]


def attend():
    d = load_cited(__file__, "attend")
    d["year"] = d["label"].str.replace("year ", "").astype(int)
    return d[["year", "boys", "girls"]]


if __name__ == "__main__":
    write_table(income("JPN"), __file__, "japan")
    write_table(income("CHN"), __file__, "china")
    write_table(attend(), __file__, "attend")
