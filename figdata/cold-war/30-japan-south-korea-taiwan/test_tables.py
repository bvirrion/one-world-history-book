import make_tables as t


def test_income_order():
    d = t.income().set_index("year")
    assert d.japan[1950] == 3062 and d.korea[1950] == 998 and d.taiwan[1950] == 1460
    assert (d.korea < d.japan).all() and d.korea[1990] > 13 * d.korea[1950]


def test_exports():
    d = t.exports().set_index("year").value
    assert 2.5 < d[1960] < 2.7 and 27 < d[1980] < 28.5


def test_accounts_add_up():
    a = t.accounts()
    parts = a.capital + a.hours + a.schooling + a.residual
    assert ((parts - a.output).abs() < 0.21).all()
    for w in (0.3, 0.4, 0.5):
        b = t.accounts(w).set_index("country").loc[["Japan", "South Korea", "Taiwan"]]
        assert (b.capital + b.hours + b.schooling > b.residual).all()      # what the text claims, whatever the weight
