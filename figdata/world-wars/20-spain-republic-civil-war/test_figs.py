import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import income, killed, spring  # noqa: E402


def test_spring_sums_to_the_count():
    d = spring()
    assert d.victims.sum() == 351 and d.responsible.sum() == 351


def test_shares_printed_in_the_text():
    d = spring().set_index("pos")
    assert [round(100 * d.victims[i] / 351) for i in (1, 2)] == [29, 42]
    assert [round(100 * d.responsible[i] / 351) for i in (1, 2, 3)] == [30, 28, 22]


def test_killed_totals():
    d = killed().set_index("row")
    assert [d.war[i] + d.after[i] for i in (4, 1)] == [110, 130]
    assert [d.republican[i] for i in (5, 2)] == [56, 50]


def test_income_printed_in_the_text():
    g = income().set_index("year").gdppc
    assert [g[y] for y in (1935, 1938, 1945, 1951, 1952)] == [3802, 2633, 3353, 3786, 4099]
    assert min(y for y in g.index if y > 1935 and g[y] > g[1935]) == 1952
    assert round(100 * (1 - g[1938] / g[1935])) == 31
