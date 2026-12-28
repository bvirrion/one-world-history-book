from make_maps import KM, POINTS, asked, cantino, inside, island, mercator_area, ring_area, who


def test_fit_and_extrapolation():
    t = cantino().set_index("name")
    rms = (t.km[:9] ** 2).mean() ** 0.5
    assert 200 < rms < 300                             # Africa: about 250 km
    assert t.km["EastCuba"] > 1300 and t.km["SouthIndia"] > 500
    assert (t.kmleft[:9] >= t.km[:9]).all()            # a point left out is always hit less well
    # by hand: Gibraltar and the Cape of Good Hope fix the scale, Cape Palmas and Guardafui test it
    per = (657 - 230) / (36.0 + 34.4)
    assert round(per, 2) == 6.07
    assert round(36 - (424 - 230) / per, 1) == 4.0 and round(36 - (387 - 230) / per, 1) == 10.1
    # from the chart's own lines (read beside each cape): 296 pixels between the tropics, equator at 457 and 461
    own = 296 / 47
    assert round(own, 1) == 6.3 and round((457 - 387) / own, 1) == 11.1 and round((461 - 433) / own, 1) == 4.4
    nine = t[:9]
    assert round((nine.maplat - nine.lat).abs().mean(), 1) == 0.7 and round((nine.maplon - nine.lon).abs().mean(), 1) == 2.0


def test_prague():
    assert who(14.4, 50.1, 1968)[0][0] == "Czechoslovakia" and who(14.4, 50.1, 1969)[0][0] == "Union of Soviet Socialist Republics"
    assert who(14.4, 50.1, 1991)[0][0] == "Union of Soviet Socialist Republics" and who(14.4, 50.1, 1992)[0][0] == "Czech Republic"
    assert who(114.3, 34.8, 1135)[0][0] == "Northern Song" and who(114.3, 34.8, 1150)[0][0] == "Great Jin"


def test_areas():
    g, a = ring_area(island(-40, 72)) / 1e6, ring_area(island(134, -25)) / 1e6
    assert 2.0 < g < 2.3 and 7.4 < a < 7.8
    assert mercator_area(island(-40, 72)) > mercator_area(island(134, -25))


def test_towns():
    t = asked()
    assert len(t) == 45
    assert t.verdict.value_counts().to_dict() == {"right": 39, "name": 3, "sea": 2, "wrong": 1}
    assert (t[t.verdict == "sea"].answer == "none").all() and (t[t.verdict != "sea"].answer != "none").all()
    assert who(10.2, 36.75, -300)[0][0] == "Carthage" and who(28.7, 41.1, 1210)[0][0] == "Latin Empire"
    assert who(114.3, 34.8, 1130) == [("Northern Song", 1056, 1138)] and who(114.3, 34.8, 1139)[0][0] == "Great Jin"
    assert "Naples" in who(14, 37.5, 1812)[0][0] and who(20, -16, 1913) == [] and who(20, -16, 1914)[0][0] == "Portuguese Republic"
    assert who(-68.5, 46.8, 1840) == [] and who(-68.5, 46.8, 1842)[0][0] == "United States of America"
    assert who(-68.8, 47.6, 1840) == [] and who(-68.8, 47.6, 1842)[0][0] == "British Colonial Empire"
    assert inside([(0, 0), (2, 0), (2, 2), (0, 2)], 1, 1)
