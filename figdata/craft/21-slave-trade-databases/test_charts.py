from make_charts import coverage, sahara

VOYAGES = [(300, 213), (700, 372), (380, 275), (440, 208), (195, 192)]


def test_coverage():
    d = coverage().astype(float)
    assert len(d) == 6 and d["share"].is_monotonic_decreasing
    assert abs(3101 / 3259 * 100 - 95.1) < 0.1 and abs(537 / 554 * 100 - 96.8) < 0.2


def test_sahara():
    d = sahara().astype(float)
    assert (d["mauny"] == 20).all() and (abs(d["austen"] - d["lovejoy"])[:4] < 0.2).all()
    assert (550 + 430 + 550 + 710 + 715 + 1165) * 1.25 == 5150


def test_text():
    put, landed = (sum(v[i] for v in VOYAGES) for i in (0, 1))
    assert (put, landed) == (2015, 1260) and round(100 * (put - landed) / put) == 37
    assert 320 * 20.5 == 6560 and 700 - 320 - 372 == 8
    assert round(412 / 0.875) == 471 and round(412 / 0.95) == 434
    assert 13000 + 14000 + 13821 + 18344 + 17538 == 76703
    assert 17538 * 2 + 4500 * 4 + (17538 - 4000) * 2 == 80152
    assert 146000 + 42000 - 166904 == 21096
