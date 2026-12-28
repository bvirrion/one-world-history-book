"""Europe after the treaties of Utrecht, and the world on the eve of the Seven Years' War; places are set in the chapter."""
from atlas import Map

if __name__ == "__main__":
    e = Map(-12, 27, 35, 59.5, width=11.4).land().rivers(["Rhine", "Danube"])
    for name, c in [("Kingdom of France", "mapB"), ("Kingdom of Spain", "mapD"), ("Habsburg Monarchy", "mapC"),
                    ("Kingdom of Great Britain", "mapA"), ("House of Savoy", "mapE")]:
        e.polity(name, 1716, c)
    e.scalebar(500, "se")
    e.save(__file__, "utrecht")
    w = Map(-125, 130, -36, 62, width=14.4).land()
    for name, c in [("British Colonial Empire", "mapA"), ("Kingdom of Great Britain", "mapA"), ("Kingdom of Prussia", "mapC"),
                    ("Kingdom of France", "mapB"), ("New France", "mapB")]:
        try:
            w.polity(name, 1755, c)
        except Exception as x:
            print("left out:", name, str(x)[:80])
    w.save(__file__, "world1755")
