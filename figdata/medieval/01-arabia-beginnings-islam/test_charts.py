from make_charts import calibrate, hpd


def test_range_close_to_published():
    a, b = hpd(*calibrate())
    assert abs(a - 578) <= 4 and abs(b - 646) <= 4      # 578-646 with IntCal20 (Shoemaker 2022, p. 80)
