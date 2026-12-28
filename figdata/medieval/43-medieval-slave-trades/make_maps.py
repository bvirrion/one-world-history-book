"""Map of the chapter on the medieval slave trades: seas, rivers and land; the routes are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-19, 66, -12, 61, width=11.8).land().lakes().rivers(["Volga", "Dnieper", "Danube", "Rhine", "Nile", "Niger", "Euphrates", "Tigris", "Don", "Elbe"])
    m.scalebar(1000)
    m.save(__file__, "routes")
