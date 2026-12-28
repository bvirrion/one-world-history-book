#!/usr/bin/env python3
"""data/raw/cliopatria/cliopatria.geojson -> data/derived/cliopatria.sqlite (main session only; standard library).

Table polity: name, type (POLITY or RELATION), y0, y1 (years, BC negative), area (km2), wikipedia, components, memberof,
w, e, s, n (bounding box), geom (zlib JSON: list of polygons, each a list of rings [[lon, lat], ...]).
Rings are simplified to 0.02 degree. Source: Cliopatria (Seshat Global History Databank), CC BY 4.0; sha256 in
data/MANIFEST.md.
"""
import json
import sqlite3
import sys
import zlib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "figdata" / "lib"))
from atlas import simplify  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent


def main():
    d = json.load(open(ROOT / "data/raw/cliopatria/cliopatria.geojson", encoding="utf8"))
    out = ROOT / "data/derived/cliopatria.sqlite"
    if out.exists():
        out.unlink()
    db = sqlite3.connect(out)
    db.execute("create table polity (name, type, y0 int, y1 int, area real, wikipedia, components, memberof, "
               "w real, e real, s real, n real, geom blob)")
    for f in d["features"]:
        p, g = f["properties"], f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        kept = []
        for poly in polys:
            rings = [[[round(x, 3), round(y, 3)] for x, y in simplify(r, 0.02)] for r in poly]
            rings = [r for r in rings if len(r) >= 4]
            if rings:
                kept.append(rings)
        if not kept:
            continue
        xs = [x for poly in kept for r in poly for x, _ in r]
        ys = [y for poly in kept for r in poly for _, y in r]
        db.execute("insert into polity values (?,?,?,?,?,?,?,?,?,?,?,?,?)",
                   (p["Name"], p["Type"], p["FromYear"], p["ToYear"], p["Area"], p["Wikipedia"], p["Components"],
                    p["MemberOf"], min(xs), max(xs), min(ys), max(ys),
                    zlib.compress(json.dumps(kept, separators=(",", ":")).encode())))
    db.execute("create index i on polity (name, y0)")
    db.commit()
    print(db.execute("select count(*), count(distinct name) from polity").fetchone(), out.stat().st_size)


if __name__ == "__main__":
    main()
