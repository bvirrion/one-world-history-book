"""Children per woman in 1990, three classes (WDI, SP.DYN.TFRT.IN); borders of 1990, Cliopatria, approximate."""
from atlas import Map
from econdata import wdi

ISO = {
    "Canada": "CAN", "United States of America": "USA", "People's Republic of China": "CHN", "Republic of Brazil": "BRA", "Commonwealth of Australia": "AUS",
    "Republic of India": "IND", "Argentine Republic": "ARG", "Republic of Sudan": "SDN", "People's Democratic Republic of Algeria": "DZA", "Zaire": "COD",
    "Denmark": "DNK", "Republic of Indonesia": "IDN", "Mexico": "MEX", "Kingdom of Saudi Arabia": "SAU", "Islamic Republic of Iran": "IRN",
    "Great Socialist People's Libyan Arab Jamahiriya": "LBY", "Mongolian People's Republic": "MNG", "Republic of Peru": "PER", "Republic of Chad": "TCD",
    "People's Republic of Angola": "AGO", "Ethiopia": "ETH", "Republic of Mali": "MLI", "South Africa": "ZAF", "Republic of the Niger": "NER",
    "Republic of Colombia": "COL", "Bolivia": "BOL", "Mauritania": "MRT", "Arab Republic of Egypt": "EGY", "Venezuela": "VEN",
    "Federal Republic of Nigeria": "NGA", "Tanzania": "TZA", "Islamic Republic of Pakistan": "PAK", "Namibia": "NAM", "Republic of Chile": "CHL",
    "Mozambique": "MOZ", "Republic of Turkey": "TUR", "Zambia": "ZMB", "French Fifth Republic": "FRA", "Union of Myanmar": "MMR",
    "Federal Republic of Somalia": "SOM", "Afghanistan Mujahideen": "AFG", "Central African Republic": "CAF", "Madagascar": "MDG",
    "Republic of Kenya": "KEN", "Republic of Botswana": "BWA", "Kingdom of Thailand": "THA", "Kingdom of Spain": "ESP", "Papua New Guinea": "PNG",
    "Republic of Cameroon": "CMR", "Republic of Yemen": "YEM", "Kingdom of Sweden": "SWE", "Iraqi Republic": "IRQ", "Kingdom of Norway": "NOR",
    "Japan": "JPN", "Morocco": "MAR", "Paraguay": "PRY", "Republic of Zimbabwe": "ZWE", "Malaysia": "MYS", "Republic of the Congo": "COG",
    "Republic of the Philippines": "PHL", "Socialist Republic of Vietnam": "VNM", "Republic of Finland": "FIN", "Republic of Côte d'Ivoire": "CIV",
    "Republic of Poland": "POL", "Sultanate of Oman": "OMN", "Republic of Italy": "ITA", "Burkina Faso": "BFA",
    "United Kingdom": "GBR", "Gabon": "GAB", "Republic of Ecuador": "ECU", "Federal Republic of Germany": "DEU", "German Democratic Republic": "DEU",
    "Guinea": "GIN", "Ghana": "GHA", "Romania": "ROU", "Communist Laos": "LAO", "Guyana": "GUY", "Republic of Uganda": "UGA", "Republic of Senegal": "SEN",
    "Syrian Arab Republic": "SYR", "People's Republic of Kampuchea": "KHM", "Oriental Republic of Uruguay": "URY", "Republic of Tunisia": "TUN",
    "Kingdom of Nepal": "NPL", "Republic of Suriname": "SUR", "People's Republic of Bangladesh": "BGD", "Republic of Nicaragua": "NIC",
    "Democratic People's Republic of Korea": "PRK", "Communist Cuba": "CUB", "Third Hellenic Republic": "GRC", "Republic of Benin": "BEN",
    "Honduras": "HND", "Republic of Iceland": "ISL", "People's Republic of Bulgaria": "BGR", "Guatemala": "GTM", "Republic of Korea": "KOR",
    "Republic of Liberia": "LBR", "Portugal": "PRT", "Malawi": "MWI", "Hungary": "HUN", "Kingdom of Jordan": "JOR", "Second Republic of Austria": "AUT",
    "Republic of Panama": "PAN", "United Arab Emirates": "ARE", "Éire": "IRL", "Sierra Leone": "SLE", "Sri Lanka": "LKA", "Togo": "TGO",
    "Republic of Costa Rica": "CRI", "Dominican Republic": "DOM", "Kingdom of Bhutan": "BTN", "Swiss Confederation": "CHE", "Netherlands": "NLD",
    "Republic of Guinea-Bissau": "GNB", "Lesotho": "LSO", "Kingdom of Belgium": "BEL", "Republic of Haiti": "HTI", "State of Israel": "ISR",
    "Equatorial Guinea": "GNQ", "People's Socialist Republic of Albania": "ALB", "Republic of Rwanda": "RWA", "Republic of Burundi": "BDI",
}
GROUPS = {  # states that have ended since: mean of the successors, weighted by population
    ("Union of Soviet Socialist Republics", 1990): "RUS UKR BLR MDA EST LVA LTU GEO ARM AZE KAZ UZB TKM KGZ TJK".split(),
    ("Socialist Federal Republic of Yugoslavia", 1990): "SVN HRV BIH SRB MNE MKD".split(),
    ("Czechoslovakia", 1968): ["CZE", "SVK"],
}


def rates(year=1990):
    return wdi("SP.DYN.TFRT.IN", since=year, until=year).set_index("iso3").value


def weighted(isos, year=1990):
    p = wdi("SP.POP.TOTL", isos, since=year, until=year).set_index("iso3").value
    t = rates(year).reindex(isos).dropna()
    p = p.reindex(t.index)
    return float((t * p).sum() / p.sum())


def style(v):
    return ("mapB", 0.35) if v < 2.1 else ("mapE", 0.65) if v < 4 else ("mapA", 0.85)


if __name__ == "__main__":
    r = rates()
    m = Map(-125, 155, -48, 72, width=15.0).land()
    for name, iso in ISO.items():
        m.polity(name, 1990, *style(float(r[iso])))
    for (name, year), isos in GROUPS.items():
        m.polity(name, year, *style(weighted(isos)))
    m.lakes()
    m.save(__file__, "children1990")
    print({n: round(weighted(i), 2) for (n, _), i in GROUPS.items()})
