import numpy as np
from make_charts import ad, bc, calibrate, curve, ranges


def test_birmingham_as_published():
    y = np.arange(400, 901)
    r = ranges(y, calibrate(1456, 21, ad(y)))
    assert abs(r[0][0] - 578) <= 2 and abs(r[-1][1] - 646) <= 2


def test_plateau_and_step():
    m = curve(bc(np.arange(1610, 1539, -1)))[0]
    assert m.max() - m.min() < 40
    a = curve(ad(np.array([990, 1000])))[0]
    assert a[0] - a[1] > 50


def test_probability_sums_to_one():
    y = np.arange(1900, 1300, -1)
    assert abs(calibrate(3310, 35, bc(y)).sum() - 1) < 1e-9


def test_beam_fits_one_place_only():
    """Invented master series and beam of the drawing in the text: narrow rings only."""
    master = {1303, 1307, 1308, 1315, 1322, 1326, 1327, 1334}
    beam = {2, 3, 10, 17, 21, 22}
    hits = {k: sum(k + n in master for n in beam) for k in range(1290, 1330)}
    assert [k for k in hits if hits[k] == 6] == [1305]
    assert max(v for k, v in hits.items() if k != 1305) <= 3
    assert {y for y in master if 1306 <= y <= 1333} == {1305 + n for n in beam}
