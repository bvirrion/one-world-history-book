import make_charts as c
import make_maps as m


def test_tests():
    d = c.tests().set_index("year")
    assert d.index.min() == 1945 and d.index.max() == 1991
    assert d.drop(columns=["ledger"], errors="ignore").loc[1959].sum() == 0


def test_chips():
    assert c.chips("processor").parts.is_monotonic_increasing
    assert c.chips("memory").parts.iloc[0] == 64


def test_six():
    assert len(m.BOMB) == 6
