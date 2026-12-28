# Data of the history series

No dataset may be downloaded without the user's approval, given for that dataset (probes and mirrors included).

| File in data/derived/ | Origin | Licence |
|---|---|---|
| `cliopatria.sqlite` | built by `tools/derive_maps.py` from `data/raw/cliopatria/cliopatria.geojson.zip` (47,151,553 bytes, sha256 `20d8e38baf8ea958d149883bc9b8e10f72c703bfdc79cb655b4fe16534c2f003`), https://github.com/Seshat-Global-History-Databank/cliopatria/raw/main/cliopatria.geojson.zip, downloaded 2026-12-24 with the user's approval; one GeoJSON file inside; Windows Defender: no threat | CC BY 4.0 |
| `ne-land-50m.csv`, `ne-land-110m.csv`, `grade-4-ne-rivers.csv`, `grade-4-ne-lakes.csv`, `grade-6-ne-places.csv` | copied from `one-earth-and-space-sciences-book/data/derived/` (Natural Earth; its MANIFEST.md) | public domain |
| `intcal20.csv` | copied from the Earth series (Reimer et al. 2020) | cite the publication |
| `maddison_*.csv`, `pwt110.csv`, `wdi*`, `jst_r6.csv`, `gapminder.csv`, `faostat_crops.csv`, `ceds_co2_by_country.csv`, `eia_energy.csv`, `bls_cpi_all_items.csv` | copied from `one-economics-book/data/derived/` (approved by the user 2026-11-20; its `data/MANIFEST.md`) | CC BY 4.0; EIA and BLS public domain; JST CC BY-NC-SA 4.0; Gapminder CC BY 4.0, years before 1950 only |

`tools/derive_maps.py` needs the GeoJSON unzipped next to the zip; it is deleted afterwards (177 MB).
