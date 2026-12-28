"""Publications a year in the German-speaking cities, religious and other, averages of three periods (Dittmar and Seabold 2019)."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    t = load_cited(__file__, "output")
    years = t["last"] - t["first"] + 1
    t["religious_py"] = (t["religious"] / years).round(1)
    t["other_py"] = ((t["publications"] - t["religious"]) / years).round(1)
    t.insert(0, "row", range(1, len(t) + 1))
    write_table(t[["row", "religious_py", "other_py"]], __file__, "output")
