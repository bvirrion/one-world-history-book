import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import gdp, jobs, measures  # noqa: E402
from make_maps import GROUPS  # noqa: E402

TABLE = {  # printed in the chapter: GDP per person 1932 1937, unemployment 1932 1937, prices 1932 1937, debt 1929 1937, spending 1929 1937
    "GBR": (94, 113, 15.6, 7.8, 91, 93, 171, 159, 17, 18), "SWE": (98, 117, 9.3, 4.5, 92, 96, 18, 18, 7, 9),
    "JPN": (96, 111, 6.8, 3.7, 80, 95, 40, 57, 10, 12), "USA": (70, 94, 23.6, 14.3, 80, 84, 16, 39, 3, 8),
    "BEL": (91, 98, 11.9, 7.2, 82, 84, 63, 72, 14, 17), "FRA": (84, 95, None, None, 88, 101, 139, 107, 14, 21),
    "NLD": (89, 96, 17.2, 16.0, 84, 81, 74, 121, 11, 17), "DEU": (83, 116, 17.2, 2.7, 79, 81, 24, 34, 10, 21)}


def test_table():
    g, m = gdp().set_index("year"), measures()
    for c, v in TABLE.items():
        got = (g[c][1932], g[c][1937], m["unemp"][c][1932], m["unemp"][c][1937], m["cpi"][c][1932], m["cpi"][c][1937],
               m["debt"][c][1929], m["debt"][c][1937], m["spend"][c][1929], m["spend"][c][1937])
        for i, (a, b) in enumerate(zip(got, v)):
            assert b is None or abs(a - b) <= (0.051 if i in (2, 3) else 0.501), (c, i, a, b)


def test_investment():
    i = measures()["inv"].USA
    assert round(i[1929]) == 16 and round(i[1932]) == 2 and round(i[1937]) == 13 and round(i[1938]) == 8


def test_jobs_and_groups():
    j = jobs().set_index("year")
    assert j.USA.idxmax() == 1933 and j.NLD.idxmax() == 1935
    names = sum(GROUPS.values(), [])
    assert len(names) == len(set(names))
