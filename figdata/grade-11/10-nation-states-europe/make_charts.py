"""Chapter 24 of Book 2: the peoples of the two halves of Austria-Hungary, in millions, 1900."""
from cited import load_cited
from figout import write_table


def peoples():
    d = load_cited(__file__, "peoples")
    for c in ("austria", "hungary"):
        d[c] = d[c].astype(float)
    assert (d["austria"] + d["hungary"]).is_monotonic_decreasing
    d["rank"] = range(len(d), 0, -1)
    return d[["rank", "austria", "hungary"]]


if __name__ == "__main__":
    write_table(peoples(), __file__, "peoples")
