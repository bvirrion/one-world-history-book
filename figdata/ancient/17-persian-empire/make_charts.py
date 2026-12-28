"""Chapter 17: tribute of the Persian districts in Herodotus 3.90-94, turned into Euboic talents of silver."""
from cited import load_cited
from figout import write_table

MINAE_BABYLONIAN = 78        # a Babylonian talent holds 78 Euboic minae (editors' text of 3.89; the manuscripts have 70)
MINAE_EUBOIC = 60
GOLD_TO_SILVER = 13          # Herodotus 3.95


def tribute():
    d = load_cited(__file__, "tribute")
    silver = d.talents * MINAE_BABYLONIAN / MINAE_EUBOIC
    d["euboic"] = silver.where(d.metal == "silver", d.talents * GOLD_TO_SILVER)
    return d


if __name__ == "__main__":
    d = tribute().sort_values(["euboic", "district"], ascending=[True, False]).reset_index(drop=True)
    d["pos"] = range(1, len(d) + 1)
    write_table(d[["pos", "euboic"]], __file__, "tribute")
    print(",".join(f"{{{r.people}}}" for r in d.itertuples()))
