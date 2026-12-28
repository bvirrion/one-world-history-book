"""Maps of chapter 1: Europe in 1950, and the zones of Germany with the three air corridors to Berlin."""
from atlas import Map

SOVIET_SIDE = ["Socialist Republic of Romania", "Czechoslovakia", "German Democratic Republic", "People's Republic of Bulgaria",
               "Hungarian People's Republic", "People's Socialist Republic of Albania"]
NATO = ["French Fourth Republic", "Republic of Italy", "Netherlands", "Kingdom of Belgium", "Luxembourg", "Kingdom of Norway",
        "Denmark", "United Kingdom"]


def europe():
    m = Map(-10, 42, 35, 62, width=15).land()
    for s in NATO:
        m.polity(s, 1950, "mapB")
    m.polity("Estado Novo", 1950, "mapB")
    m.polity("Federal Republic of Germany", 1950, "mapF")
    m.polity("Union of Soviet Socialist Republics", 1953, "mapA", opacity=0.75)
    for s in SOVIET_SIDE:
        m.polity(s, 1950, "mapA", opacity=0.35)
    m.polity("Republic of Poland", 1953, "mapA", opacity=0.35)      # the atlas has no Poland for 1950
    m.polity("Socialist Federal Republic of Yugoslavia", 1950, "mapE")
    m.lakes().scalebar(500).save(__file__, "europe1950")


def germany():
    m = Map(5, 16, 47, 55.3, width=8.6).land()
    m.polity("Federal Republic of Germany", 1950, "mapB", opacity=0.3)
    m.polity("German Democratic Republic", 1950, "mapA", opacity=0.4)
    m.lakes().scalebar(100).save(__file__, "germany1948")


if __name__ == "__main__":
    europe()
    germany()
