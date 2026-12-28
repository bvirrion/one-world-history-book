import make_charts as c


def test_forest_delay():
    d = c.steps().set_index("step").years
    assert round(d["grass to forest"] - d["grass to grass"]) == 294
    assert d.max() == d["grass to forest"]
