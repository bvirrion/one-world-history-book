import make_charts as c


def test_life():
    assert list(c.life().e0) == [21, 27, 34, 36, 37]


def test_wounds():
    assert list(c.wounds().share) == [0.0, 1.2, 5.5, 40.7, 83.3]
