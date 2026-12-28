from make_tables import cost


def test_parts_add_up_to_the_printed_total():
    assert abs(cost().billion.sum() - 25.8) < 0.051
