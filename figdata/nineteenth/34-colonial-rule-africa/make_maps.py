"""Map of chapter 34 of Book 6: Africa south of the Sahara in 1909 (Cliopatria), with five railways in outline."""
from atlas import Map

RAIL = [
    [(39.67, -4.05), (38.6, -3.4), (36.82, -1.28), (36.07, -0.3), (34.76, -0.1)],
    [(13.45, -5.83), (14.3, -5.3), (15.3, -4.35)],
    [(-1.7, 4.93), (-2.0, 5.6), (-1.62, 6.69)],
    [(3.4, 6.45), (3.9, 7.4)],
    [(14.53, -22.68), (15.9, -21.9), (17.08, -22.56)],
]

if __name__ == "__main__":
    m = Map(-18, 52, -36, 20, width=8.6).land().lakes()
    m.polity("British Africa", 1909, "mapA", opacity=0.45)
    m.polity("British Gold Coast", 1909, "mapA", opacity=0.45)
    m.polity("Colony of Natal", 1909, "mapA", opacity=0.45)
    m.polity("French Africa", 1909, "mapB", opacity=0.45)
    m.polity("German Africa", 1909, "mapC", opacity=0.45)
    m.polity("Kingdom of Portugal", 1909, "mapD", opacity=0.45)
    # The data set leaves the south-east of Angola blank up to 1913 (border with Barotseland settled by the award of 1905).
    m.area([(17.9, -13.3), (22.2, -13.3), (22.2, -17.5), (17.9, -17.5)], "mapD")
    m.polity("Belgian Congo", 1909, "mapF", opacity=0.45)
    m.polity("Italian Africa", 1909, "mapE", opacity=0.45)
    for r in RAIL:
        m.line(r, "black!80, line width=1.3pt")
    m.scalebar(1000)
    m.save(__file__, "rule1909")
