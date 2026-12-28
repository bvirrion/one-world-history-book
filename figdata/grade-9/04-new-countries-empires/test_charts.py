from make_charts import members


def test_members():
    d = members().set_index("year").members
    assert (d[1950], d[1955], d[1959], d[1960], d[1968], d[1980], d[1990]) == (4, 5, 10, 26, 42, 51, 52)
