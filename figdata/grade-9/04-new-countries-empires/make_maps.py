"""Chapter 51 of Book 1: colonies of 1935 in Africa and southern Asia (Cliopatria); the years are typed in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-20, 142, -36, 39, width=12.6).land()
    for name in ("British Africa", "British Gold Coast", "British Raj", "British Colonial Empire"):
        m.polity(name, 1935, "mapA", 0.5)
    m.polity("French Africa", 1935, "mapB", 0.5).polity("French Indochina", 1935, "mapB", 0.5)
    m.polity("Belgian Congo", 1935, "mapE", 0.55).polity("Dutch East Indies", 1935, "mapD", 0.55).polity("Estado Novo", 1935, "mapC", 0.6)
    m.scalebar(2000)
    m.save(__file__, "colonies1935")
