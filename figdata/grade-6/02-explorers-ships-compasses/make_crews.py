"""Crews that left and came home on two voyages: da Gama 1497-99 (Castanheda) and Magellan and Elcano 1519-22 (on the Victoria)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "crews")
    t.insert(0, "row", range(1, len(t) + 1))
    write_table(t[["row", "left", "home"]], __file__, "crews")
