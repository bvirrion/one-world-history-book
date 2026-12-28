from make_charts import dead, debt


def test_the_sum_that_later_books_print():
    assert sum(dead().dead.astype(int)) == 853


def test_the_war_nearly_doubled_the_debt():
    d = debt().set_index("year").debt.astype(float)
    assert 1.8 < d.iloc[1] / d.iloc[0] < 2.0
    assert d.iloc[2] < d.iloc[1]
