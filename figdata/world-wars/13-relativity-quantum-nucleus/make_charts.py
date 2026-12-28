"""The eclipse plates of 1919; displacement of single stars; scientists dismissed in Germany and Austria."""
import pandas as pd
from cited import load_cited
from figout import write_table

SECOND = 1 / 206264.806  # radians in one second of arc
FOCAL_MM = 19 * 304.8  # lens of 19 feet, ledger war:eclipse-lens


def eclipse():
    d = load_cited(__file__, "eclipse").drop(columns="ledger")
    d["shift"], d["error"] = d["shift"].astype(float), pd.to_numeric(d["error"]).fillna(0)
    d["y"] = [3, 2, 1]
    return d[["y", "shift", "error"]]


def prediction(theory):
    d = load_cited(__file__, "predictions").set_index("theory")
    return pd.DataFrame({"shift": [float(d["shift"][theory])] * 2, "y": [0.3, 3.9]})


def lines():
    """Observed against calculated if Einstein is right (equal) and if Newton is right (half)."""
    return pd.DataFrame({"calculated": [0, 1.05], "einstein": [0, 1.05], "newton": [0, 0.525]})


def stars():
    return load_cited(__file__, "stars").drop(columns="ledger").astype(float).astype({"star": int})


def dismissed():
    d = load_cited(__file__, "dismissed").drop(columns="ledger")
    for c in ("number", "scientists", "papers", "citations"):
        d[c] = d[c].astype(float)
    d["x"] = [1, 2, 3]
    return d[["x", "number", "scientists", "papers", "citations"]]


if __name__ == "__main__":
    write_table(eclipse(), __file__, "eclipse")
    write_table(prediction("newton"), __file__, "newton")
    write_table(prediction("einstein"), __file__, "einstein")
    write_table(lines(), __file__, "lines")
    write_table(stars(), __file__, "stars")
    write_table(dismissed(), __file__, "dismissed")
