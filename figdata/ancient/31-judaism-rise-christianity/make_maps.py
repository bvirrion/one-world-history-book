"""Maps of chapter 31: Judaea and its neighbours; the Roman Empire about AD 100 as a base for Christian communities."""
from atlas import Map

if __name__ == "__main__":
    m = Map(33.9, 36.7, 31.0, 33.5, width=9.2).land().lakes()
    river, lake = "mapB, line width=0.8pt", "fill=mapSea, draw=mapCoast, line width=0.25pt"
    m.line([(35.62, 33.15), (35.62, 32.88)], style=river)                      # the Jordan, schematic
    m.line([(35.57, 32.71), (35.55, 32.4), (35.57, 32.1), (35.53, 31.76)], style=river)
    m.line([(35.56, 32.86), (35.62, 32.89), (35.65, 32.82), (35.63, 32.74), (35.58, 32.70), (35.52, 32.79), (35.56, 32.86)], style=lake)
    m.line([(35.50, 31.76), (35.56, 31.77), (35.58, 31.60), (35.56, 31.40), (35.52, 31.30), (35.46, 31.18), (35.39, 31.10),
            (35.38, 31.22), (35.44, 31.33), (35.41, 31.45), (35.44, 31.62), (35.50, 31.76)], style=lake)       # the Dead Sea, outline before 1960
    m.scalebar(50, corner="se")
    m.save(__file__, "judaea")
    m = Map(-9, 45, 28, 51, width=15.4).land().lakes()
    m.polity("Roman Empire", 100, "mapA")
    m.scalebar(500)
    m.save(__file__, "communities")
