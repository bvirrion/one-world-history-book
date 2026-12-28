"""Chapter 39: the states under communist parties in 1975, and the places of the chapter."""
from atlas import Map

COMMUNIST = ["Union of Soviet Socialist Republics", "Republic of Poland", "German Democratic Republic",
             "Hungarian People's Republic", "Socialist Republic of Romania", "People's Republic of Bulgaria",
             "Mongolian People's Republic", "Communist Cuba", "People's Republic of China"]
OTHERS = [("Czechoslovakia", 1968)]          # the atlas stops in 1968; the borders were the same in 1975


def first(names, year):
    for n in names:
        try:
            m.polity(n, year, "mapA", opacity=0.55)
            return
        except Exception:
            continue
    print("missing:", names)


if __name__ == "__main__":
    m = Map(-125, 150, -38, 72, width=15).land()
    for s in COMMUNIST:
        first([s], 1975)
    for s, y in OTHERS:
        first([s], y)
    first(["People's Socialist Republic of Albania", "People's Republic of Albania", "Albania"], 1975)
    first(["Socialist Federal Republic of Yugoslavia", "Yugoslavia"], 1975)
    first(["Democratic People's Republic of Korea", "North Korea"], 1975)
    first(["Democratic Republic of Vietnam", "North Vietnam", "Socialist Republic of Vietnam"], 1975)
    first(["Democratic Kampuchea", "Khmer Rouge", "Cambodia"], 1976)
    first(["Lao People's Democratic Republic", "Laos", "Communist Laos"], 1976)
    m.lakes().save(__file__, "atheism1975")
