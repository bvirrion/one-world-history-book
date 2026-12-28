"""Losses of men on four voyages; the cost of Magellan's fleet by heading; errors of latitude, in minutes of arc and in km."""
from cited import load_cited
from figout import write_table


def deaths():
    d = load_cited(__file__, "deaths").drop(columns=["ledger"])
    d.insert(0, "row", range(len(d), 0, -1))
    d["percent"] = (100 * d.lost / d.sailed).round(0)
    return d


def fleetcost():
    d = load_cited(__file__, "fleetcost").drop(columns=["ledger"])
    d.insert(0, "row", range(len(d), 0, -1))
    d["million"] = (d.maravedis / 1e6).round(2)
    return d


def latitude():
    d = load_cited(__file__, "latitude").drop(columns=["ledger"])
    d.insert(0, "row", range(len(d), 0, -1))
    d["km"] = (d.minutes * 1.852).round(0)  # one minute of latitude is a nautical mile
    return d


if __name__ == "__main__":
    write_table(deaths(), __file__, "deaths")
    write_table(fleetcost(), __file__, "fleetcost")
    write_table(latitude(), __file__, "latitude")
