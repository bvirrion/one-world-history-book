"""The Arab lands about 1935, with the oil finds and the pipelines; the partition of Palestine proposed in 1937.

Cliopatria gives the states of 1935 but neither Palestine nor Transjordan: both are drawn by hand, hatched. The frontier of 1937 follows
the description in the Report of the Palestine Royal Commission, chapter XXII, sections 20 and 22, simplified to the places it names."""
from atlas import Map

COAST = [(34.22, 31.32), (34.36, 31.43), (34.46, 31.55), (34.55, 31.68), (34.64, 31.82), (34.70, 31.93), (34.77, 32.08), (34.82, 32.20), (34.87, 32.40),
         (34.91, 32.60), (34.95, 32.75), (34.97, 32.83), (35.02, 32.82), (35.06, 32.86), (35.07, 32.91), (35.08, 33.00), (35.10, 33.09)]
NORTH = [(35.20, 33.10), (35.32, 33.06), (35.46, 33.09), (35.50, 33.12), (35.52, 33.28), (35.57, 33.29), (35.66, 33.24), (35.62, 33.10), (35.64, 32.95),
         (35.65, 32.78), (35.57, 32.65)]
JORDAN = [(35.57, 32.65), (35.56, 32.54), (35.57, 32.34), (35.57, 32.20), (35.54, 32.10), (35.53, 31.90), (35.55, 31.76), (35.50, 31.60), (35.47, 31.46),
          (35.45, 31.20), (35.40, 31.00), (35.30, 30.80), (35.18, 30.50), (35.16, 30.30), (35.06, 29.95), (34.97, 29.55)]
SINAI = [(34.90, 29.49), (34.60, 30.30), (34.52, 30.52), (34.40, 30.90), (34.27, 31.22), (34.22, 31.32)]
PALESTINE = COAST + NORTH + JORDAN[1:] + SINAI
TRANSJORDAN = JORDAN + [(34.96, 29.36), (36.07, 29.19), (36.50, 29.50), (37.50, 30.00), (37.67, 30.34), (38.00, 30.50), (37.00, 31.50), (39.00, 32.00),
                        (39.20, 32.16), (38.79, 33.37), (36.84, 32.31), (36.40, 32.38), (35.95, 32.72), (35.75, 32.75)]

# Peel, section 20: a little north of Beisan, edge of Jezreel, near Megiddo, over Carmel, eastern edge of the plain, west of Tulkarm
PEEL_NORTH = [(35.56, 32.54), (35.45, 32.52), (35.33, 32.54), (35.18, 32.57), (35.08, 32.55), (35.03, 32.45), (35.01, 32.36), (34.98, 32.30), (34.99, 32.20),
              (34.98, 32.10), (34.98, 32.02)]
CORRIDOR_N = [(34.98, 32.02), (35.05, 31.93), (35.15, 31.88), (35.23, 31.87), (35.29, 31.80), (35.28, 31.68), (35.20, 31.66)]
CORRIDOR_S = [(35.20, 31.66), (35.12, 31.75), (35.00, 31.80), (34.95, 31.86)]
CORRIDOR_W = [(34.76, 32.04), (34.84, 32.05), (34.90, 32.02), (34.98, 32.02)]
PEEL_SOUTH = [(34.95, 31.86), (34.86, 31.80), (34.80, 31.75), (34.60, 31.75)]
JAFFA = [(34.73, 32.01), (34.80, 32.01), (34.80, 32.08), (34.73, 32.08)]      # to the Arab state, with a belt round it
NAZARETH = [(35.27, 32.72), (35.32, 32.73), (35.33, 32.69), (35.28, 32.68)]

if __name__ == "__main__":
    m = Map(24, 62, 12, 42, width=11).land().lakes()
    m.polity("French Mandate for Syria and Lebanon", 1935, "mapB", 0.5).polity("Kingdom of Iraq", 1935, "mapA", 0.45)
    m.polity("Kingdom of Egypt", 1935, "mapD", 0.4).polity("Kingdom of Hejaz and Nejd", 1935, "mapC", 0.45)
    m.polity("Pahlavi Dynasty", 1935, "mapF", 0.4)
    m.area(PALESTINE, "mapA").area(TRANSJORDAN, "mapA")
    m.line([(44.39, 35.47), (43.5, 34.9), (42.36, 34.14)], "black, line width=1.3pt")
    m.line([(42.36, 34.14), (40.0, 34.4), (38.28, 34.56), (36.7, 34.7), (35.85, 34.45)], "black, line width=1.3pt")
    m.line([(42.36, 34.14), (40.3, 33.05), (38.0, 32.35), (36.2, 32.4), (35.57, 32.6), (35.05, 32.82)], "black, line width=1.3pt")
    m.rivers(["Nile", "Tigris", "Euphrates"]).scalebar(500).save(__file__, "arab_lands")

    p = Map(33.6, 36.4, 30.6, 33.45, width=8.2).land().lakes()
    jewish_n = PEEL_NORTH + CORRIDOR_W[-2:0:-1] + COAST[6:] + NORTH + [(35.57, 32.60)]
    jewish_s = PEEL_SOUTH + [c for c in COAST if 31.76 < c[1] < 32.04][0:] + CORRIDOR_W[1:3]
    p.area(jewish_n, "mapA").area(jewish_s, "mapA")
    arab = PEEL_NORTH + CORRIDOR_N[1:] + CORRIDOR_S[1:] + PEEL_SOUTH[1:] + COAST[3::-1] + SINAI[-2::-1] + JORDAN[:1:-1]
    p.area(arab, "mapC")
    p.line(CORRIDOR_W[:1] + CORRIDOR_W[1:] + CORRIDOR_N[1:] + CORRIDOR_S[1:] + [(34.90, 31.96), (34.76, 32.02), (34.76, 32.04)],
           "draw=black!60, line width=0.3pt, fill=black!30")
    p.line(NAZARETH + NAZARETH[:1], "draw=black!60, line width=0.3pt, fill=black!30")
    p.line(PALESTINE + PALESTINE[:1], "black!55, line width=0.5pt")
    p.line(JAFFA + JAFFA[:1], "draw=black!60, line width=0.3pt, fill=mapC")
    p.line(PEEL_NORTH, "black, line width=1.2pt").line(PEEL_SOUTH, "black, line width=1.2pt")
    p.scalebar(25, "se").save(__file__, "peel")
