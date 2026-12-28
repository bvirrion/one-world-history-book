"""GDP per person in four African economies, 1920-1939; what a labourer's wage bought in four towns."""
import pandas as pd
from cited import load_cited
from econdata import maddison
from figout import write_table

LANDS = ["ZAF", "GHA", "KEN", "NGA"]


def gdp():
    d = maddison(LANDS, 1920, 1939).pivot(index="year", columns="iso3", values="gdppc")
    return (d / 1000).reset_index()[["year"] + LANDS]


def wages():
    d = load_cited(__file__, "wages")
    towns = ["accra", "lagos", "nairobi", "zomba"]
    return pd.DataFrame({"x": range(1, 5), **{f"d{r.decade}": [float(r[t]) for t in towns] for _, r in d.iterrows()}})


if __name__ == "__main__":
    for c in LANDS:
        write_table(gdp()[["year", c]].dropna(), __file__, c.lower())
    write_table(wages(), __file__, "wages")
    write_table(pd.DataFrame({"x": [0.4, 4.6], "basket": [1, 1]}), __file__, "line")   # one basket, across the chart
