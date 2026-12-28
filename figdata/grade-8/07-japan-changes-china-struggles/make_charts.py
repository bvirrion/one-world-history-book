"""Chapter 47 of Book 1: income per person in Japan and China, 1850-1913 (Maddison Project Database 2023)."""
from econdata import maddison
from figout import write_table


def income(iso):
    d = maddison([iso], since=1850, until=1913).dropna(subset=["gdppc"])
    return d[["year", "gdppc"]]


if __name__ == "__main__":
    write_table(income("JPN"), __file__, "japan")
    write_table(income("CHN"), __file__, "china")
