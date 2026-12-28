"""Chapter 17 of Book 2: killed and wounded in action in the French army and its allies, by year (Bodart 1916)."""
from cited import load_cited
from figout import write_table


def losses():
    d = load_cited(__file__, "losses")
    d["killed_k"] = (d.killed / 1000).round(2)
    d["wounded_k"] = (d.wounded / 1000).round(2)
    return d[["year", "killed_k", "wounded_k"]]


if __name__ == "__main__":
    write_table(losses(), __file__, "losses")
