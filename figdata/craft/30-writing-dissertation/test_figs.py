import make_figs as f


def test_counts():
    d = f.table9()
    assert len(d) == 99 and list(d.id) == list(range(1, 100))
    c = d.answer.value_counts()
    assert dict(c) == {"none": 52, "guns": 29, "ship": 7, "blasting": 4, "attack": 2, "unknown": 2, "thunder": 2,
                       "volcano or guns": 1}
    assert d.answer.isin(f.NAMED).sum() == 45
    assert d.search.sum() == 10
    assert (d.region == "Java").sum() == 14 and d.region.eq("Ceylon").sum() == 18


def test_bands():
    b = f.bands(f.table9())
    assert list(b["none"]) == [22, 15, 9, 6] and list(b["guns"]) == [5, 3, 5, 16]
    assert list(b.sum(axis=1)) == [29, 21, 19, 30]


def test_belief():
    d = f.table9()
    assert d.belief.sum() == 15 and d[d.belief == 1].answer.isin(f.NAMED).all()


def test_positions_agree_with_the_distances_of_the_report():
    d = f.table9().dropna(subset=["lat"])
    # Kotta Radja (931) is the chief town of Aceh (1,073): the report's figure is a slip. Three places are vague there.
    d = d[(d.miles > 200) & ~d.place.isin(["Kotta Radja", "near Toelong Agong", "Perak", "Victoria Plains"])]
    calc = [f.miles(f.KRAKATOA, (a, b)) for a, b in zip(d.lat, d.lon)]
    bad = [(p, m, round(c)) for p, m, c in zip(d.place, d.miles, calc) if abs(c / m - 1) > 0.06]
    assert not bad, bad
    assert 1060 < f.miles(f.KRAKATOA, (5.55, 95.32)) < 1070


def test_java():
    d = f.java()
    assert len(d) == 12 and d.mountain.nunique() == 10
    assert (d.km < 90).sum() == 11 and 100 < d.km.max() < 105
    assert d.km_krakatoa.min() > 250 and (d.km_krakatoa / d.km).min() > 3.6


def test_ceylon():
    c = f.ceylon()
    assert (c.answer == "no").sum() == 6 and len(c) == 17
    assert round(f.miles((9.27, 80.81), (9.2, 80.78)) * 1.609) == 8


def test_arithmetic():
    assert round(355 * 1.609) == 571 and round(2968 * 1.609, -1) == 4780
    assert round(571e3 / 343 / 60) == 28                       # minutes for the sound to Karimunjawa
    assert round(52 / 99 * 100) == 53 and round(24 / 30 * 100) == 80 and round(7 / 29 * 100) == 24


def test_mountains_of_magelang():
    # the list names Sundoro or Slamet for Magelang: the farther of the two gives the limit in the text
    assert 108 < f.miles((-7.48, 110.22), (-7.24, 109.21)) * 1.609 < 115


def test_padang_and_the_dempo():
    assert round(f.miles((-0.95, 100.35), (-4.03, 103.13)) * 1.609, -1) == 460      # one of the two volcanoes suspected there


def test_exercises():
    b = f.bands(f.table9())
    assert b["none"].iloc[0] == 22 and round(8.98 - 8.57, 2) == 0.41
    assert round(f.miles((8.98, 80.95), (8.57, 81.23)) * 1.609, -1) in (50, 60)
    assert round(1888 * 1.609, -1) == 3040
