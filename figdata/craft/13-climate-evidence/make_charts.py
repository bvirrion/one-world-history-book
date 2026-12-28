"""Tables of Book 9, chapter 13: the harvest-date rule of Beaune, and waves made from chance."""
import numpy as np
import pandas as pd
from figout import write_table

A, B = 31.59, 0.061          # T = A - B * day of the year (Labbe and others, 2019, equation 5)
R, SD_T = 0.76, 0.87         # correlation 1659-2018, standard deviation of the thermometers
SE = SD_T * (1 - R ** 2) ** 0.5

DROUGHTS = [(893, 897), (899, 905), (912, 916), (929, 942)]   # James and others, 2025
RECORD = (871, 1021)


def rule(day):
    return A - B * np.asarray(day, float)


def covered(margin):
    """Share of the years of the record that lie within `margin` years of a long drought."""
    years = np.arange(RECORD[0], RECORD[1])
    hit = np.zeros(len(years), bool)
    for a, b in DROUGHTS:
        hit |= (years >= a - margin) & (years < b + margin)
    return hit.sum(), len(years)


def waves(n=400, window=25, seed=13):
    x = np.random.default_rng(seed).normal(0, 1, n)
    m = pd.Series(x).rolling(window, center=True).mean()
    return pd.DataFrame({"year": np.arange(1, n + 1), "value": x.round(3), "mean": m.round(4)})


if __name__ == "__main__":
    d = np.arange(220, 296)
    write_table(pd.DataFrame({"day": d, "t": rule(d).round(3), "lo": (rule(d) - SE).round(3), "hi": (rule(d) + SE).round(3)}),
                __file__, "rule")
    for name, days in (('dijon', [247, 278]), ('beaune1556', [229])):
        write_table(pd.DataFrame({"day": days, "t": rule(days).round(2)}), __file__, name)
    w = waves()
    write_table(w[["year", "value"]], __file__, "chance")
    write_table(w[["year", "mean"]].dropna(), __file__, "smooth")
    print("SE", round(SE, 2), "covered", covered(0), covered(6))
    for k in (229, 247, 258, 271, 278):
        print(k, round(float(rule(k)), 2))
    print(w["mean"].min(), w["mean"].max(), w.dropna().set_index("year")["mean"].iloc[::25].round(2).to_dict())
