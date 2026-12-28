"""Maps of chapter 28 of Book 2: African states about 1875 with the trade in slaves; Africa in 1913 (Cliopatria). Outlines without a data set are drawn from descriptions."""
from atlas import Map

BUGANDA = [(31.2, 0.9), (32.6, 1.3), (33.2, 0.4), (32.6, 0.1), (31.9, -0.4), (31.7, -1.0), (31.0, -0.6), (31.2, 0.9)]
SAMORI = [(-10.8, 8.9), (-11.2, 10.6), (-10.0, 12.2), (-8.2, 11.9), (-6.9, 10.6), (-7.6, 9.0), (-9.2, 8.4), (-10.8, 8.9)]
BAROTSE = [(21.0, -13.0), (24.0, -12.2), (27.0, -13.2), (27.6, -15.4), (26.4, -17.4), (24.0, -17.6), (22.0, -17.2), (20.6, -15.2), (21.0, -13.0)]

if __name__ == "__main__":
    m = Map(-19, 53, -36, 34, width=10.6).land().lakes().rivers(["Niger", "Nile", "Congo", "Zambezi"])
    m.polity("Sokoto Caliphate", 1875, "mapA", opacity=0.6)
    m.polity("Ashanti Empire", 1875, "mapD", opacity=0.55)
    m.polity("Ethiopian Empire", 1875, "mapB", opacity=0.55)
    m.polity("Zululand", 1875, "mapA", opacity=0.7)
    m.polity("Khedivate of Egypt", 1875, "mapE", opacity=0.35)
    m.polity("South African Republic", 1875, "gray", opacity=0.45)
    m.polity("Free Orange State", 1875, "gray", opacity=0.45)
    for a, c in ((BUGANDA, "mapD"), (SAMORI, "mapB"), (BAROTSE, "mapC")):
        m.area(a, c)
    m.scalebar(1000)
    m.save(__file__, "africa-1875")
    n = Map(-19, 53, -36, 38, width=10.6).land().lakes()
    n.polity("British Africa", 1913, "mapA")
    n.polity("British Gold Coast", 1913, "mapA")
    n.polity("French Africa", 1913, "mapB")
    n.polity("German Africa", 1913, "mapC")
    n.polity("Portuguese Republic", 1913, "mapD")
    # The data set leaves the south-east of Angola blank up to 1913 (border with Barotseland settled by the award of 1905).
    n.area([(17.9, -13.3), (22.2, -13.3), (22.2, -17.5), (17.9, -17.5)], "mapD")
    n.polity("Belgian Congo", 1913, "mapF")
    n.polity("Italian Africa", 1913, "mapE")
    n.polity("(Spanish Empire)", 1913, "mapG")
    n.scalebar(1000)
    n.save(__file__, "africa-1913")
