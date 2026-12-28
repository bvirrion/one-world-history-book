"""Boyle's table of 1662: the space taken by a parcel of air and the pressure on it."""
from cited import load_cited
from figout import write_table


def boyle():
    return load_cited(__file__, "boyle").drop(columns=["ledger"])


if __name__ == "__main__":
    write_table(boyle(), __file__, "boyle")
