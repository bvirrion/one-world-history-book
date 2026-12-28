"""Military dead by country, and the British estimate of German casualties by year."""
from cited import load_cited
from figout import write_table


def dead():
    d = load_cited(__file__, "dead").drop(columns="ledger")
    d["dead"], d["share"] = d.dead.astype(float), d.share.astype(float)
    d.insert(0, "pos", range(len(d), 0, -1))
    return d[["pos", "dead", "share"]]


def german():
    """Millions of men."""
    d = load_cited(__file__, "german").drop(columns="ledger")
    d["gross"], d["lost"] = d.gross.astype(float) / 1e6, d.lost.astype(float) / 1e6
    d.insert(0, "pos", range(1, len(d) + 1))
    return d[["pos", "gross", "lost"]]


if __name__ == "__main__":
    write_table(dead(), __file__, "dead")
    write_table(german(), __file__, "german")
