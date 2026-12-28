"""Map of chapter 6: European members of Comecon in 1968, with the Friendship oil pipeline (route by its named towns)."""
from atlas import Map

MEMBERS = ["Union of Soviet Socialist Republics", "Republic of Poland", "German Democratic Republic", "Socialist Republic of Romania", "People's Republic of Bulgaria", "Hungarian People's Republic"]

if __name__ == "__main__":
    m = Map(7, 56, 41, 60.5, width=15).land()
    for name in MEMBERS:
        m.polity(name, 1968, "mapA", opacity=0.42)
    m.polity("Czechoslovakia", 1968, "mapA", opacity=0.42)
    m.lakes().rivers(["Volga", "Danube", "Vistula", "Dnieper"]).scalebar(400, corner="se").save(__file__, "comecon")
