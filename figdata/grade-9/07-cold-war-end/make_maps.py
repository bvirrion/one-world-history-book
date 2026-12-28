"""Maps of chapter 54 of Book 1: Europe in 1962 and the world in 1980 with its two blocs."""
from atlas import Map

EUROPE_NATO = ["Kingdom of Norway", "Denmark", "United Kingdom", "Netherlands", "Kingdom of Belgium", "Luxembourg", "French Fifth Republic",
               "Federal Republic of Germany", "Estado Novo", "Republic of Italy", "Kingdom of Greece", "Republic of Turkey"]
PACT = ["Republic of Poland", "German Democratic Republic", "Hungarian People's Republic", "Socialist Republic of Romania", "People's Republic of Bulgaria"]
WORLD_NATO = ["United States of America", "Canada", "Republic of Iceland", "Kingdom of Norway", "Denmark", "United Kingdom", "Netherlands",
              "Kingdom of Belgium", "French Fifth Republic", "Federal Republic of Germany", "Portugal", "Republic of Italy",
              "Third Hellenic Republic", "Republic of Turkey"]
ALLIES = ["Japan", "Republic of Korea", "Republic of the Philippines", "Commonwealth of Australia", "New Zealand"]
FRIENDS = ["Mongolian People's Republic", "Communist Cuba", "Socialist Republic of Vietnam"]


def europe():
    m = Map(-10, 42, 35, 62, width=12.5).land()
    for s in EUROPE_NATO:
        m.polity(s, 1962, "mapB", opacity=0.6)
    m.polity("Union of Soviet Socialist Republics", 1962, "mapA", opacity=0.75)
    for s in [*PACT, "Czechoslovakia"]:
        m.polity(s, 1962, "mapA", opacity=0.4)
    m.polity("Socialist Federal Republic of Yugoslavia", 1962, "mapE")
    m.polity("People's Socialist Republic of Albania", 1962, "mapE")
    m.lakes().scalebar(500).save(__file__, "europe1962")


def world():
    m = Map(-128, 180, -48, 76, width=14.8).land()
    for s in WORLD_NATO:
        m.polity(s, 1980, "mapB", opacity=0.7)
    for s in ALLIES:
        m.polity(s, 1980, "mapB", opacity=0.3)
    for s in ["Union of Soviet Socialist Republics", *PACT]:
        m.polity(s, 1980, "mapA", opacity=0.7)
    m.polity("Czechoslovakia", 1968, "mapA", opacity=0.7)       # the atlas stops in 1968; the borders were the same in 1980
    for s in FRIENDS:
        m.polity(s, 1980, "mapA", opacity=0.3)
    m.polity("Republic of Afghanistan", 1978, "mapA", opacity=0.3)   # outline of 1978; occupied since December 1979
    m.polity("People's Republic of China", 1980, "mapC", opacity=0.5)
    m.lakes().save(__file__, "world1980")


if __name__ == "__main__":
    europe()
    world()
