import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import coasts  # noqa: E402


def test_statements_on_the_chart():
    d = coasts().set_index("coast")
    assert d["first"].idxmax() == "Bight of Benin"
    assert d["second"].idxmax() == "Bight of Benin"
    assert d["third"].idxmax() == "West Central Africa"
    # Gold Coast: more than four times as many in the second half-century as in the first
    assert 4 < d.loc["Gold Coast", "second"] / d.loc["Gold Coast", "first"] < 5
    # Biafra: four times as many in the third as in the second
    assert round(d.loc["Bight of Biafra", "third"] / d.loc["Bight of Biafra", "second"], 1) == 4.3
    # West Central Africa's share of the third half-century (all coasts 3,178,346)
    assert round(100 * 1085001 / 3178346) == 34
    # the method of 2015 against the database, third half-century
    assert round(100 * (3543698 / 3178346 - 1)) == 11
    assert round(100 * (2266125 / 1700158 - 1)) == 33


def test_weekdays_of_1591():
    wd = {"Tue": 1, "Wed": 2, "Thu": 3, "Fri": 4, "Sat": 5}
    assert date(1591, 3, 12).weekday() == wd["Tue"]
    assert date(1591, 4, 12).weekday() == wd["Fri"]
    assert date(1591, 2, 27).weekday() == wd["Wed"]
    assert date(1591, 3, 30).weekday() == wd["Sat"]
    assert date(1591, 5, 30).weekday() == wd["Thu"]


def test_bowdich():
    assert 204000 * 5 == 1020000
