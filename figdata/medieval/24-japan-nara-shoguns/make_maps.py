"""Maps of chapter 24: Japan about 1000, and the sea of the attacks of 1274 and 1281 (Cliopatria; routes drawn by us)."""
from atlas import Map, _rings


def shikoku():
    """The coast of Shikoku from Natural Earth; Cliopatria's outline of Japan for 1000 leaves the island out."""
    out = []
    for _, ring in _rings("ne-land-50m"):
        xs, ys = [q[0] for q in ring], [q[1] for q in ring]
        if 131.5 < min(xs) and max(xs) < 135.5 and min(ys) < 33.5 < max(ys) and max(xs) - min(xs) > 1.5:
            out.append(ring)
    assert len(out) == 1
    return out


if __name__ == "__main__":
    m = Map(128, 143.5, 30.5, 42, width=11).land().lakes()
    m.polity("Heian Japan", 1000, "mapG")
    m.items.append(("polity", "\\filldraw[fill=mapG, fill opacity=0.50, draw=mapG!80!black, line width=0.45pt] %s;"
                    % "\n  ".join(m._ringpaths(shikoku()))))
    m.scalebar(200)
    m.save(__file__, "heian1000")
    m = Map(118.5, 134, 28.5, 38.5, width=11).land().lakes().rivers(["Yangtze"])
    m.polity("Mongol Empire", 1281, "mapB").polity("Kamakura Shogunate", 1281, "mapG")
    m.scalebar(200)
    m.save(__file__, "straits1281")
