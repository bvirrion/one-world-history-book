import atlas
import make_charts as c


def test_budget():
    d = c.budget().astype({"amount": float, "share": float})
    assert abs(d.amount.sum() - 30.27) < 0.1 and 98 <= d.share.sum() <= 101
    assert (abs(100 * d.amount / 30.27 - d.share) < 0.6).all()


def test_lepsius():
    d = c.lepsius().astype({"ottoman": float, "european": float})
    r = d.european / d.ottoman
    assert r.min() > 6 and r.max() > 40 and d.ottoman.sum() == 690 and d.european.sum() == 10190


def test_empire():
    for y in (1830, 1880, 1914):
        assert atlas.polity("Ottoman Empire", y)
