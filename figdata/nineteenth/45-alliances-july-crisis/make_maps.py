"""Chapter 45 of Book 6: Europe in July 1914 and its two groups of powers (Cliopatria, approximate borders)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 44, 35, 62, width=14.5).land()
    for name in ("German Empire", "Austria-Hungary"):
        m.polity(name, 1914, "mapB")
    m.polity("Kingdom of Italy", 1914, "mapB", opacity=0.22)
    for name in ("French Third Republic", "Russian Empire"):
        m.polity(name, 1914, "mapA")
    m.polity("United Kingdom", 1914, "mapA", opacity=0.22)
    m.lakes().save(__file__, "europe-1914")
