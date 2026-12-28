"""Positions of sun and moon: the usual shortened series (J. Meeus, Astronomical Algorithms, ch. 25, 47), and the size of a lunar eclipse.
test_chronicles.py compares it with eclipses whose data are printed."""
from math import *

import numpy as np
LR = """0 0 1 0 6288774 -20905355;2 0 -1 0 1274027 -3699111;2 0 0 0 658314 -2955968;0 0 2 0 213618 -569925;0 1 0 0 -185116 48888;0 0 0 2 -114332 -3149;2 0 -2 0 58793 246158;2 -1 -1 0 57066 -152138;2 0 1 0 53322 -170733;2 -1 0 0 45758 -204586;0 1 -1 0 -40923 -129620;1 0 0 0 -34720 108743;0 1 1 0 -30383 104755;2 0 0 -2 15327 10321;0 0 1 2 -12528 0;0 0 1 -2 10980 79661;4 0 -1 0 10675 -34782;0 0 3 0 10034 -23210;4 0 -2 0 8548 -21636;2 1 -1 0 -7888 24208;2 1 0 0 -6766 30824;1 0 -1 0 -5163 -8379;1 1 0 0 4987 -16675;2 -1 1 0 4036 -12831;2 0 2 0 3994 -10445;4 0 0 0 3861 -11650;2 0 -3 0 3665 14403;0 1 -2 0 -2689 -7003;2 0 -1 2 -2602 0;2 -1 -2 0 2390 10056;1 0 1 0 -2348 6322;2 -2 0 0 2236 -9884;0 1 2 0 -2120 5751;0 2 0 0 -2069 0;2 -2 -1 0 2048 -4950;2 0 1 -2 -1773 4130;2 0 0 2 -1595 0;4 -1 -1 0 1215 -3958;0 0 2 2 -1110 0;3 0 -1 0 -892 3258;2 1 1 0 -810 2616;4 -1 -2 0 759 -1897;0 2 -1 0 -713 -2117;2 2 -1 0 -700 2354"""
B = """0 0 0 1 5128122;0 0 1 1 280602;0 0 1 -1 277693;2 0 0 -1 173237;2 0 -1 1 55413;2 0 -1 -1 46271;2 0 0 1 32573;0 0 2 1 17198;2 0 1 -1 9266;0 0 2 -1 8822;2 -1 0 -1 8216;2 0 -2 -1 4324;2 0 1 1 4200;2 1 0 -1 -3359;2 -1 -1 1 2463;2 -1 0 1 2211;2 -1 -1 -1 2065;0 1 -1 -1 -1870;4 0 -1 -1 1828;0 1 0 1 -1794;0 0 0 3 -1749;0 1 -1 1 -1565;1 0 0 1 -1491;0 1 1 1 -1475;0 1 1 -1 -1410;0 1 0 -1 -1344;1 0 0 -1 -1335;0 0 3 1 1107;4 0 0 -1 1021;4 0 -1 1 833"""
P=lambda s:np.array([[float(x) for x in t.split()] for t in s.split(";")])
LR = P(LR);B=P(B)
def jd(y,m,d,h):
    if m<3:y-=1;m+=12
    A=y//100;return int(365.25*(y+4716))+int(30.6001*(m+1))+d+2-A+A//4-1524.5+h/24
def bodies(t):  # t: Julian date in dynamical time -> sun, moon vectors in Earth radii, equatorial
    T=(t-2451545)/36525;r=radians
    Lp=218.3164477+481267.88123421*T-.0015786*T*T+T**3/538841
    D=297.8501921+445267.1114034*T-.0018819*T*T+T**3/545868
    M=357.5291092+35999.0502909*T-.0001536*T*T
    Mp=134.9633964+477198.8675055*T+.0087414*T*T+T**3/69699
    F=93.2720950+483202.0175233*T-.0036539*T*T
    E=1-.002516*T
    A1=119.75+131.849*T;A2=53.09+479264.290*T;A3=313.45+481266.484*T
    a=np.radians(LR[:,0]*D+LR[:,1]*M+LR[:,2]*Mp+LR[:,3]*F);e=E**abs(LR[:,1])
    sl=(LR[:,4]*e*np.sin(a)).sum()+3958*sin(r(A1))+1962*sin(r(Lp-F))+318*sin(r(A2));R=385000.56+(LR[:,5]*e*np.cos(a)).sum()/1000
    a=np.radians(B[:,0]*D+B[:,1]*M+B[:,2]*Mp+B[:,3]*F);e=E**abs(B[:,1])
    sb=(B[:,4]*e*np.sin(a)).sum()-2235*sin(r(Lp))+382*sin(r(A3))+175*sin(r(A1-F))+175*sin(r(A1+F))+127*sin(r(Lp-Mp))-115*sin(r(Lp+Mp))
    lam=Lp+sl/1e6;bet=sb/1e6
    L0=280.46646+36000.76983*T+.0003032*T*T;m=357.52911+35999.05029*T-.0001537*T*T
    C=(1.914602-.004817*T)*sin(r(m))+(.019993-.000101*T)*sin(r(2*m))+.000289*sin(r(3*m))
    ecc=.016708634-.000042037*T;Rs=1.000001018*(1-ecc**2)/(1+ecc*cos(r(m+C)))
    # nutation ignored for both (common), aberration on sun
    ls=L0+C-.00569
    eps=r(23.4392911-.0130042*T)
    def v(l,b,R):
        l,b=r(l),r(b);x,y,z=cos(b)*cos(l),cos(b)*sin(l),sin(b)
        return R*np.array([x,y*cos(eps)-z*sin(eps),y*sin(eps)+z*cos(eps)])
    th=280.46061837+360.98564736629*(t-2451545)+.000387933*T*T
    return v(ls,0,Rs*149597870.7/6378.137),v(lam,bet,R/6378.137),th

def julian_day(year, month, day, hour=0.0):
    """Julian date of a day of the old (Julian) calendar."""
    if month < 3:
        year, month = year - 1, month + 12
    return int(365.25 * (year + 4716)) + int(30.6001 * (month + 1)) + day - 1524.5 + hour / 24


def moon_eclipse(year, month, day):
    """Largest part of the moon's diameter in the earth's full shadow within 36 hours of the start of the day (negative: no eclipse),
    and the hour of the middle, counted from the start of the day, dynamical time."""
    start, best = julian_day(year, month, day), None
    for k in range(-36 * 12, 36 * 12):
        t = start + k / 288
        s, m, _ = bodies(t)
        ds, dm = np.linalg.norm(s), np.linalg.norm(m)
        apart = acos(max(-1.0, min(1.0, float(-(s / ds) @ (m / dm)))))
        if best is None or apart < best[0]:
            best = apart, t, dm, ds
    apart, t, dm, ds = best
    umbra = 1.01 * asin(1 / dm) + 1 / ds - asin(109.1 / ds)
    moon = asin(0.2725 / dm)
    return (umbra + moon - apart) / (2 * moon), (t - start) * 24
