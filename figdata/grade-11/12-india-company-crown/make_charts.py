"""Charts of chapter 26 of Book 2: share of imported cloth in the cloth used in India; home charges of 1902-03."""
from cited import load_cited
from figout import write_table


def cloth():
    c = load_cited(__file__, "cloth")
    c["year"] = c["label"].str.replace("year ", "").astype(int)
    c["share"] = (100 * c["imported"] / (c["home"] + c["imported"])).round(1)
    return c[["year", "share"]]


def home():
    h = load_cited(__file__, "home")
    h["rank"] = range(len(h), 0, -1)
    return h[["rank", "amount"]]


if __name__ == "__main__":
    write_table(cloth(), __file__, "cloth")
    write_table(home(), __file__, "home")
