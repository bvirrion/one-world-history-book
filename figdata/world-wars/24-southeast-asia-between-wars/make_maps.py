"""Southeast Asia about 1935: the colonies by ruling power, and Siam."""
from atlas import Map

if __name__ == "__main__":
    m = Map(90, 142, -11.5, 25.5, width=13).land()
    m.polity("British Raj", 1935, "mapA", 0.45).polity("British Colonial Empire", 1935, "mapA", 0.45)
    m.polity("French Indochina", 1935, "mapB", 0.45).polity("Dutch East Indies", 1935, "mapC", 0.45)
    m.polity("United States of America", 1935, "mapD", 0.45).polity("Kingdom of Thailand", 1935, "mapE", 0.55)
    m.save(__file__, "southeast")
