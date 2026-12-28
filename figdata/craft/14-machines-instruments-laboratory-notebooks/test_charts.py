from make_charts import KEEP, N, sample, summary


def test_selection_moves_and_narrows():
    x, kept = sample()
    assert len(x) == N and kept.sum() == KEEP
    a, k = summary(x), summary(x[kept])
    assert k[0] > a[0] + 1 and k[1] < a[1] / 2
