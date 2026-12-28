"""Book 4 -- en. Curation only; the rules live in tools/termlink/.
STOP (ordinary word outside its defining chapter), DROP (never a link), NO_CAPITAL (skip sentence-initial matches),
EXTRA (manual term -> label), EXTRA_PROTECT (regex phrases in another sense; multi-word patterns use \\s+).
History homographs: state, estate, order, empire, province, crown, court, house, church, movement, party, union, front."""
# everyday words outside their defining chapter: the Norse thing, the scholastic question, the writ, the Carolingian march and county, the lord of a vassal.
STOP = {"thing", "Thing", "things", "Things", "question", "Question", "questions", "Questions", "writ", "Writ", "writs", "Writs", "writes", "Writes", "march", "March", "marches", "Marches", "charter", "Charter", "charters", "Charters", "fair", "Fair", "fairs", "Fairs", "lord", "Lord", "lords", "Lords", "estate", "Estate", "estates", "Estates", "county", "County", "counties", "Counties"}  # fmt: skip
NO_CAPITAL = {"march", "question"}  # the month; "Question 1" of an exercise
EXTRA = {}
# kalam is theology in ch. 6 and a measure of rice in ch. 28
DROP = {"kalam", "Kalam"}
DERIVED = {}
AMBIG_POLICY = "drop"
EXTRA_PROTECT = [
    r"told\s+parliament",
    r"\b[Ww]rites\b", r"\b[Tt]hings\b", r"\b(?:[Tt]he\s+same|[Oo]ne|[Aa]ny|[Aa]nother)\s+(?:sort\s+of\s+)?thing\b",
    r"\\begin\{(?:omchart|ommap|source|chronology)\}(?:\{[^{}]*\}){1,2}",
]
