"""Charts of chapter 28 of Book 2: palm produce shipped from Lagos (Geary 1927); unpaid labour as a share of French colonial budgets."""
from cited import load_cited
from figout import write_table


def lagos():
    d = load_cited(__file__, "lagos")
    d["year"] = d["label"].str.replace("year ", "").astype(int)
    for c in ("kernels", "oil"):
        d[c] = [round(float(v) / 1000, 2) if v else float("nan") for v in d[c]]
    return d[["year", "kernels", "oil"]]


def labour():
    d = load_cited(__file__, "labour")
    d["share"] = d["share"].astype(int)
    return d[["colony", "share"]]


if __name__ == "__main__":
    d = lagos()
    write_table(d[["year", "kernels"]], __file__, "kernels")
    write_table(d[["year", "oil"]].dropna(), __file__, "oil")
    write_table(labour(), __file__, "labour")
