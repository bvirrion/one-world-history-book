from cited import load_cited
from make_charts import pieces


def test_regions_add_up_to_the_printed_totals():
    d = pieces().set_index("start")
    for y, tot in ((1680, 967784), (1740, 812700), (1755, 470192)):
        r = d.loc[y]
        assert abs(r.bengal + r.madras + r.bombay - tot / 1000) < 0.3


def test_bengal_leads_after_1720():
    d = pieces()
    late = d[d["start"] >= 1720]
    assert (late["bengal"] > late["madras"]).all() and (late["bengal"] > late["bombay"]).all()
