"""Countries where smallpox was endemic in January 1967 (list: Fenner et al. 1988, ch. 10; borders: Cliopatria 1967, approximate)."""
from atlas import Map, polity

STATES = ["Republic of Burundi", "Democratic Republic of the Congo", "Ethiopia", "Republic of Kenya", "Malawi", "Republic of Rwanda",
          "South Africa", "Rhodesia", "Republic of Uganda", "Tanzania", "Zambia", "Republic of Cameroon", "Republic of Benin", "Ghana",
          "Guinea", "Republic of Liberia", "Republic of Mali", "Republic of the Niger", "Federal Republic of Nigeria", "Sierra Leone",
          "Togo", "Burkina Faso", "Federated Republic of Brazil", "Kingdom of Afghanistan", "Republic of India", "Republic of Indonesia",
          "Kingdom of Nepal", "Islamic Republic of Pakistan", "Kingdom of Yemen"]


def mozambique():
    """The part of the Portuguese state (one polity with its colonies in the atlas) that lies in south-east Africa."""
    rings = [r for poly in polity("Estado Novo", 1967) for r in poly]
    return max((r for r in rings if min(p[0] for p in r) > 29 and max(p[0] for p in r) < 42 and max(p[1] for p in r) < -8), key=len)[:-1]


if __name__ == "__main__":
    m = Map(-85, 145, -37, 42, width=14.0).land()
    for s in STATES:
        m.polity(s, 1967, "mapB", 0.6)
    # solid like the others: a territory of the atlas, cut out of the Portuguese state
    m.items.append(("polity", "\\filldraw[fill=mapB, fill opacity=0.60, draw=mapB!80!black, line width=0.45pt] %s;"
                    % "\n  ".join(m._ringpaths([mozambique() + [mozambique()[0]]]))))
    m.save(__file__, "endemic1967")
