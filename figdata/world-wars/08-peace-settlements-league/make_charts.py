"""Share of the inhabitants whose mother tongue was not that of the state (censuses, after Rothschild)."""
from cited import load_cited
from figout import write_table


def minorities():
    d = load_cited(__file__, "minorities")[["state", "share"]]
    d.insert(0, "pos", range(len(d), 0, -1))
    return d[["pos", "share"]].astype(float)


if __name__ == "__main__":
    write_table(minorities(), __file__, "minorities")
