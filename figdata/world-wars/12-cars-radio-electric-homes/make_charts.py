"""Model T prices and output; American homes with radio and with electric current; what people had in 1935."""
from cited import load_cited
from econdata import jst, maddison
from figout import write_table

CARS_1935 = {"USA": 22590, "AUS": 474, "FRA": 1713, "GBR": 1491, "SWE": 106, "DEU": 840, "JPN": 58}  # thousand, ledger war:cars-1935


def table(name):
    return load_cited(__file__, name).drop(columns="ledger").apply(lambda c: c.astype(float))


def modelt():
    d = table("modelt")
    d["thousand"] = d.cars / 1000
    d["year"] = d.year.astype(int)
    return d[["year", "price", "thousand"]]


def radio():
    d = table("radio")
    d["year"], d["million"] = d.year.astype(int), d.homes / 1000
    return d[["year", "million"]]


def electric():
    d = table("electric")
    d["year"] = d.year.astype(int)
    return d


def cars_per_1000():
    p = maddison(list(CARS_1935), 1935, 1935).set_index("iso3")["pop"]
    return {c: 1000 * v / p[c] for c, v in CARS_1935.items()}


def gdppc_1935():
    return maddison(list(CARS_1935), 1935, 1935).set_index("iso3")["gdppc"].to_dict()


def us_prices():
    return jst(["USA"], 1908, 1922).set_index("year")["cpi"]


if __name__ == "__main__":
    write_table(modelt(), __file__, "modelt")
    write_table(radio(), __file__, "radio")
    write_table(electric(), __file__, "electric")
