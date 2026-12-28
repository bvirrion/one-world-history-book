from cited import load_cited
from make_charts import languages


def test_total():
    d = load_cited(__file__, "languages")
    total = sum(float(x) for x in d["people"])
    assert abs(total - 26107304) < 600000


def test_german_a_third():
    d = languages()
    assert 0.33 < float(d["million"].iloc[-1]) / 26.1 < 0.37
