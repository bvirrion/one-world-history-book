from make_maps import STATES, mozambique
from make_tables import INDIA, PRINTED_TOTAL, SCORE, life, smallpox


def test_india_months_add_up_to_the_printed_totals():
    for y, vs in INDIA.items():
        assert sum(vs) == PRINTED_TOTAL[y] and len(vs) == 12


def test_peak_is_may_1974():
    t = smallpox()
    assert t.loc[t.thousands.idxmax(), "thousands"] == 48.833
    assert int(t.loc[t.thousands.idxmax(), "year"]) == 1974


def test_life_expectancy_printed_values():
    t = life().set_index("year")
    assert (round(t.loc[1960, "india"], 1), round(t.loc[1991, "india"], 1)) == (45.6, 59.0)
    assert (round(t.loc[1960, "korea"], 1), round(t.loc[1991, "korea"], 1)) == (53.8, 72.0)
    assert (round(t.loc[1960, "nigeria"], 1), round(t.loc[1991, "nigeria"], 1)) == (37.2, 45.5)
    assert (round(t.loc[1960, "usa"], 1), round(t.loc[1991, "usa"], 1)) == (69.8, 75.4)


def test_score_peaks_in_the_third_month():
    assert SCORE.index(max(SCORE)) == 3


def test_thirty_one_areas():
    # Mozambique apart, and East and West Pakistan counted separately by the WHO
    assert len(STATES) + 1 + 1 == 31
    assert len(mozambique()) > 10
