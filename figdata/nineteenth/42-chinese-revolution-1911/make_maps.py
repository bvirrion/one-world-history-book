"""Map of chapter 42: the Qing Empire in 1911 (Cliopatria), with the places and dates of the autumn."""
from atlas import Map

if __name__ == "__main__":
    m = Map(73, 136, 17.5, 54, width=11).land()
    m.polity("Qing Dynasty", 1911, "mapC", opacity=0.4)
    m.scalebar(1000)
    m.save(__file__, "china")
