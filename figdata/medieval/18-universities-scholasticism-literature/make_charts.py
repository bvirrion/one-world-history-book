"""Universities founded per half-century and region: the dated headings of Rashdall (1895), listed below."""
from cited import load_cited
from figout import write_table

HALVES = ["1201--1250", "1251--1300", "1301--1350", "1351--1400", "1401--1450", "1451--1500"]

FOUNDED = {
    "italy": {"Vicenza": 1204, "Arezzo": 1215, "Padua": 1222, "Naples": 1224, "Vercelli": 1228, "Papal court": 1244,
              "Siena": 1246, "Piacenza": 1248, "Rome": 1303, "Perugia": 1308, "Treviso": 1318, "Pisa": 1343,
              "Florence": 1349, "Pavia": 1361, "Ferrara": 1391, "Turin": 1405, "Catania": 1444},
    "iberia": {"Palencia": 1212, "Salamanca": 1230, "Lisbon and Coimbra": 1290, "Lerida": 1300, "Perpignan": 1349,
               "Huesca": 1359, "Barcelona": 1450, "Saragossa": 1474, "Palma": 1483, "Siguenza": 1489, "Alcala": 1499,
               "Valencia": 1500},
    "france": {"Toulouse": 1230, "Avignon": 1303, "Cahors": 1332, "Grenoble": 1339, "Orange": 1365, "Aix": 1409,
               "Dole": 1422, "Poitiers": 1431, "Caen": 1437, "Bordeaux": 1441, "Valence": 1459, "Nantes": 1460,
               "Bourges": 1464},
    "empire": {"Prague": 1348, "Vienna": 1365, "Erfurt": 1379, "Heidelberg": 1385, "Cologne": 1388, "Wurzburg": 1402,
               "Leipzig": 1409, "Rostock": 1419, "Louvain": 1425, "Trier": 1454, "Greifswald": 1456, "Freiburg": 1456,
               "Basel": 1459, "Ingolstadt": 1459, "Mainz": 1476, "Tubingen": 1476},
    "elsewhere": {"Cambridge": 1209, "Cracow": 1364, "Funfkirchen": 1367, "Buda": 1389, "St Andrews": 1413,
                  "Glasgow": 1450, "Pressburg": 1465, "Uppsala": 1477, "Copenhagen": 1478, "Aberdeen": 1494},
}


def counts(region):
    out = [0] * 6
    for year in FOUNDED[region].values():
        out[(year - 1201) // 50] += 1
    return out


if __name__ == "__main__":
    c = load_cited(__file__, "founded")
    c.insert(0, "x", range(1, len(c) + 1))
    write_table(c.drop(columns=["ledger", "period"]), __file__, "founded")
