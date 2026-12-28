"""Strength of the armies of the First Crusade: what the texts say and what a modern historian estimates, in thousands."""
from cited import load_cited
from figout import write_table

if __name__ == "__main__":
    r = load_cited(__file__, "armies")
    r.insert(0, "y", range(len(r), 0, -1))
    for kind, name in (("report", "army_reports"), ("estimate", "army_estimate"), ("enemy", "army_enemy")):
        write_table(r[r["kind"] == kind][["y", "thousands"]], __file__, name)
