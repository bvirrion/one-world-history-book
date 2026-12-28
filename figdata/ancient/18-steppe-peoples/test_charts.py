import make_charts as c


def test_thousands():
    d = c.armies()
    assert list(d.xiongnu) == [400, 140, 100]
    assert list(d.han) == [320, 100, 300]
