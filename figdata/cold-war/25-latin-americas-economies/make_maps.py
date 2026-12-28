"""Latin America: change of GDP per person between 1980 and 1990 (Maddison Project Database), and the places of the chapter."""
from atlas import Map
from make_charts import decade

NAMES = {"ARG": "Argentine Republic", "BOL": "Bolivia", "BRA": "Federated Republic of Brazil", "CHL": "Republic of Chile", "COL": "Republic of Colombia",
         "CRI": "Republic of Costa Rica", "CUB": "Communist Cuba", "DOM": "Dominican Republic", "ECU": "Republic of Ecuador", "SLV": "Republic of El Salvador",
         "GTM": "Guatemala", "HND": "Honduras", "HTI": "Republic of Haiti", "JAM": "Jamaica", "MEX": "Mexico", "NIC": "Republic of Nicaragua",
         "PAN": "Republic of Panama", "PRY": "Paraguay", "PER": "Republic of Peru", "TTO": "Republic of Trinidad and Tobago",
         "URY": "Oriental Republic of Uruguay", "VEN": "Venezuela"}


def colour(change):
    return "mapC" if change > 0 else "mapE" if change > -10 else "mapA"


if __name__ == "__main__":
    # borders of 1977 (the atlas has no El Salvador for 1980); none of these borders moved before 1990
    m = Map(-118, -33, -56, 33, width=10.5).land()
    for iso, change in decade().items():
        m.polity(NAMES[iso], 1977, colour(change), 0.6)
    m.scalebar(1000).save(__file__, "decade")
