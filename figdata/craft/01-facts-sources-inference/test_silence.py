from make_charts import silence


def test_values():
    d = silence().set_index("n")
    assert round(d.q50[2]) == 25 and round(d.q80[2]) == 4 and round(d.q10[5]) == 59 and round(d.q30[5]) == 17
    assert (d.loc[0] == 100).all()
