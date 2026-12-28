"""Chapter 11 of Book 6: Mendel's ratios, plant by plant and experiment by experiment."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "ten")[["plant", "round", "angular"]].astype(int)
    t["ratio"] = (t["round"] / t.angular).round(2)
    write_table(t[["plant", "ratio"]], __file__, "ten")
    s = load_cited(__file__, "seven")[["expt", "dominant", "recessive"]].astype(int)
    s["ratio"] = (s.dominant / s.recessive).round(2)
    write_table(s[["expt", "ratio"]], __file__, "seven")
