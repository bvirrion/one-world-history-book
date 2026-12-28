"""Silver registered at Potosi, tonnes a year, means of five years, 1551-1660 (Munro 1999, after Bakewell)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    write_table(load_cited(__file__, "potosi")[["year", "tonnes"]], __file__, "potosi")
