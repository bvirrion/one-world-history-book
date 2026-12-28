import make_charts as c


def test_first_seven_weights_double():
    u = list(c.weights().units)
    assert all(b == 2 * a for a, b in zip(u[:6], u[1:7]))
    assert u[7] / u[6] == 2.5


def test_cities_shrink_after_1900():
    for city in c.CITIES:
        d = c.steps(city)
        d = d[d.hectares != "nan"].astype(float)
        assert d[d.year == -1900].hectares.max() == d.hectares.max()
        assert d.hectares.iloc[-1] < 0.2 * d.hectares.max()
