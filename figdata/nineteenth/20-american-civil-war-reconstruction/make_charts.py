"""Chapter 20 of Book 6: the cotton crop 1860-1880; illiteracy 1870-1910."""
import pandas as pd
from cited import load_cited
from figout import write_table


def cotton():
    d = load_cited(__file__, "cotton")
    return pd.DataFrame([(y, round(float(d.loc[0, f"y{y}"]) / 1e6, 3)) for y in range(1860, 1881)], columns=["year", "bales"])


def illiteracy():
    d = load_cited(__file__, "illiteracy")
    return pd.DataFrame([(y, float(d.loc[0, f"b{y}"]), float(d.loc[0, f"w{y}"])) for y in range(1870, 1920, 10)],
                        columns=["year", "black", "white"])


if __name__ == "__main__":
    write_table(cotton(), __file__, "cotton")
    write_table(illiteracy(), __file__, "illiteracy")
