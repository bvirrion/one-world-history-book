from make_charts import expected, grain, korea, rail, tylor


def test_tylor():
    assert round(18 / 141 * 350) == 45
    assert (expected(45, 65), expected(45, 141)) == (8.4, 18.1)
    assert (expected(13, 65), expected(13, 141)) == (2.4, 5.2)
    assert list(tylor()["found"]) == [14, 9]


def test_grain():
    assert list(grain("china")["litres"]) == [11.7, 10.8, 5.4, 4.5]
    assert list(grain("japan")["litres"]) == [6.9, 8.3, 12.3]


def test_korea():
    n = korea("PRK", 1911, 1991).set_index("year")["gdppc"]
    s = korea("KOR", 1911, 1991).set_index("year")["gdppc"]
    assert (n[1913], n[1938], n[1943], n[1990], n[1991]) == (1216, 2557, 2462, 2456, 2316)
    assert (s[1913], s[1938], s[1943], s[1950], s[1990], s[1991]) == (1171, 1935, 1686, 998, 13874, 15056)
    assert (round(n[1913] / s[1913], 2), round(n[1938] / s[1938], 2), round(s[1990] / n[1990], 1)) == (1.04, 1.32, 5.6)
    assert (round(s[1990] / s[1938], 1), round(n[1990] / n[1938], 2)) == (7.2, 0.96)


def test_rail():
    assert rail() == (148, 11)
