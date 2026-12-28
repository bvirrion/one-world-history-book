"""Chapter 8: the Egyptian army as Nasir-i Khusraw was told of it in 1047 (Schefer 1881, p. 138-139)."""
from pathlib import Path

ROWS = [("Kutama Berbers (horse)", 20), ("Batilis, from the Maghreb (horse)", 15), ("Masmuda, black soldiers", 20), ("``Easterners'', Turks and Persians", 10),
        ("slaves bought for money", 30), ("Bedouins of the Hijaz (horse)", 50), ("other slaves, black and white", 30), ("palace foot", 10), ("Zanj, with the sword", 30)]

if __name__ == "__main__":
    out = Path(__file__).parent / "out"
    out.mkdir(exist_ok=True)
    total = sum(n for _, n in ROWS)
    assert total == 215
    with open(out / "army1047.csv", "w") as f:
        f.write("pos,thousand\n")
        for i, (_, n) in enumerate(ROWS):
            f.write("%d,%d\n" % (len(ROWS) - i, n))
