import make_charts as c


def test_losses():
    d = c.losses()
    assert len(d) == 11 and abs(d.killed_k.sum() - 370.75) < 1e-6 and abs(d.wounded_k.sum() - 964.0) < 1e-6
    assert int(d.loc[d.killed_k.idxmax(), "year"]) == 1812 and int(d.loc[d.wounded_k.idxmax(), "year"]) == 1813
