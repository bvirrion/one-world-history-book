"""The world, 1950 to 1990: output per person multiplied by less than 1.5, by 1.5 to 3, by more than 3 (Maddison Project Database 2023).
Borders of 1977. Kuwait, Qatar and other small states are too small to be seen. White: no figure used.
Germany: the database has one figure for both states. Czechoslovakia, Israel and Namibia: outlines of other years (see OTHER)."""
from atlas import Map
from make_charts import multiples

NAMES = {
    "EGY": ["Arab Republic of Egypt"], "ARG": ["Argentine Republic"], "BOL": ["Bolivia"], "BFA": ["Burkina Faso"], "MMR": ["Burma"], "CAN": ["Canada"],
    "CAF": ["Central African Republic"], "AUS": ["Commonwealth of Australia"], "CUB": ["Communist Cuba"], "LAO": ["Communist Laos"],
    "DOM": ["Dominican Republic"], "GNQ": ["Equatorial Guinea"], "SWZ": ["Eswatini"], "ETH": ["Ethiopia"],
    "DEU": ["Federal Republic of Germany", "German Democratic Republic"], "NGA": ["Federal Republic of Nigeria"], "BRA": ["Federated Republic of Brazil"],
    "FRA": ["French Fifth Republic"], "GAB": ["Gabon"], "GHA": ["Ghana"], "LBY": ["Great Socialist People's Libyan Arab Jamahiriya"],
    "GTM": ["Guatemala"], "GIN": ["Guinea"], "HND": ["Honduras"], "HUN": ["Hungarian People's Republic"], "IRQ": ["Iraqi Republic"],
    "PAK": ["Islamic Republic of Pakistan"], "JAM": ["Jamaica"], "JPN": ["Japan"], "KHM": ["Khmer Rouge"], "BEL": ["Kingdom of Belgium"],
    "JOR": ["Kingdom of Jordan"], "NPL": ["Kingdom of Nepal"], "NOR": ["Kingdom of Norway"], "SAU": ["Kingdom of Saudi Arabia"], "ESP": ["Kingdom of Spain"],
    "SWE": ["Kingdom of Sweden"], "THA": ["Kingdom of Thailand"], "LBN": ["Lebanon"], "LSO": ["Lesotho"], "MDG": ["Madagascar"], "MWI": ["Malawi"],
    "MYS": ["Malaysia"], "MRT": ["Mauritania"], "MEX": ["Mexico"], "MNG": ["Mongolian People's Republic"], "MAR": ["Morocco"], "MOZ": ["Mozambique"],
    "NLD": ["Netherlands"], "NZL": ["New Zealand"], "URY": ["Oriental Republic of Uruguay"], "IRN": ["Pahlavi Dynasty"], "PRY": ["Paraguay"],
    "DZA": ["People's Democratic Republic of Algeria"], "AGO": ["People's Republic of Angola"], "BGD": ["People's Republic of Bangladesh"],
    "BGR": ["People's Republic of Bulgaria"], "CHN": ["People's Republic of China"], "ALB": ["People's Socialist Republic of Albania"], "PRT": ["Portugal"],
    "AFG": ["Republic of Afghanistan"], "BEN": ["Republic of Benin"], "BWA": ["Republic of Botswana"], "BDI": ["Republic of Burundi"],
    "CMR": ["Republic of Cameroon"], "TCD": ["Republic of Chad"], "CHL": ["Republic of Chile"], "TWN": ["Republic of China"], "COL": ["Republic of Colombia"],
    "CRI": ["Republic of Costa Rica"], "CIV": ["Republic of Côte d'Ivoire"], "ECU": ["Republic of Ecuador"], "SLV": ["Republic of El Salvador"],
    "FIN": ["Republic of Finland"], "GNB": ["Republic of Guinea-Bissau"], "HTI": ["Republic of Haiti"], "ISL": ["Republic of Iceland"],
    "IND": ["Republic of India"], "IDN": ["Republic of Indonesia"], "ITA": ["Republic of Italy"], "KEN": ["Republic of Kenya"], "KOR": ["Republic of Korea"],
    "LBR": ["Republic of Liberia"], "MLI": ["Republic of Mali"], "NIC": ["Republic of Nicaragua"], "PAN": ["Republic of Panama"], "PER": ["Republic of Peru"],
    "POL": ["Republic of Poland"], "RWA": ["Republic of Rwanda"], "SEN": ["Republic of Senegal"], "SDN": ["Republic of Sudan"], "GMB": ["Republic of The Gambia"],
    "TUN": ["Republic of Tunisia"], "TUR": ["Republic of Turkey"], "UGA": ["Republic of Uganda"], "COG": ["Republic of the Congo"], "NER": ["Republic of the Niger"],
    "PHL": ["Republic of the Philippines"], "ZWE": ["Rhodesia"], "AUT": ["Second Republic of Austria"], "SLE": ["Sierra Leone"],
    "YUG": ["Socialist Federal Republic of Yugoslavia"], "ROU": ["Socialist Republic of Romania"], "VNM": ["Socialist Republic of Vietnam"], 
    "LKA": ["Sri Lanka"], "OMN": ["Sultanate of Oman"], "CHE": ["Swiss Confederation"], "SYR": ["Syrian Arab Republic"], "TZA": ["Tanzania"],
    "GRC": ["Third Hellenic Republic"], "TGO": ["Togo"], "SUN": ["Union of Soviet Socialist Republics"], "ARE": ["United Arab Emirates"], "GBR": ["United Kingdom"],
    "USA": ["United States of America"], "VEN": ["Venezuela"], "COD": ["Zaire"], "ZMB": ["Zambia"], "IRL": ["Éire"],
    "DNK": ["Denmark"], "CYP": ["Republic of Cyprus"],
    "YEM": ["People's Democratic Republic of Yemen", "Yemen Arab Republic"],
}
# The atlas has no Czechoslovakia after 1968 and no Namibia before 1990; Israel without the lands occupied in 1967;
# South Africa of 1991, without Namibia.
OTHER = {"CSK": ("Czechoslovakia", 1968), "NAM": ("Namibia", 1990), "ISR": ("State of Israel", 1966),
         "ZAF": ("South Africa", 1991)}


def colour(x):
    return "mapA" if x < 1.5 else "mapE" if x <= 3 else "mapC"


if __name__ == "__main__":
    m = Map(-128, 180, -56, 76, width=14.8).land()
    x = multiples()
    for iso, names in NAMES.items():
        for n in names:
            m.polity(n, 1977, colour(x[iso]), 0.6)
    for iso, (n, year) in OTHER.items():
        m.polity(n, year, colour(x[iso]), 0.6)
    m.save(__file__, "growth")
