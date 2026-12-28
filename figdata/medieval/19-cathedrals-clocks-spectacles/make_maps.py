"""Western Europe: base map for the Gothic building sites (places are drawn in the chapter)."""
from atlas import Map

if __name__ == "__main__":
    m = Map(-13.2, 13.5, 39.0, 54.2, width=13.6).land().lakes()
    m.scalebar(300)
    m.save(__file__, "gothic")
