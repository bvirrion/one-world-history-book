"""Chart of chapter 27: yearly return on buying a spinning jenny, recomputed from Allen's inputs."""
import pandas as pd
from cited import load_cited
from figout import write_table

DAYS, LIFE, UPKEEP = 250, 10, 0.10


def saving(price, wage, part_day=0.4, output=3):
    """Money saved in a year: labour saved, less upkeep."""
    return wage * DAYS * part_day * (1 - 1 / output) - UPKEEP * price


def rate(price, wage, part_day=0.4, output=3):
    """Yearly rate at which ten equal savings are worth the price today, in per cent."""
    s = saving(price, wage, part_day, output)
    lo, hi = -0.9, 3.0
    for _ in range(200):
        mid = (lo + hi) / 2
        worth = sum(s / (1 + mid) ** t for t in range(1, LIFE + 1))
        lo, hi = (mid, hi) if worth > price else (lo, mid)
    return round(100 * lo, 1)


def returns():
    d = load_cited(__file__, "jenny").set_index("country")
    rows = []
    for i, output in enumerate((2, 3, 4)):
        for j, part in enumerate((0.3, 0.4, 0.5)):
            rows.append({"x": 4 * i + j + 1, "output": output, "part": round(100 * part),
                         "england": rate(d.loc["England", "price"], d.loc["England", "wage"], part, output),
                         "france": rate(d.loc["France", "price"], d.loc["France", "wage"], part, output)})
    return pd.DataFrame(rows)


if __name__ == "__main__":
    write_table(returns(), __file__, "returns")
