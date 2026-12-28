"""Book 3 -- en. Curation only; the rules live in tools/termlink/.
STOP (ordinary word outside its defining chapter), DROP (never a link), NO_CAPITAL (skip sentence-initial matches),
EXTRA (manual term -> label), EXTRA_PROTECT (regex phrases in another sense; multi-word patterns use \\s+).
History homographs: state, estate, order, empire, province, crown, court, house, church, movement, party, union, front."""
# everyday words outside their defining chapter: worthy of credit, the history of ..., clear proof, ivory bands,
# the slave's collapse, a triumph over, under seal, Teotihuacan's Citadel, storage pits.
STOP = {"credit", "Credit", "interest", "Interest", "history", "History", "proof", "band", "bands", "storage", "Storage",
        "collapse", "Collapse", "triumph", "seal", "seals", "citadel", "Citadel", "comedy", "tragedy", "market", "markets",
        "colony", "confederation", "exile", "exiles", "cultivation", "Cultivation", "axiom", "axioms"}  # fmt: skip
# King Wu Ding; Tacitus, Annals
NO_CAPITAL = {"ding", "annals"}
EXTRA = {}
# "Buddha", "Nandas", "arya" are index words of a method box on dating texts, not terms with a definition;
# "Annals" stands in titles (Tacitus, the Dai Viet).
DROP = {"Buddha", "Jains", "Mahavira", "Nandas", "arya", "Arya", "aryas", "Annals"}
DERIVED = {}
AMBIG_POLICY = "drop"
EXTRA_PROTECT = [
    r"ivory\s+bands", r"prophet\s+Zarathustra", r"never\s+name\s+the\s+prophet",
    r"US\s+Census",
    r"\\begin\{(?:omchart|ommap|source|chronology)\}(?:\{[^{}]*\}){1,2}",
]
