import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_tables import forces  # noqa: E402


def test_allies_outnumber_spaniards():
    d = forces()
    assert len(d) == 4
    assert (d.allies > 4 * d.spaniards).all()


def test_ratios_printed_in_the_text():
    d = forces().set_index("row")
    assert d.ratio[4] == 17 and d.ratio[3] == 55 and d.ratio[2] == 167 and d.ratio[1] == 5
