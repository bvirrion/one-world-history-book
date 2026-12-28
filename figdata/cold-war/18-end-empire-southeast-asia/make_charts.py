"""GDP per person of five countries of Southeast Asia, 1950-1970 (Maddison 2023)."""
from econdata import maddison
from figout import write_table

if __name__ == "__main__":
    d = maddison(["IDN", "MYS", "PHL", "MMR", "THA"], since=1950, until=1970)
    write_table(d.pivot(index="year", columns="iso3", values="gdppc").reset_index(), __file__, "gdppc")
