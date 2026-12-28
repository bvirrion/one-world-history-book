"""Map of chapter 4: central and eastern Europe in 1968."""
from atlas import Map

PACT = ["Union of Soviet Socialist Republics", "Republic of Poland", "German Democratic Republic", "Hungarian People's Republic",
        "People's Republic of Bulgaria"]

if __name__ == "__main__":
    m = Map(8, 32, 42, 55.5, width=14).land()
    for s in PACT:
        m.polity(s, 1968, "mapA", opacity=0.45)
    m.polity("Czechoslovakia", 1968, "mapH", opacity=0.6)
    m.polity("Socialist Republic of Romania", 1968, "mapA", opacity=0.2)
    m.polity("Socialist Federal Republic of Yugoslavia", 1968, "mapE")
    m.polity("Federal Republic of Germany", 1968, "mapB", opacity=0.5)
    m.polity("Second Republic of Austria", 1968, "mapB", opacity=0.2)
    m.polity("Republic of Italy", 1968, "mapB", opacity=0.5)
    m.lakes().rivers(["Danube", "Vistula", "Elbe"]).scalebar(200).save(__file__, "east1968")
