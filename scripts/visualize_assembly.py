"""Deterministic SVG visualization from the generated DXF and A600 KiCad PCB.

This is intentionally not an AI image generator.  It reads the production DXF
contours, reads major component footprints from Amiga600.kicad_pcb and projects
the resulting geometry into an orthographic 3D technical view.
"""

from __future__ import annotations

import argparse
import html
import math
import re
from dataclasses import dataclass
from pathlib import Path

from generate_dxf import PCB_X, PCB_Y, PCB_T, SIMPLE_SHEET_T


ROOT = Path(__file__).resolve().parents[1]
W, D = 329.0, 206.0
PLATE_OVERHANG = 8.0
GOTEK_CARRIER_X, GOTEK_CARRIER_Y = 203.0, 17.0


@dataclass
class Shape:
    points: list[tuple[float, float, float]]
    fill: str
    stroke: str = "#252b30"
    opacity: float = 1.0
    width: float = 0.8
    dash: str | None = None
    closed: bool = True


def parse_dxf(path: Path):
    lines = path.read_text("ascii").splitlines()
    pairs = [(lines[i].strip(), lines[i + 1].strip())
             for i in range(0, len(lines) - 1, 2)]
    contours = []
    i = 0
    while i < len(pairs):
        code, value = pairs[i]
        if code == "0" and value == "POLYLINE":
            pts = []
            i += 1
            while i < len(pairs):
                c, v = pairs[i]
                if c == "0" and v == "SEQEND":
                    break
                if c == "0" and v == "VERTEX":
                    x = y = None
                    i += 1
                    while i < len(pairs) and pairs[i][0] != "0":
                        if pairs[i][0] == "10": x = float(pairs[i][1])
                        if pairs[i][0] == "20": y = float(pairs[i][1])
                        i += 1
                    if x is not None and y is not None:
                        pts.append((x, y))
                    continue
                i += 1
            contours.append(("poly", pts))
        elif code == "0" and value == "CIRCLE":
            x = y = r = None
            i += 1
            while i < len(pairs) and pairs[i][0] != "0":
                c, v = pairs[i]
                if c == "10": x = float(v)
                if c == "20": y = float(v)
                if c == "40": r = float(v)
                i += 1
            contours.append(("circle", (x, y, r)))
            continue
        i += 1
    return contours


def circle_points(cx, cy, radius, count=40):
    return [(cx + radius * math.cos(2 * math.pi * i / count),
             cy + radius * math.sin(2 * math.pi * i / count))
            for i in range(count)]


def contour_points(contour):
    kind, data = contour
    if kind == "poly":
        return data
    return circle_points(*data)


def add_panel(shapes, dxf_path, mapper, fill="#c9f4ff", opacity=0.13):
    contours = parse_dxf(dxf_path)
    outer = [mapper(x, y) for x, y in contour_points(contours[0])]
    shapes.append(Shape(outer, fill, "#5f7f8d", opacity, 0.9))
    for contour in contours:
        pts = [mapper(x, y) for x, y in contour_points(contour)]
        shapes.append(Shape(pts, "none", "#6f8d98", 0.92, 0.65))


def parse_edge_cuts(pcb_path: Path):
    """Read and stitch the motherboard outline directly from KiCad."""
    text = pcb_path.read_text(errors="replace")
    number = r"(-?[\d.]+)"
    segments = []
    line_re = re.compile(
        rf"\(gr_line \(start {number} {number}\) \(end {number} {number}\) "
        rf"\(layer Edge\.Cuts\)")
    arc_re = re.compile(
        rf"\(gr_arc \(start {number} {number}\) \(end {number} {number}\) "
        rf"\(angle {number}\) \(layer Edge\.Cuts\)")
    for match in line_re.finditer(text):
        x1, y1, x2, y2 = map(float, match.groups())
        segments.append([(x1, y1), (x2, y2)])
    for match in arc_re.finditer(text):
        cx, cy, sx, sy, sweep = map(float, match.groups())
        radius = math.hypot(sx-cx, sy-cy)
        start_angle = math.atan2(sy-cy, sx-cx)
        count = max(8, math.ceil(abs(sweep)/10))
        points = []
        for i in range(count + 1):
            angle = start_angle + math.radians(sweep)*i/count
            points.append((cx+radius*math.cos(angle),
                           cy+radius*math.sin(angle)))
        segments.append(points)
    if not segments:
        raise ValueError("No Edge.Cuts geometry found in the KiCad PCB")

    outline = segments.pop(0)
    tolerance = 0.002
    while segments:
        endpoint = outline[-1]
        for index, segment in enumerate(segments):
            if math.dist(endpoint, segment[0]) <= tolerance:
                outline.extend(segment[1:])
                segments.pop(index)
                break
            if math.dist(endpoint, segment[-1]) <= tolerance:
                outline.extend(reversed(segment[:-1]))
                segments.pop(index)
                break
        else:
            raise ValueError(f"Disconnected Edge.Cuts contour at {endpoint}")
    if math.dist(outline[0], outline[-1]) > tolerance:
        raise ValueError("Edge.Cuts contour is not closed")
    return outline[:-1]


