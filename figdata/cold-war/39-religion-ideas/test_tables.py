from make_tables import nochurch


def test_rises_faster_after_1960():
    d = nochurch().set_index("year").share
    assert (d[1990] - d[1960]) / 30 > (d[1960] - d[1930]) / 30 > 0
