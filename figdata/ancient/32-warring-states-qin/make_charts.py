"""Chapter 32: enemies killed (Changping: killed or taken) in Qin's victories, as reported in the Shiji."""
from cited import load_cited
from figout import write_table


def heads():
    d = load_cited(__file__, "heads").sort_values("year", ascending=False).reset_index(drop=True)
    d["pos"] = range(1, len(d) + 1)
    d["thousands"] = d.heads / 1000
    return d


if __name__ == "__main__":
    write_table(heads()[["pos", "year", "thousands"]], __file__, "heads")
