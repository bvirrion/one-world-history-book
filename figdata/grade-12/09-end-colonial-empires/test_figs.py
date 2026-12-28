import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from make_charts import members, output  # noqa: E402


def test_members():
    m = members().set_index("year")
    assert m.loc[1945, "all"] == 51 and m.loc[1960, "all"] == 99 and m.loc[1991, "all"] == 166
    assert m.africa[1959] == 10 and m.africa[1960] == 26 and m.africa[1990] == 52


def test_output():
    d = output().set_index("year").round()
    print(d.loc[[1950, 1960, 1970, 1980, 1991]])
    assert len(d) == 42
