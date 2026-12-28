"""Africa under colonial rule in 1950; the years of independence are typed in the chapter."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-19, 53, -35.5, 38, width=12).land()
    m.polity("French Africa", 1950, "mapB", 0.5).polity("British Africa", 1950, "mapA", 0.5).polity("British Gold Coast", 1950, "mapA", 0.5)
    m.polity("Belgian Congo", 1950, "mapE", 0.55).polity("Estado Novo", 1950, "mapC", 0.6)
    m.scalebar(1000).save(__file__, "africa1950")
