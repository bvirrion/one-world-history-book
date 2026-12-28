from make_charts import mail


def test_mail():
    d = mail()
    days = [float(x) for x in d["days"]]
    assert days == sorted(days, reverse=True)
    assert days[0] == 30 and days[-1] == 14.5
