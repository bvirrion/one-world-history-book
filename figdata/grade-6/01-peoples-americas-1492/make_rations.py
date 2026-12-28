"""Maize bread at each meal for a child, by age, after the painted pages and notes of the Codex Mendoza."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    write_table(load_cited(__file__, "rations")[["age", "rolls"]], __file__, "rations")
