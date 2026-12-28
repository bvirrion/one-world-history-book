from make_charts import lines, multiples


def test_lines():
    d = lines().set_index("year")
    assert len(d) == 41 and not d.isna().any().any()
    assert (d.loc[1950, "italy"], d.loc[1990, "italy"]) == (5582, 26003)
    assert (d.loc[1950, "korea"], d.loc[1990, "korea"]) == (998, 13874)


def test_multiples():
    x = multiples()
    assert len(x) == 146
    print((x < 1).sum(), (x < 1.5).sum(), (x > 3).sum())
    assert x.idxmax() == "KOR" and round(x["KOR"], 1) == 13.9
    assert round(x["GHA"], 2) == 0.95 and round(x["BWA"], 1) == 10.8
    assert round(x["AUT"], 1) == 4.6 and round(x["CSK"], 1) == 2.4 and round(x["HUN"], 1) == 2.6 and round(x["POL"], 1) == 2.1
