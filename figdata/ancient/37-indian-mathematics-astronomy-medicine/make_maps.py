"""Places of learning, medicine and steel in northern and southern India, with the roads west to Alexandria and Baghdad."""
from atlas import Map

if __name__ == "__main__":
    g = Map(27, 94, 5, 42, width=13.6).land().lakes().rivers()
    g.scalebar(1000).save(__file__, "places")
