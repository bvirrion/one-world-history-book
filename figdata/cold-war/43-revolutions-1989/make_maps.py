"""Central and eastern Europe in 1989, the six allies of the Soviet Union in red (places read from an atlas)."""
from atlas import Map

SIX = ["Republic of Poland", "German Democratic Republic", "Hungarian People's Republic", "People's Republic of Bulgaria",
       "Socialist Republic of Romania"]

if __name__ == "__main__":
    m = Map(6, 32, 41, 55.6, width=13.5).land()
    for s in SIX:
        m.polity(s, 1989, "mapA", 0.5)
    m.polity("Czechoslovakia", 1968, "mapA", 0.5)  # the atlas has no row for the federation in 1989; same borders
    m.polity("Union of Soviet Socialist Republics", 1989, "mapA", 0.18)
    m.polity("Federal Republic of Germany", 1989, "mapB", 0.4)
    m.polity("Second Republic of Austria", 1989, "mapE", 0.4)
    m.polity("Socialist Federal Republic of Yugoslavia", 1989, "mapC", 0.35)
    m.polity("People's Socialist Republic of Albania", 1989, "mapC", 0.35)
    m.scalebar(200).save(__file__, "europe1989")
