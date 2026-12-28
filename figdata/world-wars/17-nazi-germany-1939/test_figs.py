import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import income, votes, wages  # noqa: E402


def test_real_wage_is_weekly_wage_over_cost():
    d = wages()
    assert ((100 * d.weekly / d.cost - d.real).abs() <= 1.8).all()


def test_nazis_and_communists_together():
    d = votes()
    both = (d.nsdap + d.kpd).round(1)
    assert len(d) == 7 and both[4] == 51.6 and both[5] == 50.0 and d.year.is_monotonic_increasing


def test_output_printed_in_the_text():
    d = income().set_index("year")
    assert list(d.deu[[1929, 1932, 1938]]) == [6457, 5359, 7960]
    assert list(d.gbr[[1929, 1932, 1938]]) == [8772, 8206, 9988] and list(d.usa[[1929, 1932, 1938]]) == [11954, 8380, 10526]
    assert [round(100 * (d[c][1938] / d[c][1929] - 1)) for c in ("deu", "gbr", "usa")] == [23, 14, -12]


def test_unemployment():
    d = wages().set_index("year")
    assert (d.unemp[1932], d.unemp[1933], d.unemp[1936], d.unemp[1938]) == (17.2, 14.8, 4.8, 1.3)
