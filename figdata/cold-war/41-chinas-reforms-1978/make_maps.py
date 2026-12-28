"""Eastern China in 1986: the four special economic zones, the coastal cities opened in 1984, Beijing and Xiaogang (positions read from an atlas)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(102, 126, 17, 42, width=10.5).land()
    m.polity("People's Republic of China", 1986, "mapE", 0.45)
    m.scalebar(500).save(__file__, "zones")
