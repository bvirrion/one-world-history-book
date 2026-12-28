"""Chapter 1: how much a silence weighs. If each of n writers who knew of a thing would mention it with probability q, all are
silent by chance with probability (1 - q)^n. A calculation, no data."""
import pandas as pd

from figout import write_table

Q = {"q10": 0.1, "q30": 0.3, "q50": 0.5, "q80": 0.8}


def silence(n_max=10):
    rows = [{"n": n, **{k: 100 * (1 - q) ** n for k, q in Q.items()}} for n in range(0, n_max + 1)]
    return pd.DataFrame(rows)


if __name__ == "__main__":
    write_table(silence(), __file__, "silence")
