"""Chapter 9: soldiers by province (Qudama, trans. de Goeje 1889, p. 196-199) and gold in the nomisma (Athanassopoulou-Penna 1990, p. 93-94)."""
from pathlib import Path

ASIA = [("Anatolics", 15), ("Paphlagonia", 10), ("Bucellarians", 8), ("Opsikion", 6), ("Thracesians", 6), ("Seleucia", 5),
        ("Cappadocia", 4), ("Charsianon", 4), ("Armeniacs", 4), ("Chaldia", 4), ("Optimates", 4)]
# lowest fineness given for each period; Romanos IV: "below 18", drawn at 18
CARATS = [23, 19.5, 18, 10, 8]

if __name__ == "__main__":
    out = Path(__file__).parent / "out"
    out.mkdir(exist_ok=True)
    assert sum(n for _, n in ASIA) == 70
    with open(out / "army840.csv", "w") as f:
        f.write("pos,thousand\n")
        for i, (_, n) in enumerate(ASIA):
            f.write("%d,%d\n" % (len(ASIA) - i, n))
    with open(out / "carats.csv", "w") as f:
        f.write("pos,carats\n")
        for i, c in enumerate(CARATS):
            f.write("%d,%s\n" % (i + 1, c))
