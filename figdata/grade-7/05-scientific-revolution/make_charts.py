"""Distance from the Sun (Kepler's figures) and time of one round, Earth = 1, with the curve T*T = d*d*d."""
import pandas as pd

from cited import load_cited
from figout import write_table


def planets():
    return load_cited(__file__, "planets")[["planet", "dist", "period"]]


def law():
    x = [i / 4 for i in range(0, 41)]
    return pd.DataFrame({"dist": x, "period": [round(v ** 1.5, 4) for v in x]})


if __name__ == "__main__":
    write_table(planets(), __file__, "planets")
    write_table(law(), __file__, "law")
