import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import immigration  # noqa: E402

D = immigration().set_index("year").jews


def test_immigration():
    assert len(D) == 16 and D.idxmax() == 1935 and D.idxmin() == 1928
    assert D.loc[1933:1936].sum() == 164267 and D.loc[1926:1932].sum() == 41794
    assert round(D.sum(), -3) == 277000


def test_shares():
    assert round(100 * 83794 / 757182) == 11 and round(100 * 174610 / 1035821) == 17
    assert 757182 - 590890 - 83794 - 73024 == 9474 and 1035821 - 759712 - 174610 - 91398 == 10101


def test_petitions():
    assert [round(100 * n / 1863, 1) for n in (1500, 1370, 203, 1062, 271)] == [80.5, 73.5, 10.9, 57.0, 14.5]
