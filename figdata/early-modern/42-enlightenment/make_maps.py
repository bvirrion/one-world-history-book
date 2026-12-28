"""Europe in 1770: the powers whose rulers took up the new ideas, and the towns where books were written and printed."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-11, 41, 36, 61.5, width=14.4).land()
    for name, c in [("Kingdom of France", "mapA"), ("Habsburg Monarchy", "mapB"), ("Russian Empire", "mapC"),
                    ("Kingdom of Prussia", "mapD"), ("Kingdom of Portugal", "mapE")]:
        m.polity(name, 1770, c)
    m.scalebar(500, corner="se")
    m.save(__file__, "europe1770")
