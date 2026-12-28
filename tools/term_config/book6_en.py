"""Book 6 -- en. Curation only; the rules live in tools/termlink/.
STOP (ordinary word outside its defining chapter), DROP (never a link), NO_CAPITAL (skip sentence-initial matches),
EXTRA (manual term -> label), EXTRA_PROTECT (regex phrases in another sense; multi-word patterns use \\s+).
History homographs: state, estate, order, empire, province, crown, court, house, church, movement, party, union, front."""
# everyday words outside their defining chapter: the left of a map, public trust, a bond to the lord, Dumas the author, public domain.
STOP = {"nationality", "Nationality", "nationalities", "Nationalities", "left", "Left", "right", "Right", "trust", "Trust", "trusts", "Trusts", "bond", "Bond", "bonds", "Bonds", "reserve", "Reserve", "reserves", "Reserves", "draft", "Draft", "drafts", "Drafts", "domain", "Domain", "domains", "Domains", "corporation", "Corporation", "corporations", "Corporations", "regent", "Regent", "regents", "Regents", "duma", "Duma", "dumas", "Dumas", "drain", "Drain", "drains", "Drains", "revival", "Revival", "factory", "Factory", "factories", "Factories", "indemnity", "Indemnity", "homestead", "Homestead", "homesteads", "Homesteads"}  # fmt: skip
NO_CAPITAL = set()
EXTRA = {}
DROP = {"left", "right", "Left", "Right"}  # the verb, the place on a map; the political words are explained where they stand
DERIVED = {}
AMBIG_POLICY = "drop"
EXTRA_PROTECT = [
    r"public\s+domain",
    r"\\begin\{(?:omchart|ommap|source|chronology)\}(?:\{[^{}]*\}){1,2}",
]
