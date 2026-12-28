from pathlib import Path


def test_maps_written():
    out = Path(__file__).parent / "out"
    for n in ("europe1962", "world1980"):
        assert (out / f"{n}.tex").stat().st_size > 5000
