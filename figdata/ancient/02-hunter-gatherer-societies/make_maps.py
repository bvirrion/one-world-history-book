"""Western Eurasia and north-east Africa with the sites of the chapter; today's coasts."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-10, 58, 19, 60, width=13.2).land().lakes().rivers()
    m.scalebar(1000)
    m.save(__file__, "sites")
