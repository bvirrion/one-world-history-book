from make_charts import table


def test_registered_people_doubled_between_1764_and_1849():
    d = table("registers").set_index("year")["million"]
    assert 2.0 < d[1849] / d[1764] < 2.02


def test_registers_of_men_cannot_be_compared_with_registers_of_people():
    assert table("registers")["million"].min() / table("men")["million"].max() > 7


def test_rice_and_land_rise_by_about_two_and_a_half():
    d = table("prices").set_index("year")
    assert d.loc[1695, "rice"] == d.loc[1695, "land"] == 100
    assert d.loc[1795, "rice"] == 266 and d.loc[1795, "land"] == 240
    assert len(d) == 20
