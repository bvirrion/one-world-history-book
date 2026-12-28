from make_charts import shares


def test_shares_and_numbers_printed_in_the_text():
    t = shares().set_index("state")
    assert t.loc["South Carolina", "share"] == 43.0
    assert t.loc["Virginia", "share"] == 39.1
    assert round(t.loc["Virginia", "counted"]) == 630559      # 747,610 less two fifths of 292,627
    assert round(t.loc["Pennsylvania", "counted"]) == 432878
    south = t.loc[["South Carolina", "Virginia", "Georgia", "Maryland", "North Carolina"], "slaves"].sum()
    assert 0.9 < south / 697624 < 0.92
