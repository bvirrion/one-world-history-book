"""Map of chapter 8: Europe in the borders of 1924 (Cliopatria)."""
from atlas import Map

NEW = ["Republic of Finland", "Estonia", "Republic of Latvia", "Republic of Lithuania", "Second Polish Republic",
       "Czechoslovakia", "Kingdom of Yugoslavia", "Irish Free State"]
LOST = ["Weimar Republic", "Republic of Austria", "Kingdom of Hungary", "Kingdom of Bulgaria"]

if __name__ == "__main__":
    m = Map(-11, 43, 36, 62.5, width=14.6).land().lakes()
    for s in NEW:
        m.polity(s, 1924, "mapB", opacity=0.5)
    m.polity("Kingdom of Romania", 1924, "mapC", opacity=0.45)
    for s in LOST:
        m.polity(s, 1924, "mapA", opacity=0.45)
    m.polity("Free City of Danzig", 1924, "mapD", opacity=0.8)
    m.scalebar(500, corner="sw")
    m.save(__file__, "europe1924")
