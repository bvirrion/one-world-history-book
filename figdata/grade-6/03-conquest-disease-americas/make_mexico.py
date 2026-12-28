"""Five estimates of the people of central Mexico in 1519, after McCaa and Koch and others."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "mexico")
    t.insert(0, "row", range(len(t), 0, -1))
    write_table(t[["row", "million"]], __file__, "mexico")
