"""Check exported panels and guides. Requires Shapely 2."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from itertools import combinations
from shapely.geometry import Polygon, Point, box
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
    for height in (5,):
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
            if front == "gti":
                for i,bad in [(0,"invalid/01"),(2,"invalid/common/03_rear"),(3,"5mm/common/04_usb"),(6,None)]:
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
        for url in re.findall(r"\]\(([^)]+)\)",path.read_text(encoding="utf8")):
            if url.startswith(("https:", "http:", "#")):
                continue
            dest = path.parent / url.split("#")[0]
            assert dest.exists() and dest.name in {p.name for p in dest.parent.iterdir()}, (path,url)
    print("30 builds, 6 comparisons, links and SVG XML OK")


def main():
    paths = list(DXF.rglob("*.dxf"))
    assert len(paths) == 16
    parts = {p:profiles(p) for p in paths}
    for height in (5,):
        rear = parts[DXF/f"{height}mm/common/03_rear_io_3mm.dxf"]
        # CN8 face in simulate_io.py, radius 7.5 mm and 1 mm minimum clearance.
        inlet = Point(17.51, 3 + height + 1.6 + 9.5)
        assert rear[1].contains(inlet)
        assert rear[1].boundary.distance(inlet) >= 8.5 - .001
        assert abs(rear[1].bounds[3] - 31.2) < .001
        # RCA axes from 9c6ccea, modelled barrels Ø8 at PCB top + 6 mm.
        for idx, x in [(3,69.694), (5,135.734), (5,148.434)]:
            axis = Point(x, 3 + height + 1.6 + 6)
            assert rear[idx].contains(axis.buffer(4.6, quad_segs=96))
        assert abs(rear[3].centroid.x - 69.694) < .001
        for opening, width, h in zip(rear[1:3], (18.2, 25), (20.6, 14)):
            x, y, right, top = opening.bounds
            assert abs(right - x - width) < .001 and abs(top - y - h) < .001
        # Straight half-lengths and corner radii for RF, composite and audio.
        for slot, cx, hx, hy, radius in [(rear[2],45.878,6.5,1,6),
                                        (rear[3],69.694,0,1,5.75),
                                        (rear[5],142.084,6,1,6)]:
            assert abs(slot.bounds[3]-slot.bounds[1]-2*(hy+radius)) < .001
            for x,y in slot.exterior.coords:
                dx = max(0, abs(x-cx) - hx)
                dy = max(0, abs(y-slot.centroid.y) - hy)
                assert abs(dx**2 + dy**2 - radius**2) < .002
        web = min(a.boundary.distance(b.boundary) for a,b in combinations(rear,2))
        print(f"Rear {height} mm minimum web: {web:.3f} mm")
        assert web >= 3 - 1e-6, (height, web)
        for dx in (-44.33/2, 44.33/2):
            assert rear[4].contains(Point(102.779 + dx, height + 11.8).buffer(1.8))
    centres = {
        "03_rear_io": [20.9,16.7,17.55,16.8,17.9,16.8,16.8,16.8],
        "04_right_io": [16.7],
        "04_right_io_gotek_usb": [16.7,43,43,43],
        "05_left_pcmcia": [16.1,36,36,36],
    }
    for name,expected in centres.items():
        panel = parts[DXF/"5mm/common"/f"{name}_3mm.dxf"]
        assert len(panel) == len(expected)+1
        for ring,z in zip(panel[1:],expected):
            assert abs(ring.centroid.y-z) < .001, (name,z)
        if name.startswith(("04","05")):
            x,y,r,t = panel[1].bounds
            w,h = 64,13
            assert abs(r-x-w)<.001 and abs(t-y-h)<.001
        if name.startswith("04"):
            assert all(abs(a-b)<.001 for a,b in zip(panel[1].bounds,(96.476,10.2,160.476,23.2)))
            for axis in (112.474,144.478):
                shell = Polygon([(axis-9.5,20.26),(axis+9.5,20.26),
                                 (axis+7.9,11.26),(axis-7.9,11.26)])
                assert panel[1].contains(shell.buffer(1))
        if name == "05_left_pcmcia":
            assert abs(panel[1].centroid.x - 129.825) < .001
            for thickness in (5, 10.5):
                gauge = box(102.825,11.1,156.825,11.1+thickness)
                assert panel[1].contains(gauge)
                assert panel[1].boundary.distance(gauge) >= 1 - .001
            usb_axis = (panel[0].bounds[0] + panel[1].bounds[0]) / 2
            for ring,dx,w,h in zip(panel[2:],(0,-20,20),(20,3.4,3.4),(11,3.4,3.4)):
                x,y,r,t = ring.bounds
                assert abs(ring.centroid.x - usb_axis - dx) < .001
                assert abs(r-x-w)<.001 and abs(t-y-h)<.001
        web = min(a.boundary.distance(b.boundary) for a,b in combinations(panel,2))
        assert web >= 3 - 1e-6, (name,web)
        print(name, "minimum web",round(web,3))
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
