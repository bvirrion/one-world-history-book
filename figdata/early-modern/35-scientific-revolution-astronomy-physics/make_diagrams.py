"""Two computed diagrams: Mars seen from the Earth around opposition, with the Sun at rest and with the Earth at rest (circular orbits of
radius 1 and 1.5237); and Kepler's second law on an ellipse of eccentricity 0.6, two sectors swept in the same time."""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent / "out"
RM, TE, TM = 1.5237, 365.26, 686.98
DAYS = [-75, -50, -25, 0, 25, 50, 75]


def pos(r, period, t):
    """Seen from the north: motion anticlockwise, opposition at the top at t = 0."""
    a = math.pi / 2 + 2 * math.pi * t / period
    return r * math.cos(a), r * math.sin(a)


def f(x):
    return f"{x:.3f}"


def geo(t):
    e, m = pos(1, TE, t), pos(RM, TM, t)
    return e, m, (m[0] - e[0], m[1] - e[1])


def longitude(t):
    g = geo(t)[2]
    return math.degrees(math.atan2(g[1], g[0])) - 90


def retrograde():
    out = [r"\begin{scope}[x=1.0cm,y=1.0cm]"]
    out += [r"\draw[black!35] (0,0) circle (1); \draw[black!35] (0,0) circle (" + f(RM) + ");",
            r"\fill[omProp] (0,0) circle (0.1) node[below=2pt, font=\scriptsize] {Sun};"]
    for i, t in enumerate(DAYS, 1):
        e, m, g = geo(t)
        n = math.hypot(*g)
        tip = (e[0] + g[0] * (1 + 0.55 / n), e[1] + g[1] * (1 + 0.55 / n))
        out.append(rf"\draw[-{{Stealth[length=3pt]}}, black!60, thin] ({f(e[0])},{f(e[1])}) -- ({f(tip[0])},{f(tip[1])});")
        out.append(rf"\fill[omDef] ({f(e[0])},{f(e[1])}) circle (0.05); \fill[omThm] ({f(m[0])},{f(m[1])}) circle (0.05);")
        out.append(rf"\node[font=\tiny, text=omDef] at ({f(e[0] * 0.8)},{f(e[1] * 0.8)}) {{{i}}};")
    out += [r"\node[font=\scriptsize] at (0,-1.9) {Sun at rest};", r"\end{scope}"]
    out += [r"\begin{scope}[xshift=4.7cm, x=1.0cm,y=1.0cm]",
            r"\draw[black!35] (0,0) circle (" + f(RM) + ");",
            r"\fill[omDef] (0,0) circle (0.08) node[below=2pt, font=\scriptsize] {Earth};"]
    for i, t in enumerate(DAYS, 1):
        e, c, g = geo(t)
        if i in (1, 7):
            out.append(rf"\draw[black!35] ({f(c[0])},{f(c[1])}) circle (1); \fill[black!60] ({f(c[0])},{f(c[1])}) circle (0.03);")
            out.append(rf"\draw[black!50, thin] ({f(c[0])},{f(c[1])}) -- ({f(g[0])},{f(g[1])});")
            side = "right" if g[0] > 0 else "left"
            out.append(rf"\node[font=\tiny, {side}, text=omThm] at ({f(g[0])},{f(g[1])}) {{{i}}};")
        n = math.hypot(*g)
        out.append(rf"\draw[-{{Stealth[length=3pt]}}, black!60, thin] (0,0) -- ({f(g[0] * (1 + 0.55 / n))},{f(g[1] * (1 + 0.55 / n))});")
        out.append(rf"\fill[omThm] ({f(g[0])},{f(g[1])}) circle (0.05);")
    out += [r"\node[font=\scriptsize] at (0,-1.9) {Earth at rest};", r"\end{scope}"]
    # what the eye sees: direction against the stars (east on the left), time downward
    k = 0.11
    curve = " -- ".join(f"({f(-k * longitude(t))},{f(-t / 50)})" for t in range(-75, 76, 3))
    out += [r"\begin{scope}[xshift=9.6cm, yshift=0.35cm, x=1cm, y=1cm]",
            r"\draw[thick, omThm] " + curve + ";"]
    for i, t in enumerate(DAYS, 1):
        x, y = -k * longitude(t), -t / 50
        out.append(rf"\draw[black!15] (-1.75,{f(y)}) -- (1.75,{f(y)}); \fill[omThm] ({f(x)},{f(y)}) circle (0.05) node[above right=-1pt, font=\tiny] {{{i}}};")
    out += [r"\node[font=\scriptsize] at (-1.5,1.85) {east}; \node[font=\scriptsize] at (1.5,1.85) {west};",
            r"\draw[-{Stealth[length=4pt]}, black!60] (2.0,1.4) -- (2.0,-1.4) node[midway, right, font=\scriptsize] {time};",
            r"\node[font=\scriptsize] at (0,-2.25) {Among the stars};", r"\end{scope}"]
    lon = [longitude(t) for t in DAYS]
    assert lon[1] > lon[0] and lon[3] < lon[2] and lon[4] < lon[3] and lon[6] > lon[5]
    print("direction, degrees east of opposition:", [round(x, 1) for x in lon])
    (OUT / "retrograde.tex").write_text("\n".join(out) + "\n")


def kepler():
    a, e = 3.0, 0.6
    b = a * math.sqrt(1 - e * e)

    def ecc(M):
        E = M
        for _ in range(60):
            E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        return E

    def sector(m0, m1):
        E0, E1 = ecc(m0), ecc(m1)
        pts = [(a * math.cos(E0 + (E1 - E0) * k / 24), b * math.sin(E0 + (E1 - E0) * k / 24)) for k in range(25)]
        poly = [(a * e, 0.0)] + pts
        area = 0.5 * abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1])))
        return poly, area

    h = math.pi / 10
    p1, a1 = sector(-h, h)
    p2, a2 = sector(math.pi - h, math.pi + h)
    assert abs(a1 - a2) / a1 < 0.01
    out = []
    for p in (p1, p2):
        out.append(r"\fill[omThm!35] " + " -- ".join(f"({f(x)},{f(y)})" for x, y in p) + " -- cycle;")
    out += [rf"\draw[thick, omDef] (0,0) ellipse ({f(a)} and {f(b)});",
            rf"\fill[omProp] ({f(a * e)},0) circle (0.12) node[above=4pt, font=\scriptsize] {{Sun}};",
            r"\node[font=\scriptsize, right] at (3.1,0) {fast};", r"\node[font=\scriptsize, left] at (-3.1,0) {slow};"]
    (OUT / "areas.tex").write_text("\n".join(out) + "\n")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    retrograde()
    kepler()
