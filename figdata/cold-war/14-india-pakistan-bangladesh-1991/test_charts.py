"""The numbers printed in chapter 14 and computed from the two datasets."""
from econdata import maddison, wdi


def growth(iso, a, b, total=True):
    d = maddison([iso], since=a, until=b).set_index("year")
    v = d.gdppc * d["pop"] if total else d.gdppc
    return 100 * ((v[b] / v[a]) ** (1 / (b - a)) - 1)


def test_growth():
    assert round(growth("IND", 1950, 1980), 1) == 3.6
    assert round(growth("IND", 1950, 1980, False), 1) == 1.4
    assert round(growth("IND", 1980, 1990), 1) == 5.6
    assert round(growth("PAK", 1960, 1970), 1) == 6.7
    assert round(growth("KOR", 1950, 1980, False), 1) == 6.2


def test_life():
    w = wdi("SP.DYN.LE00.IN", ["BGD", "IND"], since=1960, until=1991).set_index(["iso3", "year"]).value
    assert round(w["BGD", 1971], 1) == 26.5 and round(w["IND", 1960]) == 46 and round(w["IND", 1991]) == 59
