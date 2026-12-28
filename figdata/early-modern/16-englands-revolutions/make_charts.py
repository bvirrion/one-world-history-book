"""Two small charts: the yearly income of the English government (Cambridge Modern History IV and V, Charles I in the
Encyclopaedia Britannica of 1911) and Petty's count of the losses of Ireland (Political Anatomy of Ireland, written 1672)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "income")
    d["pos"] = range(1, len(d) + 1)
    d["million"] = d["pounds"] / 1e6
    write_table(d[["pos", "million"]], __file__, "income")
    p = load_cited(__file__, "petty")
    p["pos"] = range(len(p), 0, -1)
    assert abs(p["thousand"].sum() - (1466 - 850)) <= 1  # the three causes add up to the whole loss
    write_table(p[["pos", "thousand"]], __file__, "petty")
