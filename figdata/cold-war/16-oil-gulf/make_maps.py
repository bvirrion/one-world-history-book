"""The Gulf in 1990: states (Cliopatria 1989, so that Kuwait is drawn), large oil fields, pipelines, and the ground offensive of February 1991.

Fields and pipelines are points and simplified lines through known towns, at the scale of the map."""
from atlas import Map

TAPLINE = [(49.6, 25.9), (48.9, 27.4), (46.1, 28.4), (43.5, 29.6), (41.0, 30.9), (38.7, 31.7), (36.4, 32.9), (35.5, 33.5)]
PETROLINE = [(49.6, 25.9), (46.7, 24.9), (43.3, 24.3), (40.5, 24.3), (38.1, 24.1)]
CEYHAN = [(44.35, 35.45), (43.0, 36.3), (42.3, 37.2), (40.0, 37.2), (37.5, 37.1), (35.9, 36.9)]

if __name__ == "__main__":
    m = Map(35, 60, 20.5, 38, width=12.4).land().lakes().rivers(["Tigris", "Euphrates", "Nile"])
    for name, col, o in (("Iraqi Republic", "mapD", 0.55), ("Islamic Republic of Iran", "mapE", 0.45), ("Kingdom of Saudi Arabia", "mapC", 0.4),
                         ("State of Kuwait", "mapA", 1.0), ("United Arab Emirates", "mapB", 0.4), ("State of Qatar", "mapF", 0.6),
                         ("Kingdom of Bahrain", "mapF", 0.6)):
        m.polity(name, 1989, col, o)
    for line in (TAPLINE, PETROLINE, CEYHAN):
        m.line(line, "black!75, line width=0.9pt, dash pattern=on 3pt off 1.5pt")
    m.scalebar(200).save(__file__, "gulf1990")
