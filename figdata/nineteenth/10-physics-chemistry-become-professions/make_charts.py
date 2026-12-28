"""Chapter 10 of Book 6: Joule's results for the mechanical equivalent of heat; Nobel prizes by country of work."""
from cited import load_cited
from figout import write_table

BTU_J, FTLB_J = 1055.056, 1.355818  # joules

if __name__ == "__main__":
    j = load_cited(__file__, "joule")[["year", "ftlb"]].astype(float)
    j["year"] = j.year.astype(int)
    j["now"] = round(BTU_J / FTLB_J, 1)
    write_table(j, __file__, "joule")
    n = load_cited(__file__, "nobel")[["country", "n"]]
    n["n"] = n.n.astype(int)
    n["pos"] = range(len(n))
    write_table(n[["pos", "n"]], __file__, "nobel")
