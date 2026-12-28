"""Air services from Europe to Asia and Australia at the end of 1935, straight lines between the places named in the Indian report on civil aviation for 1935-36."""
from atlas import Map

PLACES = {
    "Croydon": (-0.12, 51.36), "Paris": (2.35, 48.86), "Brindisi": (17.94, 40.63), "Alexandria": (29.90, 31.20), "Sharjah": (55.40, 25.35),
    "Karachi": (67.01, 24.86), "Bombay": (72.85, 19.09), "Madras": (80.27, 13.08), "Calcutta": (88.36, 22.57), "Rangoon": (96.16, 16.80),
    "Singapore": (103.85, 1.29), "Brisbane": (153.03, -27.47), "Amsterdam": (4.90, 52.37), "Batavia": (106.85, -6.21),
}
BRITISH = ["Brindisi", "Alexandria", "Sharjah", "Karachi", "Calcutta", "Rangoon", "Singapore", "Brisbane"]
RULED = {
    "mapB": ["United Kingdom", "British Raj", "Commonwealth of Australia", "British Colonial Empire", "British Africa", "British Empire", "Trucial States"],
    "mapC": ["Netherlands", "Dutch East Indies"],
    "mapE": ["French Third Republic", "French Indochina", "French Africa", "French Mandate for Syria and Lebanon"],
}


def pts(names):
    return [PLACES[n] for n in names]


if __name__ == "__main__":
    m = Map(-12, 157, -40, 58, width=13.2).land()
    for colour, names in RULED.items():
        for n in names:
            m.polity(n, 1935, colour, 0.4)
    m.line(pts(["Amsterdam", "Karachi", "Batavia"]), "omThm, line width=1.1pt, dashed")
    m.line(pts(["Paris", "Karachi"]), "omProp, line width=1.1pt, dash dot")
    m.line(pts(["Croydon", "Paris"]), "omDef, line width=1.3pt").line(pts(["Paris", "Brindisi"]), "omDef, line width=0.9pt, dotted")
    m.line(pts(BRITISH), "omDef, line width=1.3pt").line(pts(["Karachi", "Bombay", "Madras"]), "omDef, line width=0.7pt")
    m.save(__file__, "routes")
