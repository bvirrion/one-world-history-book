"""Africa about 1935 by ruling power, with the Congo-Ocean railway and two paths of labour to the Rand."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-19, 52, -36, 38, width=11).land()
    m.polity("French Africa", 1935, "mapB", 0.45).polity("British Africa", 1935, "mapA", 0.45)
    m.polity("British Gold Coast", 1935, "mapA", 0.45)   # two rings: the Gold Coast and Nigeria under one name
    m.polity("South Africa", 1935, "mapF", 0.45).polity("Belgian Congo", 1935, "mapC", 0.45)
    m.polity("Estado Novo", 1935, "mapD", 0.45).polity("Italian Africa", 1935, "mapE", 0.5)
    m.line([(11.86, -4.78), (12.67, -4.2), (14.35, -4.28), (15.27, -4.27)], "black, line width=1.6pt")
    m.line([(35, -15.8), (32.5, -20), (30.5, -24.5), (28.6, -26)], "black, line width=0.9pt, densely dashed, ->")
    m.line([(23.1, -15.3), (24.5, -20), (26.5, -24.5), (27.8, -26)], "black, line width=0.9pt, densely dashed, ->")
    m.save(__file__, "africa")
