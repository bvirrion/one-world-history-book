import os

HERE = os.path.dirname(os.path.abspath(__file__))


def test_map():
    p = os.path.join(HERE, "out", "plants.tex")
    assert os.path.getsize(p) > 1000
