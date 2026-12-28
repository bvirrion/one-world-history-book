"""Map of chapter 7: Soviet Russia and its western neighbours in the borders of 1924 (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(20, 76, 43.5, 68, width=14.6).land().lakes().rivers(["Volga", "Don"])
    m.polity("Union of Soviet Socialist Republics", 1924, "mapC", opacity=0.4)
    for s in ["Republic of Finland", "Estonia", "Republic of Latvia", "Republic of Lithuania", "Second Polish Republic"]:
        m.polity(s, 1924, "mapB", opacity=0.45)
    m.scalebar(500, corner="se")
    m.save(__file__, "civilwar")
