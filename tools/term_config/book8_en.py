"""Book 8 -- en. Curation only; the rules live in tools/termlink/.
STOP (ordinary word outside its defining chapter), DROP (never a link), NO_CAPITAL (skip sentence-initial matches),
EXTRA (manual term -> label), EXTRA_PROTECT (regex phrases in another sense; multi-word patterns use \\s+).
History homographs: state, estate, order, empire, province, crown, court, house, church, movement, party, union, front."""
# everyday words outside their defining chapter: house rents, a negotiated settlement, the Malayan Emergency, any federation.
STOP = {"partition", "Partition", "rent", "Rent", "rents", "Rents", "refugee", "Refugee", "refugees", "Refugees", "directive", "Directive", "settlement", "Settlement", "settlements", "Settlements", "concession", "Concession", "concessions", "Concessions", "emergency", "Emergency", "federation", "Federation", "chip", "Chip", "chips", "Chips", "summit", "Summit", "suburb", "Suburb", "suburbs", "Suburbs", "containment", "Containment", "yield", "Yield", "yields", "Yields", "patronage", "Patronage", "sanctions", "Sanctions", "resettlement", "Resettlement"}  # fmt: skip
NO_CAPITAL = set()
EXTRA = {}
# the Khmer Rouge expression matches ordinary "new people"
DROP = {"new people", "New people"}
DERIVED = {}
AMBIG_POLICY = "drop"
EXTRA_PROTECT = [
    r"\\begin\{(?:omchart|ommap|source|chronology)\}(?:\{[^{}]*\}){1,2}",
]
