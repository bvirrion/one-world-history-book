"""Output per person on Soviet territory, 1913-1940 (Maddison), and famine losses by region (Levchuk and others)."""
from cited import load_cited
from econdata import maddison
from figout import write_table


def income():
    m = maddison()
    m = m[(m.iso3 == "SUN") & m.year.between(1913, 1940)]
    return m[["year", "gdppc"]].dropna().round(0).reset_index(drop=True)


def losses():
    """Rows numbered from below, the highest loss at the top."""
    d = load_cited(__file__, "losses")[["region", "rate"]].copy()
    d["rate"] = d.rate.astype(float)
    d = d.sort_values("rate").reset_index(drop=True)
    d.insert(0, "row", range(1, len(d) + 1))
    return d[["row", "rate"]]


if __name__ == "__main__":
    write_table(income(), __file__, "income")
    write_table(losses(), __file__, "losses")
