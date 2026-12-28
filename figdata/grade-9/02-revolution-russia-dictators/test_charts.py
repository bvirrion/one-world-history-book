from make_charts import votes


def test_votes():
    d = votes()
    assert len(d) == 7 and d.nsdap.iloc[2] == 2.6 and d.nsdap.max() == 43.9
    assert (d[["nsdap", "kpd", "spd", "centre"]].sum(axis=1) < 100).all()
