from make_tables import mansab, paid


def test_growth():
    assert paid().janissaries.is_monotonic_increasing
    assert 3.9 < 53849 / 13599 < 4.0
    assert 8.0 < mansab().officers.iloc[-1] / mansab().officers.iloc[0] < 8.1
