"""Chart of chapter 25: persons touched by Edward I, from Bloch's reading of the alms accounts; and the sums printed in the chapter."""
from cited import load_cited
from figout import write_table


def touch():
    d = load_cited(__file__, "touch").drop(columns=["ledger"], errors="ignore")
    d["x"] = [float(i) for i in range(1, len(d) + 1)]
    return d


def sons(end=600_000, start=70, generations=4):
    """Sons each man must have, who live to have sons, to go from `start` to `end` men."""
    return round((end / start) ** (1 / generations), 1)


def martyrs(palestine=92, share=16):
    return palestine * share


def holders(k=40, n=55):
    return round(100 * k / n)


if __name__ == "__main__":
    write_table(touch(), __file__, "touch")
