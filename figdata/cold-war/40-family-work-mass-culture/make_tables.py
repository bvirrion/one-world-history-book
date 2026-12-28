"""Chapter 40: women's work, divorce and television sets."""
from cited import load_cited
from figout import write_table


def usmarital():
    return load_cited(__file__, "usmarital").drop(columns="ledger")


def divorce():
    return load_cited(__file__, "divorce").drop(columns="ledger")


def tv():
    return load_cited(__file__, "tv").drop(columns="ledger")


if __name__ == "__main__":
    write_table(usmarital(), __file__, "usmarital")
    write_table(divorce(), __file__, "divorce")
    write_table(tv(), __file__, "tv")
