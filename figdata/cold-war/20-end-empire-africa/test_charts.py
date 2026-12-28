"""Numbers printed in chapter 20."""
from make_charts import ADMITTED, members


def test_count():
    m = members().set_index("year")["members"]
    assert m[1950] == 4 and m[1955] == 5 and m[1959] == 10 and m[1960] == 26 and m[1968] == 42 and m[1980] == 51 and m[1990] == 52
    assert len(ADMITTED[1960]) == 16


def test_guinea():
    assert round(1136324 / 1193305 * 100) == 95
