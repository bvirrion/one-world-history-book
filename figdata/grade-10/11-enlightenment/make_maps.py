"""Europe in 1781: six monarchies; the years of their laws on belief are written in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 41, 36, 61.5, width=14.4).land()
    for name, c in [("Kingdom of France", "mapA"), ("Habsburg Monarchy", "mapB"), ("Russian Empire", "mapC"),
                    ("Kingdom of Prussia", "mapD"), ("Kingdom of Portugal", "mapE"), ("Kingdom of Great Britain", "mapF")]:
        m.polity(name, 1781, c)
    m.scalebar(500, corner="se")
    m.save(__file__, "belief1781")
