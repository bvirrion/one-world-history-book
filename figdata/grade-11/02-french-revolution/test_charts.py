from make_charts import assignat, greer


def test_assignat():
    a = assignat()
    assert len(a) == 57 and a.value.iloc[0] == 91.5 and a.value.iloc[-1] == 2.5


def test_greer_shares_leave_a_small_rest():
    s = greer().share.astype(float).sum()
    assert s == 98.5
    assert 31.25 + 28 > 59
