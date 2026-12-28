from make_charts import series


def test_seventeen_volumes_of_text_and_eleven_of_plates():
    assert series("text").text.max() == 17
    assert series("plates").plates.max() == 11


def test_ten_volumes_came_out_after_the_ban():
    t = series("text").set_index("year").text
    assert t[1765] - t[1757] == 10


def test_volumes_never_go_down():
    for c in ("text", "plates"):
        assert series(c)[c].is_monotonic_increasing