def parse_mounting_holes(pcb_path: Path):
    """Read the five selected through holes and their drills from KiCad."""
    wanted = {"H1", "H2", "H3", "MT5", "MT6"}
    holes = []
    text = pcb_path.read_text(errors="replace")
    for block in extract_module_blocks(text):
        ref_m = re.search(r"\(fp_text reference\s+([^\s\)]+)", block)
        if not ref_m or ref_m.group(1) not in wanted:
            continue
        at_m = re.search(r"^    \(at\s+([-\d.]+)\s+([-\d.]+)", block, re.M)
        drill_m = re.search(r"\(drill\s+([-\d.]+)\)", block)
        if not at_m or not drill_m:
            raise ValueError(f"Missing position/drill for {ref_m.group(1)}")
        holes.append((ref_m.group(1), float(at_m.group(1)),
                      float(at_m.group(2)), float(drill_m.group(1))))
    found = {ref for ref, *_ in holes}
    if found != wanted:
        raise ValueError(f"Missing mounting holes: {sorted(wanted-found)}")
    return sorted(holes)


def add_prism(shapes, footprint, z0, z1, fill, stroke="#15231d",
              opacity=1.0):
    bottom = [(x, y, z0) for x, y in footprint]
    top = [(x, y, z1) for x, y in footprint]
    for i in range(len(footprint)):
        j = (i + 1) % len(footprint)
        shapes.append(Shape([bottom[i], bottom[j], top[j], top[i]],
                            fill, stroke, opacity, 0.45))
    shapes.append(Shape(top, fill, stroke, opacity, 0.65))


def rotated_rect(cx, cy, width, depth, angle):
    a = math.radians(angle)
    ca, sa = math.cos(a), math.sin(a)
    pts = []
    for x, y in ((-width/2, -depth/2), (width/2, -depth/2),
                 (width/2, depth/2), (-width/2, depth/2)):
        pts.append((cx + x*ca - y*sa, cy + x*sa + y*ca))
    return pts


def extract_module_blocks(text):
    for match in re.finditer(r"^  \(module ", text, re.M):
        start = match.start() + 2
        depth = 0
        begun = False
        for i in range(start, len(text)):
            if text[i] == "(":
                depth += 1; begun = True
            elif text[i] == ")":
                depth -= 1
            if begun and depth == 0:
                yield text[start:i+1]
                break


def parse_major_components(pcb_path: Path):
    text = pcb_path.read_text(errors="replace")
    components = []
    wanted = ("PLCC", "DIP", "SOJ", "SOIC", "SOP", "DB9", "DB23",
              "DB25", "RCA", "Power", "S-Video", "PCMCIA", "IDE",
              "FFC", "Expansion", "Floppy", "Oscillator", "Crystal")
    for block in extract_module_blocks(text):
        name_m = re.match(r"\(module\s+([^\s]+)", block)
        at_m = re.search(r"^    \(at\s+([-\d.]+)\s+([-\d.]+)(?:\s+([-\d.]+))?\)",
                         block, re.M)
        ref_m = re.search(r"\(fp_text reference\s+([^\s\)]+)", block)
        if not name_m or not at_m:
            continue
        name = name_m.group(1).split(":")[-1]
        if not any(token in name for token in wanted):
            continue
        coords = []
        for m in re.finditer(r"\(fp_line \(start ([-\d.]+) ([-\d.]+)\) "
                             r"\(end ([-\d.]+) ([-\d.]+)\)", block):
            coords += [(float(m.group(1)), float(m.group(2))),
                       (float(m.group(3)), float(m.group(4)))]
        if not coords:
            continue
        minx = min(x for x, _ in coords); maxx = max(x for x, _ in coords)
        miny = min(y for _, y in coords); maxy = max(y for _, y in coords)
        width = max(1.5, maxx-minx); depth = max(1.5, maxy-miny)
        local_cx = (minx+maxx)/2; local_cy = (miny+maxy)/2
        x, y = float(at_m.group(1)), float(at_m.group(2))
        # KiCad positive rotation is counterclockwise in a Y-down board view.
        angle = -float(at_m.group(3) or 0)
        a = math.radians(angle)
        cx = x + local_cx*math.cos(a) - local_cy*math.sin(a)
        cy = y + local_cx*math.sin(a) + local_cy*math.cos(a)
        ref = ref_m.group(1) if ref_m else ""
        components.append((ref, name, PCB_X+cx, PCB_Y+cy,
                           width, depth, angle))
    return components


