from make_charts import cholera, expected, product, quiet


def test_cholera():
    d = cholera()
    assert round(d["y1854"][0] / d["y1849"][0], 3) == 1.087
    assert round(expected()) == 4245 and round(expected()) - d["y1854"][1] == 1698


def test_quiet():
    assert list(quiet()["p"]) == [80, 64, 51, 41, 33, 26, 21, 17, 13, 11]


def test_fogel():
    assert 73 + 94 + 154 == 321 and round(100 * 321 / 11900, 1) == 2.7
    g = product()
    assert g[1888] < g[1890] * (1 - 0.027) < g[1889]
    assert (g[1888], g[1889], g[1890], round(g[1890] * 0.973, 1)) == (391.6, 415.9, 421.9, 410.5)
