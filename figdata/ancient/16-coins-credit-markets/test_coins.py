from make_charts import barley, interest


def test_barley_rise():
    m = list(barley()["mean"])
    assert 4.2 < m[1] / m[0] < 4.3          # "over four" shekels, about four times
    assert round(1.04 * 8.33 / 1.8, 1) == 4.8 and round(4.39 * 8.33 / 1.8, 1) == 20.3


def test_interest():
    d = interest().set_index("label").rate
    assert d["Babylon 611 BC a field pledged"] == 11.7 and d["Babylon 598 BC all goods pledged"] == 13.3
    assert d["Babylon 551 BC no pledge"] == 20 and list(d.filter(like="India")) == [15, 60, 120, 240]


def test_lion_coins():
    r = 20 * 5.35 / 8.06                    # Croesus: one gold piece = twenty silver
    assert round(r, 1) == 13.3
    natural, lion = 0.73 * r + 0.27, 0.54 * r + 0.44
    assert round(natural, 1) == 10.0 and round(lion, 1) == 7.6


def test_diary():
    assert round(198 / 156 - 1, 2) == 0.27 and round(1 - 156 / 198, 2) == 0.21
