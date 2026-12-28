"""Chapter 28 of Book 6: captives shipped across the Atlantic by 25 years, and Kaufmann and Pape's table of the cost to Britain."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "embarked")
    write_table(d[["mid", "thousand"]], __file__, "embarked")
    c = load_cited(__file__, "cost")
    c = c.iloc[::-1].reset_index(drop=True)
    c["row"] = range(1, len(c) + 1)
    write_table(c[["row", "share"]], __file__, "cost")
