"""Printing per year in German-speaking cities (Dittmar and Seabold 2019), and signatures (Chartier)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    d = load_cited(__file__, "output")
    n = d["last"] - d["first"] + 1
    d["row"] = range(1, len(d) + 1)
    d["religious_py"] = (d["religious"] / n).round(0).astype(int)
    d["other_py"] = (d["publications"] / n).round(0).astype(int) - d["religious_py"]
    write_table(d[["row", "religious_py", "other_py"]], __file__, "output")
    s = load_cited(__file__, "signatures")
    s["row"] = range(1, len(s) + 1)
    write_table(s[["row", "men", "women"]], __file__, "signatures")
