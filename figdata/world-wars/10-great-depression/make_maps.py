"""The world by the fall in GDP per person between 1929 and its lowest year in 1930-1935 (Maddison), borders of 1932."""
from atlas import Map
from econdata import maddison

NAMES = {"CHL": "Republic of Chile", "CUB": "Republic of Cuba", "CAN": "Canada", "USA": "United States of America", "NIC": "Republic of Nicaragua",
         "PER": "Republic of Peru", "POL": "Second Polish Republic", "HND": "Honduras", "AUT": "Republic of Austria", "BOL": "Bolivia",
         "MEX": "Mexico", "GTM": "Guatemala", "SLV": "Republic of El Salvador", "CSK": "Czechoslovakia", "URY": "Oriental Republic of Uruguay",
         "ARG": "Argentine Republic", "YUG": "Kingdom of Yugoslavia", "AUS": "Commonwealth of Australia", "DEU": "Weimar Republic",
         "FRA": "French Third Republic", "NLD": "Netherlands", "ZAF": "South Africa", "IDN": "Dutch East Indies", "BRA": "Unitary State of Brazil",
         "ESP": "Second Spanish Republic", "HUN": "Kingdom of Hungary", "VEN": "Venezuela", "CRI": "Republic of Costa Rica",
         "PAN": "Republic of Panama", "ROU": "Kingdom of Romania", "GRC": "Second Hellenic Republic", "BEL": "Kingdom of Belgium",
         "ITA": "Kingdom of Italy", "CHN": "Republic of China", "GBR": "United Kingdom", "IND": "British Raj", "FIN": "Republic of Finland",
         "NOR": "Kingdom of Norway", "CHE": "Swiss Confederation", "BGR": "Kingdom of Bulgaria", "COL": "Republic of Colombia",
         "ECU": "Republic of Ecuador", "SWE": "Kingdom of Sweden", "IRL": "Irish Free State", "TUR": "Republic of Turkey", "DNK": "Denmark",
         "SUN": "Union of Soviet Socialist Republics"}
OPACITY = [(30, 0.62), (15, 0.4), (5, 0.22), (-100, 0.08)]


def falls():
    d = maddison(list(NAMES), 1929, 1935).pivot(index="year", columns="iso3", values="gdppc")
    return 100 - 100 * d.loc[1930:1935].min() / d.loc[1929]


if __name__ == "__main__":
    m = Map(-170, 180, -56, 75, width=15).land()
    f = falls()
    for iso, name in NAMES.items():
        m.polity(name, 1932, "omThm", next(o for lim, o in OPACITY if f[iso] >= lim))
    m.save(__file__, "slump")
