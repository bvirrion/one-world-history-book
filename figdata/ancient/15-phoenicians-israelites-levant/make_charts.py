"""Chapter 15: founding dates of the western settlements, as the ancient writers give them and as radiocarbon does (cited table)."""
from cited import load_cited
from figout import write_table


def founding():
    d = load_cited(__file__, "founding")
    n = len(d)
    d["pos"] = [n - i for i in range(n)]
    d["length"] = d.start - d.end
    return d


if __name__ == "__main__":
    d = founding()
    write_table(d[["pos", "start", "length"]], __file__, "carbon")
    w = d[d.writer.astype(str).str.strip().ne("") & d.writer.notna()]
    write_table(w[["pos", "writer"]], __file__, "writers")
