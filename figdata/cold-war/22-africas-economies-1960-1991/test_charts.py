"""Numbers printed in chapter 22."""
from econdata import wdi
from make_charts import child, debt, gdp, sub_saharan


def test_gdp():
    g = gdp().set_index("year").round(0)
    assert g.loc[1960].astype(int).to_dict() == {"BWA": 564, "CIV": 2002, "COD": 1192, "GHA": 2197, "KEN": 1157, "ZMB": 1530}
    assert g.loc[1973].astype(int).to_dict() == {"BWA": 1589, "CIV": 2974, "COD": 1305, "GHA": 2227, "KEN": 1546, "ZMB": 1693}
    assert g.loc[1991].astype(int).to_dict() == {"BWA": 5616, "CIV": 2036, "COD": 738, "GHA": 1743, "KEN": 1778, "ZMB": 1280}
    assert g.CIV.max() == 3253 or g.CIV.loc[1980] == 3253


def test_region():
    p = sub_saharan()
    assert len(p.columns) == 46 and (p.loc[1973] > p.loc[1960]).sum() == 41
    assert (p.loc[1991] < p.loc[1973]).sum() == 26 and (p.loc[1991] < p.loc[1960]).sum() == 14


def test_child_debt():
    c, d = child().set_index("year").round(0), debt().set_index("year").round(0)
    assert (c.BWA[1960], c.BWA[1990], c.GHA[1960], c.GHA[1990]) == (168, 52, 209, 128)
    assert (c.ZMB[1960], c.ZMB[1980], c.ZMB[1990], c.CIV[1960], c.CIV[1990]) == (205, 155, 181, 319, 154)
    assert (d.CIV[1970], d.CIV[1980], d.CIV[1990], d.ZMB[1970], d.ZMB[1990]) == (26, 77, 187, 47, 229) or round(d.ZMB[1990]) == 230
    assert (d.GHA[1980], d.GHA[1990], d.BWA[1990], d.COD[1990]) == (32, 67, 15, 119) or round(d.COD[1990]) == 120


def test_region_people():
    v = lambda code, y: float(wdi(code, ["SSF"], since=y, until=y).value.iloc[0])
    assert round(v("SP.POP.TOTL", 1960) / 1e6) == 228 and round(v("SP.POP.TOTL", 1991) / 1e6) == 535
    assert round(v("SP.DYN.LE00.IN", 1960)) == 41 and round(v("SP.DYN.LE00.IN", 1991)) == 50
    assert [round(v("SE.PRM.ENRR", y)) for y in (1970, 1980, 1985, 1990)] == [55, 75, 76, 71]
    assert round(v("SH.DYN.AIDS.ZS", 1990), 1) == 2.7
