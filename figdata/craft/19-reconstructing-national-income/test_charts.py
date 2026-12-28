from make_charts import bgl, compounded, maddison, soviet, walk


def test_china():
    d = bgl().astype(float).set_index("year")
    assert d.loc[1700, "gdp"] == 1103 and abs(d.loc[1700, "half"] - 55) < 1
    assert abs(d.loc[1600, "half"] - 130) < 1
    assert 1.8 < d.loc[1700, "gdp"] / 600 < 1.9
    assert set(maddison()["gdp"].astype(int)) == {466, 600}


def test_soviet():
    assert len(soviet()) == 5
    assert [round(compounded(c), 1) for c in ("official", "khanin", "cia")] == [3.8, 1.9, 2.2]


def test_walk():
    last = walk().iloc[-1]
    assert [round(last[c]) for c in ("low", "mid", "high")] == [2244, 1367, 834]
