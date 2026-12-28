from make_charts import table


def test_the_goods_add_up_to_the_total_of_the_plan():
    g = table().set_index("goods")["florins"]
    assert abs(g.sum() - 17437.533) < 2


def test_coffee_is_three_times_the_fine_spices():
    g = table().set_index("goods")["florins"]
    fine = g["Mace"] + g["Cloves"] + g["Nutmeg"]
    assert 2.8 < g["Coffee"] / fine < 3.1
    assert 0.38 < g["Coffee"] / g.sum() < 0.40
