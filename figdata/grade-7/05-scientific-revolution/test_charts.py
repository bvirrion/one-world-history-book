from make_charts import planets


def test_square_of_time_is_cube_of_distance():
    for r in planets().itertuples():
        assert abs(float(r.period) ** 2 / float(r.dist) ** 3 - 1) < 0.02, r.planet
