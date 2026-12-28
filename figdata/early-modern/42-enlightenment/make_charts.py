"""Volumes of the Encyclopedie out by the end of each year for which the source gives a date."""
from cited import load_cited
from figout import write_table


def volumes():
    return load_cited(__file__, "encyclopedie").drop(columns="ledger")


def series(column):
    t = volumes()[["year", column]]
    return t[t[column].astype(str) != ""].astype(int)


if __name__ == "__main__":
    write_table(series("text"), __file__, "text")
    write_table(series("plates"), __file__, "plates")
