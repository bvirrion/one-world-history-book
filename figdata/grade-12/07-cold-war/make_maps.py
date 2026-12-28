"""Map of chapter 35: the two alliances in 1962, with the places of the chapter."""
from atlas import Map

NATO = ["United States of America", "Canada", "Republic of Iceland", "Kingdom of Norway", "Denmark", "United Kingdom", "Netherlands",
        "Kingdom of Belgium", "French Fifth Republic", "Federal Republic of Germany", "Estado Novo", "Republic of Italy", "Kingdom of Greece",
        "Republic of Turkey"]
ALLIES = ["Japan", "Republic of Korea", "Republic of the Philippines", "Commonwealth of Australia"]
PACT = ["Union of Soviet Socialist Republics", "Republic of Poland", "German Democratic Republic", "Hungarian People's Republic",
        "Socialist Republic of Romania", "People's Republic of Bulgaria", "Czechoslovakia"]
OTHERS = ["Mongolian People's Republic", "Communist Cuba", "Democratic Republic of Vietnam", "Democratic People's Republic of Korea"]

if __name__ == "__main__":
    m = Map(-125, 155, -38, 72, width=15).land()
    for s in NATO:
        m.polity(s, 1962, "mapB", opacity=0.7)
    for s in ALLIES:
        m.polity(s, 1962, "mapB", opacity=0.3)
    for s in PACT:
        m.polity(s, 1962, "mapA", opacity=0.7)
    for s in OTHERS:
        m.polity(s, 1962, "mapA", opacity=0.35)
    m.polity("People's Republic of China", 1962, "mapC", opacity=0.5)
    m.lakes().save(__file__, "world1962")
