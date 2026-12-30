"""Rebuild both panel views and the assembled ForemkaCAD comparison from DXF."""
from generate_guides import kit
from visualize_assembly import ROOT, parse_dxf, contour_points

out = ROOT / "renders"
families = ("finger_only", "m3")
panels = {family: [parse_dxf(ROOT / "dxf" / path)
                   for path in kit(family, "plain", "de9", "vent", 5)]
          for family in families}


def model():
    lines = []
    for family, origin, rim in zip(families, (0, 420), (0, 8)):
        wall = origin + rim
        planes = [("xy", 0), ("xy", 69), ("xz", rim),
                  ("yz", wall + 326), ("yz", wall), ("xz", rim + 203)]
        for n, (plane, offset) in enumerate(planes, 1):
            def point(x, y):
                if plane == "xy":
                    return f"[{origin+x:.4f},{-y:.4f}]"
                if plane == "yz":
                    return f"[{-rim-x:.4f},{y:.4f}]"
                return f"[{wall+x:.4f},{y:.4f}]"

            lines.append(f"s = sketch(offset_plane(plane.{plane},{offset})) {{")
            for kind, data in panels[family][n-1]:
                if kind == "circle":
                    lines.append(f"circle({point(*data[:2])},{data[2]})")
                else:
                    vertices = ",".join(point(*xy) for xy in data)
                    lines.append(f"polyline([{vertices}], closed=true)")
            lines.extend(["}", f"b = extrude(profile(s, near={point(20,40)}),3)",
                          f'name(b,"{family}_0{n}")'])
    lines.extend(['view("home")', 'fit()'])
    (out / "panel-prefixes.foremka").write_text("\n".join(lines), encoding="utf8")


def diagram():
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1320 802" role="img" aria-labelledby="title desc">',
           '<title id="title">A600 CrystalCase · finger_only / M3</title>',
           '<desc id="desc">Exploded DXF panels. 01 base, 02 lid, 03 rear, 04 right, 05 left, 06 front.</desc>',
           '<rect width="1320" height="802" fill="white"/>',
           '<style>text{font-family:Arial,sans-serif;text-anchor:middle;fill:#111;font-weight:bold}path,circle{stroke:#111;stroke-linejoin:round} .axis{stroke:#777;stroke-dasharray:6 6}</style>',
           '<path d="M660 20V782" stroke-width="1.5"/>']
    # Centres of separated panels, then endpoints for the number leaders.
    positions = [(330,690), (330,158), (391,317), (556,425), (104,397), (269,525)]
    leaders = [(72,700,166,678), (585,143,500,165), (594,284,522,324),
               (613,514,571,412), (51,302,91,382), (61,541,141,496)]
    for i, family in enumerate(families):
        width, depth = map(max, zip(*panels[family][0][0][1]))
        svg.extend([f'<g transform="translate({660*i} 0)">',
                    f'<text x="330" y="39" font-size="31">{"M3" if i else "FINGER ONLY"}</text>',
                    f'<text x="330" y="67" font-size="20">{width:g} × {depth:g} mm</text>',
                    '<path class="axis" d="M330 185V665M160 397L500 425M391 317L269 525" fill="none"/>'])
        for n, (cx, cy) in enumerate(positions, 1):
            def project(x, y):
                if n <= 2:
                    u, v = x-width/2, y-depth/2
                    return cx+u-.56*v, cy+.19*u+.39*v
                if n in (3, 6):
                    return cx+x-164.5, cy+.19*(x-164.5)+36-y
                return cx-.56*(x-103), cy+.39*(x-103)+36-y

            paths = []
            for contour in panels[family][n-1]:
                points = (project(*p) for p in contour_points(contour))
                paths.append('M'+' '.join(f'{x:.2f},{y:.2f}' for x,y in points)+'Z')
            key = f'{family}_0{n}'
            svg.extend([f'<g id="{key}"><title>{key}</title>',
                        f'<path d="{paths[0]}" transform="translate(0 3)" fill="#aaa" stroke-width="1.6"/>',
                        f'<path d="{" ".join(paths)}" fill="white" fill-rule="evenodd" stroke-width="1.05"/>',
                        f'<path d="{paths[0]}" fill="none" stroke-width="2"/></g>'])
        for n, (x, y, a, b) in enumerate(leaders, 1):
            svg.extend([f'<path d="M{x} {y}L{a} {b}" stroke-width="1.7"/>',
                        f'<circle cx="{a}" cy="{b}" r="3"/>',
                        f'<circle cx="{x}" cy="{y}" r="22" fill="white" stroke-width="2.4"/>',
                        f'<text x="{x}" y="{y+8}" font-size="23">0{n}</text>'])
        svg.append('</g>')
    svg.append('</svg>')
    (out / "panel-prefixes.svg").write_text("\n".join(svg)+"\n", encoding="utf8")


if __name__ == "__main__":
    model()
    diagram()
