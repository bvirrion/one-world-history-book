from make_tables import england, loss


def test_totals():
    e = england()
    assert e.mary.sum() == 284 and e.elizabeth.sum() == 186
    assert (e.mary > 0).sum() == 1


def test_loss():
    d = loss()
    assert (d.low < d.high).all() and d.high.max() == 40
