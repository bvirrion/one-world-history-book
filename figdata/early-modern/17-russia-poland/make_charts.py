"""Area of the lands ruled from Moscow or St Petersburg, 1500-1796, measured on the polygons of Cliopatria (our own computation,
as printed by figdata/lib/atlas.py)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "area")
    assert d["area"].is_monotonic_increasing
    write_table(d[["year", "area"]], __file__, "area")
