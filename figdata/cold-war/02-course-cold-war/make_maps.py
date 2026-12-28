"""Maps of chapter 2: the alliances of 1980, and Cuba in October 1962."""
from atlas import Map

NATO = ["United States of America", "Canada", "Republic of Iceland", "Kingdom of Norway", "Denmark", "United Kingdom", "Netherlands",
        "Kingdom of Belgium", "French Fifth Republic", "Federal Republic of Germany", "Portugal", "Republic of Italy",
        "Third Hellenic Republic", "Republic of Turkey"]
ALLIES = ["Japan", "Republic of Korea", "Republic of the Philippines", "Commonwealth of Australia", "New Zealand"]
PACT = ["Union of Soviet Socialist Republics", "Republic of Poland", "German Democratic Republic", "Hungarian People's Republic",
        "Socialist Republic of Romania", "People's Republic of Bulgaria"]
COMECON = ["Mongolian People's Republic", "Communist Cuba", "Socialist Republic of Vietnam"]


def world():
    m = Map(-170, 180, -48, 78, width=15).land()
    for s in NATO:
        m.polity(s, 1980, "mapB", opacity=0.7)
    for s in ALLIES:
        m.polity(s, 1980, "mapB", opacity=0.3)
    for s in PACT:
        m.polity(s, 1980, "mapA", opacity=0.7)
    m.polity("Czechoslovakia", 1968, "mapA", opacity=0.7)       # the atlas stops in 1968; the borders were the same in 1980
    for s in COMECON:
        m.polity(s, 1980, "mapA", opacity=0.3)
    m.polity("People's Republic of China", 1980, "mapC", opacity=0.5)
    m.polity("Republic of Afghanistan", 1978, "mapE", opacity=0.6)   # whole country; the atlas cuts it in two from 1979
    m.lakes().save(__file__, "world1980")


def cuba():
    m = Map(-87, -70, 18.5, 30.5, width=11).land()
    m.polity("Communist Cuba", 1962, "mapA", opacity=0.45)
    m.polity("United States of America", 1962, "mapB", opacity=0.45)
    m.scalebar(200).save(__file__, "cuba1962")


if __name__ == "__main__":
    world()
    cuba()
