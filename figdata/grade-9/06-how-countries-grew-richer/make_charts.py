"""Chapter 53 of Book 1: output per person 1950-1990 (Maddison Project Database 2023) and its growth in 40 years."""
from econdata import maddison
from figout import write_table

LINES = {"ITA": "italy", "SUN": "soviet", "KOR": "korea", "CHN": "china", "GHA": "ghana"}


def lines():
    d = maddison(isos=list(LINES), since=1950, until=1990)
    return d.pivot(index="year", columns="iso3", values="gdppc").rename(columns=LINES)[list(LINES.values())].round(0).reset_index()


def multiples():
    """Output per person in 1990 as a multiple of that of 1950, for every country with both figures."""
    d = maddison()
    p = d[d.year.isin([1950, 1990])].pivot(index="iso3", columns="year", values="gdppc").dropna()
    return (p[1990] / p[1950]).sort_values()


if __name__ == "__main__":
    write_table(lines(), __file__, "lines")
