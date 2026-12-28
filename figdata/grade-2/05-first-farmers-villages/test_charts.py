import os

HERE = os.path.dirname(os.path.abspath(__file__))


def test_map():
    assert os.path.getsize(os.path.join(HERE, "out", "centres.tex")) > 1000
