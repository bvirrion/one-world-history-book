import make_charts as c


def test_means_match_the_ledger():
    f, m = c.floods(), c.means()
    for g in range(1, 6):
        part = f[f.group == g].height
        assert abs(part.mean() - float(m["mean"].iloc[g - 1])) < 0.011
        assert len(part) == int(float(m.years.iloc[g - 1]))


def test_khufu_volume():
    v = 230.33 ** 2 * 146.59 / 3 / 1e6
    assert abs(v - 2.58) < 0.02
