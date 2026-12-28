"""Share of silver in the main silver coin, AD 64-270 (Marussi and others 2022, introduction); the last value is an upper limit."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "silver")
    write_table(d[["year", "silver"]], __file__, "silver")
