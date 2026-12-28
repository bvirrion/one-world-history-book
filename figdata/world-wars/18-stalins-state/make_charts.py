"""Sentences of the state security police by year (Memorial) and camp prisoners on 1 January (Zemskov)."""
from cited import load_cited
from figout import write_table


def sentences():
    """People sentenced and death sentences, in thousands."""
    d = load_cited(__file__, "sentences")[["year", "sentenced", "death"]].astype(int)
    d["other"] = d.sentenced - d.death
    for c in ("sentenced", "death", "other"):
        d[c] = (d[c] / 1000).round(2)
    return d


def camps():
    """Prisoners in the camps on 1 January, in thousands."""
    d = load_cited(__file__, "camps")[["year", "prisoners"]].astype(int)
    d["prisoners"] = (d.prisoners / 1000).round(1)
    return d


if __name__ == "__main__":
    write_table(sentences(), __file__, "sentences")
    write_table(camps(), __file__, "camps")
