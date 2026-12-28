from make_charts import wars


def test_total_is_about_150_million():
    assert 150 <= wars()["millions"].sum() < 151


def test_second_jinchuan_cost_about_twice_the_conquest_of_xinjiang():
    d = wars().set_index("war")["millions"]
    assert 2 < d["Second Jinchuan war"] / d["Dzungars and Xinjiang"] < 2.2
