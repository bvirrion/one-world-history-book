"""Map of the chapter on the Black Death: land and rivers; places, dates and routes are drawn in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-12, 58, 27, 63, width=11.8).land().lakes().rivers(["Volga", "Dnieper", "Danube", "Rhine", "Nile", "Don", "Rhone"])
    m.scalebar(500)
    m.save(__file__, "spread")
