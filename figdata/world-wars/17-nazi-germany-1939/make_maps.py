"""Map of chapter 17: Germany in 1936, at the end of 1938 and in 1939 (Cliopatria)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(5, 25, 45.5, 56, width=10.6).land().lakes()
    m.polity("Nazi Germany", 1939, "mapA", opacity=0.28)
    m.polity("Nazi Germany", 1938, "mapA", opacity=0.30)
    m.polity("Nazi Germany", 1936, "mapA", opacity=0.45)
    m.rivers(["Rhine", "Danube", "Vistula", "Elbe"])
    m.scalebar(200, corner="se")
    m.save(__file__, "germany3639")
