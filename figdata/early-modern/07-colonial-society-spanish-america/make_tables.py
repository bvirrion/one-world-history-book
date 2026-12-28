"""The mitayos of Potosí, and the people of New Spain about 1803 according to Humboldt."""
from cited import load_cited
from figout import write_table


def mitayos():
    return load_cited(__file__, "mitayos").drop(columns=["ledger"])


def newspain():
    d = load_cited(__file__, "newspain").drop(columns=["ledger", "group"])
    d["row"] = range(len(d), 0, -1)
    return d


if __name__ == "__main__":
    write_table(mitayos(), __file__, "mitayos")
    write_table(newspain(), __file__, "newspain")
