"""Mesoamerica and the central Andes, about 3000 to 400 BC: sites and areas described in the chapter."""
from atlas import Map

OLMEC = [(-95.7, 18.75), (-95.0, 18.65), (-94.4, 18.25), (-93.95, 18.4), (-93.9, 17.8), (-94.2, 17.3), (-95.3, 17.5), (-95.9, 18.1)]
NORTE = [(-78.05, -10.3), (-77.0, -10.35), (-76.9, -11.0), (-77.7, -11.25)]
CHAVIN = [(-79.6, -7.0), (-78.0, -6.4), (-76.4, -9.2), (-74.6, -12.6), (-75.4, -14.2), (-76.3, -13.8), (-77.6, -11.4), (-78.9, -8.7)]

if __name__ == "__main__":
    m = Map(-104, -86, 13, 23, width=13.2).land().lakes().rivers()
    m.area(OLMEC, "mapA").scalebar(200).save(__file__, "mesoamerica")
    a = Map(-82, -68, -18, -3, width=7).land().lakes().rivers()
    a.area(CHAVIN, "mapC").area(NORTE, "mapA").scalebar(300).save(__file__, "andes")
