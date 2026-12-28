from make_charts import debt


def test_war_up_peace_down():
    d = debt().set_index("year").debt
    for a, b in ((1701, 1714), (1739, 1748), (1755, 1764)):
        assert d[b] > d[a] + 25
    for a, b in ((1697, 1701), (1722, 1739), (1748, 1755), (1764, 1775)):
        assert 0 < d[a] - d[b] < 12
