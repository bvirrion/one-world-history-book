"""Spain divided: the two zones in the first weeks of the war and after April 1938."""
from atlas import Map


def zones(year, name):
    """The southern edge leaves out Morocco: the set of borders gives its Spanish zone to the Republic in 1938, wrongly."""
    m = Map(-10, 5, 35.95, 44, width=7.3).land().lakes()
    m.polity("Second Spanish Republic", year, "ocBlue", opacity=0.30)
    m.polity("Spanish Nationalists", year, "ocRed", opacity=0.30)
    m.scalebar(200, corner="sw")
    m.save(__file__, name)


if __name__ == "__main__":
    zones(1936, "zones1936")
    zones(1938, "zones1938")