def norm(v):
    length = math.sqrt(sum(x*x for x in v))
    return tuple(x/length for x in v)


def sub(a, b): return tuple(x-y for x, y in zip(a, b))
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def cross(a, b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],
            a[0]*b[1]-a[1]*b[0])


def render_svg(shapes, output: Path, camera, title):
    target = (W/2, D/2, 35.0)
    forward = norm(sub(target, camera))
    # Camera basis must preserve the enclosure's left/right orientation.
    # Reversing this cross product mirrors the complete assembly horizontally.
    right = norm(cross((0, 0, 1), forward))
    up = cross(forward, right)
    def raw_project(p): return (dot(p, right), -dot(p, up))
    all_raw = [raw_project(p) for shape in shapes for p in shape.points]
    minx = min(x for x, _ in all_raw); maxx = max(x for x, _ in all_raw)
    miny = min(y for _, y in all_raw); maxy = max(y for _, y in all_raw)
    canvas_w, canvas_h, margin, footer = 1600, 1050, 55, 130
    scale = min((canvas_w-2*margin)/(maxx-minx),
                (canvas_h-footer-2*margin)/(maxy-miny))
    def project(p):
        x, y = raw_project(p)
        return (margin+(x-minx)*scale, margin+(y-miny)*scale)
    ordered = sorted(shapes,
                     key=lambda s: -sum(sum((p[i]-camera[i])**2 for i in range(3))
                                           for p in s.points)/len(s.points))
    body = []
    for s in ordered:
        pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in map(project, s.points))
        tag = "polygon" if s.closed else "polyline"
        dash = f' stroke-dasharray="{s.dash}"' if s.dash else ""
        body.append(f'<{tag} points="{pts}" fill="{s.fill}" '
                    f'fill-opacity="{s.opacity:.3f}" stroke="{s.stroke}" '
                    f'stroke-opacity="{min(1,s.opacity+0.3):.3f}" '
                    f'stroke-width="{s.width}"{dash}/>' )
    note1 = "TECHNICAL VIEW — NOT AI-GENERATED: production DXF + A600Reborn Amiga600.kicad_pcb"
    note2 = "PiStorm16/CM4 and Gotek electronics are intentionally not rendered: no public mechanical CAD"
    note3 = "KiCad footprint outlines are flat. Carrier plane 32 mm above PCB underside is illustrative. Measure the installed drive."
    if "6 mm spacers" in title:
        note2 = "OpenAmiga rev. 1 interference study: connector pins hit the vented base. Do not force assembly."
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{canvas_w}" height="{canvas_h}" viewBox="0 0 {canvas_w} {canvas_h}">
<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f8fafb"/><stop offset="1" stop-color="#dfe5e8"/></linearGradient></defs>
<rect width="100%" height="100%" fill="url(#bg)"/>
{''.join(body)}
<rect x="35" y="10" width="900" height="45" rx="7" fill="#ffffff" fill-opacity="0.82"/>
<text x="55" y="42" font-family="Segoe UI,Arial" font-size="25" font-weight="600" fill="#182126">{html.escape(title)}</text>
<rect x="35" y="{canvas_h-footer+12}" width="1530" height="105" rx="8" fill="#ffffff" fill-opacity="0.88" stroke="#9ba9af"/>
<text x="55" y="{canvas_h-footer+42}" font-family="Consolas,monospace" font-size="16" fill="#203038">{html.escape(note1)}</text>
<text x="55" y="{canvas_h-footer+70}" font-family="Consolas,monospace" font-size="16" fill="#8a2f2f">{html.escape(note2)}</text>
<text x="55" y="{canvas_h-footer+96}" font-family="Consolas,monospace" font-size="15" fill="#405159">{html.escape(note3)}</text>
</svg>'''
    output.write_text(svg, encoding="utf-8")


def add_enclosure(shapes, standoff=12):
    dxf = ROOT / "dxf" / f"{standoff:g}mm"
    bottom_path = ROOT / "dxf/m3/01_bottom_m3_3mm.dxf"
    # Wall tabs locate in the overhanging horizontal plates.  Four external
    # M3 columns clamp the lid and base without crossing the motherboard.
    add_panel(shapes, bottom_path,
              lambda x, y: (x, y, 3.0), opacity=0.10)
    add_panel(shapes, ROOT/"dxf/m3/02_top_m3_3mm.dxf",
              lambda x, y: (x, y, 69.0), opacity=0.11)
    add_panel(shapes, dxf/"common/03_rear_io_3mm.dxf",
              lambda x, z: (PLATE_OVERHANG+x, PLATE_OVERHANG, z), opacity=0.12)
    add_panel(shapes, ROOT/"dxf/common/06_front_gotek_gti_3mm.dxf",
              lambda x, z: (PLATE_OVERHANG+x, PLATE_OVERHANG+D, z), opacity=0.12)
    add_panel(shapes, dxf/"common/05_left_pcmcia_3mm.dxf",
              lambda y, z: (PLATE_OVERHANG, PLATE_OVERHANG+y, z), opacity=0.12)
    # GTI uses an internal Gotek. Keep the standard DE-9 right wall without
    # Gotek USB/button openings, matching the assembly guide recommendation.
    add_panel(shapes, dxf/"common/04_right_io_3mm.dxf",
              lambda y, z: (PLATE_OVERHANG+W, PLATE_OVERHANG+y, z), opacity=0.12)


def build_scene(pcb_path: Path, view: str, standoff=12):
    shapes = []
    add_enclosure(shapes, standoff)
    pcb_z = SIMPLE_SHEET_T + standoff

    if standoff == 6:
        # OpenAmiga rev 1 aligned on P9 with 7 mm insertion. M3 origin.
        ram = rotated_rect(224.282+14, 146.67+14, 84.328, 48.26, 0)
        add_prism(shapes, ram, pcb_z-5.24, pcb_z-3.64, "#20bca5")
        for x, y in ram_pins():
            add_prism(shapes, rotated_rect(x+8, y+8, .45, .45, 0),
                      pcb_z-6.44, pcb_z-5.24, "#d29432")
    # Exact motherboard Edge.Cuts and five actual mounting holes.
    mounting_holes = parse_mounting_holes(pcb_path)
    for _ref, x, y, _diameter in mounting_holes:
        add_prism(
            shapes,
            [(PLATE_OVERHANG+PCB_X+px, PLATE_OVERHANG+PCB_Y+py)
             for px, py in circle_points(x, y, 3.0, 20)],
            SIMPLE_SHEET_T, pcb_z, "#b98546", "#65451f", 0.9,
        )
    board = [(PLATE_OVERHANG+PCB_X+x, PLATE_OVERHANG+PCB_Y+y)
             for x, y in parse_edge_cuts(pcb_path)]
    add_prism(shapes, board, pcb_z, pcb_z+PCB_T, "#16734f", "#0d4b34", 0.96)
    for _ref, x, y, diameter in mounting_holes:
        pts = [(PLATE_OVERHANG+PCB_X+px, PLATE_OVERHANG+PCB_Y+py,
                pcb_z+PCB_T+0.05)
               for px, py in circle_points(x, y, diameter/2, 28)]
        shapes.append(Shape(pts, "#172724", "#07100e", 1.0, 0.4))

    # Footprint bounds remain flat: the PCB file does not provide reliable
    # installed-component heights, so no synthetic Z dimensions are added.
    for _ref, _name, cx, cy, width, depth, angle in parse_major_components(pcb_path):
        footprint = [(PLATE_OVERHANG+x, PLATE_OVERHANG+y, pcb_z+PCB_T+0.05)
                     for x, y in rotated_rect(cx, cy, width, depth, angle)]
        shapes.append(Shape(footprint, "none", "#18352c", 0.72, 0.45))

    # Exact project-designed carrier above CN11.  It shares the H1 and MT6
    # motherboard standoff axes; Gotek electronics remain intentionally absent.
    add_panel(shapes, ROOT/"dxf/common/gotek_carrier_3mm.dxf",
              lambda x, y: (PLATE_OVERHANG+GOTEK_CARRIER_X+x,
                            PLATE_OVERHANG+GOTEK_CARRIER_Y+y, pcb_z+32.0),
              fill="#87959a", opacity=0.30)

    if view == "front-right":
        camera = (470.0, 360.0, 280.0)
        view_title = "front-right"
    else:
        camera = (-170.0, -220.0, 250.0)
        view_title = "rear-left"
    title = f"A600 acrylic enclosure — M3, {standoff} mm spacers, {view_title} view"
    return shapes, camera, title


def ram_pins():
    # 4UCON 10156, four staggered rows in finger_only coordinates
    for i in range(40):
        for row in (i % 2, 2 + i % 2):
            yield 191.928 + i*1.27, 143.018 + row*1.9


def ram_section(output):
    contours = parse_dxf(ROOT / "dxf/finger_only/01_bottom_finger_only_3mm.dxf")
    cuts = "".join('<polygon points="' + " ".join(f"{x},{y}" for x,y in pts)
                   + '"/>' for kind, pts in contours[-7:])
    def pin_color(y):
        return "#007566" if min(abs(y-v) for v in range(128,181,8)) + .4 <= 1.5 else "#bc2319"
    pins = "".join(f'<circle cx="{x}" cy="{y}" r=".4" fill="{pin_color(y)}"/>' for x,y in ram_pins())
    output.write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 550" width="1240" height="550">
<rect width="1240" height="550" fill="#f3f7fa"/>
<g font-family="Arial,sans-serif" fill="#163249" font-size="18">
<text x="34" y="46" font-size="27" font-weight="bold">OpenAmiga rev. 1  /  6 mm  ·  7 mm insertion</text>
<text x="34" y="90">01   ·   Top view, rear up   /   finger_only</text>
<g transform="translate(30 108) scale(5.3) translate(-175 -120)">
<rect x="175" y="120" width="111" height="62" fill="#bddbe9"/>
<g fill="white" stroke="#326484" stroke-width=".3">{cuts}</g>
<rect x="188.118" y="128.54" width="84.328" height="48.26" rx="1.27" stroke="#007566" stroke-width=".45" fill="#00b694" fill-opacity=".12"/>
<path d="M190.658 135.54H242.728" stroke="#bd571c" stroke-width="1"/>
<g fill="#9a420e">{pins}</g>

<g font-size="3.2"><text x="198" y="141">P9 / CONN1</text><text x="261" y="169">RTC</text><text x="243" y="172">L1</text></g></g>
<text x="34" y="468">Red pins hit solid acrylic · green pins over vents</text>
<text x="665" y="90">02   ·   Schematic section through P9   /   mm</text>
<g transform="translate(665 395) scale(1 -20)">
<path d="M0 0H188V3H0Z M218 0H268V3H218Z M298 0H348V3H298Z M378 0H535V3H378Z" fill="#94c2d8"/>
<rect width="245" y="9" height="1.6" fill="#345875"/>
<rect x="40" y="3" width="29" height="6" fill="#c69352"/>
<path d="M150 5.36H295V14.24H150V10.75H260V8.85H150Z" fill="#dd913b"/>
<rect x="138" y="3.76" width="365" height="1.6" fill="#007566"/>
<path d="M253.18 3.76V2.56M272.18 3.76V2.56M291.18 3.76V2.56M310.18 3.76V2.56" stroke="#bc2319" stroke-width="6"/>
</g>
<text x="665" y="171">A600 · Z 9</text><text x="979" y="142">4UCON 10156</text>
<text x="743" y="260">6</text><text x="991" y="270">RAM · Z 3.76</text>
<text x="815" y="382">Pins · Z 2.56</text><text x="1045" y="376">PMMA 3</text>
<text x="665" y="435">Bare board gap 0.76 · pins project 1.20</text>
<text x="665" y="468">C8 estimate · Z 2.16 vs solid base top Z 3</text>
<text x="34" y="517" fill="#923b13">Interference · 0.44 mm at nominal pin length. Trial-fit equal shims and check ports. Measure Sordan and Archi-TECH separately.</text>
</g></svg>""", encoding="utf8")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--pcb", type=Path, required=True,
                        help="Path to A600Reborn Amiga600.kicad_pcb")
    parser.add_argument("--out-dir", type=Path)
    parser.add_argument("--standoff", type=int, choices=(6, 12, 18), default=12)
    args = parser.parse_args()
    if args.out_dir is None:
        args.out_dir = ROOT / "renders" / f"{args.standoff}mm"
    args.out_dir.mkdir(parents=True, exist_ok=True)
    if args.standoff == 6:
        ram_section(args.out_dir / "chip_ram_fit.svg")
    for view in ("front-right", "rear-left"):
        shapes, camera, title = build_scene(args.pcb, view, args.standoff)
        out = args.out_dir/f"assembly_{view}.svg"
        render_svg(shapes, out, camera, title)
        print(out)


if __name__ == "__main__":
    main()
