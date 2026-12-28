"""Book 5 -- en. Curation only; the rules live in tools/termlink/.
STOP (ordinary word outside its defining chapter), DROP (never a link), NO_CAPITAL (skip sentence-initial matches),
EXTRA (manual term -> label), EXTRA_PROTECT (regex phrases in another sense; multi-word patterns use \\s+).
History homographs: state, estate, order, empire, province, crown, court, house, church, movement, party, union, front."""
# everyday words outside their defining chapter: a share of, stayed open, in common, the Dutch regent and any regent, the American Congress, a murderer's confession.
STOP = {"share", "Share", "shares", "Shares", "open", "Open", "opens", "Opens", "closed", "Closed", "common", "Common", "commons", "Commons", "privilege", "Privilege", "privileges", "Privileges", "workshop", "Workshop", "workshops", "Workshops", "factor", "Factor", "factors", "Factors", "regent", "Regent", "regents", "Regents", "confession", "Confession", "confessions", "Confessions", "congress", "Congress", "commonwealth", "Commonwealth", "contribution", "Contribution", "contributions", "Contributions", "frontier", "Frontier", "frontiers", "Frontiers", "experiment", "Experiment", "experiments", "Experiments", "assembly", "Assembly", "patron", "Patron", "patrons", "Patrons", "academy", "Academy", "yield", "Yield", "yields", "Yields"}  # fmt: skip
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
AMBIG_POLICY = "drop"
EXTRA_PROTECT = [
    r"House\s+of\s+Commons", r"common\s+(?:objections|law|people|sense)",
    r"\\begin\{(?:omchart|ommap|source|chronology)\}(?:\{[^{}]*\}){1,2}",
]
