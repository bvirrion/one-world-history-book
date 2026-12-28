from make_charts import heads


def test_heads():
    d = heads()
    assert list(d.year) == [364, 331, 318, 312, 307, 293, 273, 260]
    assert d.thousands.max() == 450


def test_quota_of_a_field_army():
    assert 33 * 1000 / 100 == 330          # heads for a promotion in every hundred of 1,000 men
