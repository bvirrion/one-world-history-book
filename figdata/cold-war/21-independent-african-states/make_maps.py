"""Forms of rule south of the Sahara in 1989 (Bratton and van de Walle 1994, figure 2), and Nigeria in 1967."""
from atlas import Map

ARMY = ["Federal Republic of Nigeria", "Ghana", "Central African Republic", "Republic of Uganda", "Republic of Sudan", "Mauritania",
        "Burkina Faso", "Republic of Chad", "Republic of Mali", "Republic of Burundi", "Republic of Rwanda", "Ethiopia",
        "Republic of Liberia", "Republic of the Niger", "Lesotho"]
PARTY = ["Gabon", "Togo", "Republic of the Congo", "Republic of Benin", "Madagascar", "Republic of Guinea-Bissau", "Republic of Cameroon",
         "Tanzania", "Republic of Kenya", "Zambia", "Republic of Côte d'Ivoire", "Sierra Leone"]
PERSON = ["Zaire", "Malawi", "Equatorial Guinea", "Federal Republic of Somalia", "Republic of Djibouti", "Eswatini", "Guinea"]
RIVAL = ["Republic of Botswana", "Republic of The Gambia", "Republic of Senegal", "Republic of Zimbabwe"]
# Members of each group in the source, the island states that the map cannot show included.
COUNT = {"person": 7, "army": 16, "party": 15, "rival": 5, "settler": 2}

if __name__ == "__main__":
    m = Map(-19, 53, -35.5, 24, width=12).land()
    for names, colour in ((ARMY, "mapB"), (PARTY, "mapA"), (PERSON, "mapE"), (RIVAL, "mapC"), (["South Africa"], "mapD")):
        for n in names:
            m.polity(n, 1989, colour, 0.55)
    m.scalebar(1000).save(__file__, "rule1989")
    n = Map(1.5, 15.5, -0.8, 14.2, width=7.2).land()
    n.polity("Federal Republic of Nigeria", 1989, "mapA", 0.45)
    n.scalebar(200).save(__file__, "nigeria")
