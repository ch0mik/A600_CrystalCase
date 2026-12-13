"""Check exported panels and guides. Requires Shapely 2."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from itertools import combinations
from shapely.geometry import Polygon, Point
from shapely.affinity import translate
from visualize_assembly import parse_dxf, ram_pins

ROOT = Path(__file__).resolve().parents[1]
DXF = ROOT / "dxf"


def profiles(path):
    raw = path.read_text("ascii").splitlines()
    assert "$MEASUREMENT" in raw and raw[raw.index("$MEASUREMENT")+2] == "1"
    rings = []
    for kind, data in parse_dxf(path):
        if kind == "poly":
            assert len(set(data)) == len(data), path
            shape = Polygon(data)
        else:
            shape = Point(*data[:2]).buffer(data[2], quad_segs=96)
        assert shape.is_valid and shape.area > 0, path
        rings.append(shape)
    for i, v in enumerate(raw):
        if v == "POLYLINE":
            assert raw[i+2] == "CUT" and raw[i+raw[i:].index("70")+1] == "1"
    assert all(rings[0].contains(r) for r in rings[1:]), path
    assert all(a.disjoint(b) for a,b in combinations(rings[1:],2)), path
    return rings


def check_kit(files, family, height, side, front):
    assert files[0] == f"{family}/01_bottom_{family}_3mm.dxf"
    assert files[1].startswith(f"{family}/02_")
    for n in (3,4,5):
        assert files[n-1].startswith(f"{height}mm/common/0{n}_")
    assert ("usb" in files[3]) == (side == "usb")
    assert ("gti" in files[5]) == (front == "gti")
    assert front != "gti" or side == "de9"
    assert files[6:] == (["common/gotek_carrier_3mm.dxf"]
                         if side == "usb" or front == "gti" else [])


def guides():
    for height in (6,12,18):
        folder = ROOT / f"assembly_{height}mm"
        index = (folder/"README.md").read_text(encoding="utf8")
        builds = comparisons = 0
        for card in folder.glob("*/*.md"):
            family = card.parent.name
            lid,side,front = card.stem.split("-")
            assert card.relative_to(folder).as_posix() in index
            s = card.read_text(encoding="utf8")
            assert f"{height} mm" in s
            if (side,front) == ("usb","gti"):
                assert "Comparison only" in s and "## DXF" not in s
                assert f"({lid}-de9-gti.md)" in s
                comparisons += 1
                continue
            assert "## Polski" in s and "## English" in s
            files = re.findall(r"\(\.\./\.\./dxf/([^)]+)\)",s)
            check_kit(files,family,height,side,front)
            builds += 1
            if height == 6 and front == "gti":
                for i,bad in [(0,"12mm/01"),(2,"12mm/common/03_rear"),(3,"6mm/common/04_usb"),(6,None)]:
                    trial = files.copy()
                    if bad:
                        trial[i] = bad
                    else:
                        trial.pop()
                    try:
                        check_kit(trial,family,height,side,front)
                    except AssertionError:
                        continue
                    raise AssertionError(trial)
        assert (builds,comparisons) == (30,6)
    for path in ROOT.rglob("*.svg"):
        ET.parse(path)
    for path in ROOT.rglob("*.md"):
        if path.name == "PLAN_6MM.md":
            continue
        for url in re.findall(r"\]\(([^)]+)\)",path.read_text(encoding="utf8")):
            if url.startswith(("https:", "http:", "#")):
                continue
            dest = path.parent / url.split("#")[0]
            assert dest.exists() and dest.name in {p.name for p in dest.parent.iterdir()}, (path,url)
    print("90 builds, 18 comparisons, links and SVG XML OK")


def main():
    paths = list(DXF.rglob("*.dxf"))
    assert len(paths) == 24
    parts = {p:profiles(p) for p in paths}
    for path in sorted((DXF/"6mm/common").glob("*.dxf")):
        panel = parts[path]
        old = parts[DXF/"12mm/common"/path.name]
        assert panel[0].equals(old[0])
        assert len(panel) == len(old) == (9 if path.name.startswith("03") else 5 if "usb" in path.name else 2)
        for i,(new,prev) in enumerate(zip(panel[1:],old[1:])):
            x,y,r,t = new.bounds
            extra = int(i == 0 and not path.name.startswith("03"))
            target = list(translate(prev,yoff=-6).bounds)
            target[3] += extra
            assert max(abs(a-b) for a,b in zip(new.bounds,target)) < .01
            if extra:
                print(path.name, round(r-x,3), round(t-y,3), y,t)
        print("Min web",round(min(a.boundary.distance(b.boundary) for a,b in combinations(panel,2)),3))
    for family,offset in [("finger_only",0),("m3",8)]:
        base = parts[DXF/family/f"01_bottom_{family}_3mm.dxf"]
        for x,y,d in [(317.912,28.352,3.4),(11.08,194.976,3.4),(288.956,156.622,3.4),
                      (164.496,193.96,3.8),(280.066,102.393,3.8)]:
            assert any(r.centroid.distance(Point(x+offset,y+offset)) < .01 and
                       abs(r.bounds[2]-r.bounds[0]-d)<.01 for r in base)
        vents = base[-7:]
        for depth in (6.35,7,7.62):
            count = sum(any(v.contains(Point(x+offset,y+offset+7-depth).buffer(.4))
                            for v in vents) for x,y in ram_pins())
            print(family,depth,count,"of 80 pin envelopes clear")
            assert count < 80
    guides()


if __name__ == "__main__":
    main()
