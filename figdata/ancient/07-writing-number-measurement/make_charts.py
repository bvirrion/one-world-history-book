"""What was written: archaic texts of Uruk and the school tablets of House F, Nippur, in per cent."""
from cited import load_cited
from figout import write_table


def written():
    d = load_cited(__file__, "written")
    d = d.replace("", "0").fillna("0")
    d["row"] = [2, 1]
    return d[["place", "accounts", "lists", "literature", "row"]]


if __name__ == "__main__":
    write_table(written(), __file__, "written")
