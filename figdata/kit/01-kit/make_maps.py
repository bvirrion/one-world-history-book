"""The maps of the kit sheet (sources/kit/kit.tex): how atlas is used."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 62, 20, 56, width=15).land().lakes().rivers(["Danube", "Nile", "Rhine", "Tigris", "Euphrates"])
    m.polity("Roman Empire", 117, "mapA").polity("Parthian Empire", 117, "mapB")
    m.area([(8, 50), (24, 52), (22, 48.8), (12, 48.9)], "mapC")
    m.scalebar(1000)
    m.save(__file__, "rome117")
    Map(100, 290, -50, 55, width=15).land().scalebar(3000).save(__file__, "pacific")
