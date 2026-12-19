"""Build the open case and the port fit study from a local A600Reborn PCB."""
import argparse
import re
import ast
from pathlib import Path

from shapely.geometry import Point, Polygon, box
from generate_dxf import PCB_X, PCB_Y, PCB_T, SIMPLE_SHEET_T
from validate_5mm import profiles
from visualize_assembly import parse_edge_cuts, parse_major_components, parse_mounting_holes

ROOT = Path(__file__).resolve().parents[1]


def sketch(name, shape, z, height, color, near=None):
    def line(ring):
        coords = ",".join(f"[{x:.5f},{-y:.5f}]" for x,y in list(ring.coords)[:-1])
        return f"polyline([{coords}], closed=true)"
    assert shape.is_valid, name
    select = "" if near is None else f", near=[{near[0]},{-near[1]}]"
    return [f"s = sketch(offset_plane(plane.xy,{z:g})) {{", line(shape.exterior),
            *map(line, shape.interiors), "}", f"b = extrude(profile(s{select}),{height:g})",
            f'name(b,"{name}")', f'color(b,"{color}")']


def build(pcb, ram, height):
    out = ROOT / f"renders/{height}mm"
    # Leave the lid off so that all five mounts and the rear row are visible.
    source = (out/"finger_only_gti.foremka").read_text("utf8")
    blocks = source.split("s = sketch(")[1:]
    assert len(blocks) == 6 and "02_top" in blocks[1]
    model = ["s = sketch("+b.split('view("home")')[0].strip()
             for i,b in enumerate(blocks) if i != 1]
    base = profiles(ROOT/"dxf/finger_only/01_bottom_finger_only_3mm.dxf")
    bottom = SIMPLE_SHEET_T + height
    top = bottom + PCB_T
    board = Polygon([(x+PCB_X,y+PCB_Y) for x,y in parse_edge_cuts(pcb)])
    mounts = parse_mounting_holes(pcb)
    assert len(mounts) == 5
    for ref,x,y,d in mounts:
        x += PCB_X
        y += PCB_Y
        pt = Point(x,y)
        hole = min(base[1:],key=lambda r:r.centroid.distance(pt))
        assert hole.centroid.distance(pt) < .001 and hole.contains(pt.buffer(d/2))
        board = board.difference(pt.buffer(d/2,quad_segs=12))
        ring = pt.buffer(3.2,quad_segs=12).difference(pt.buffer(1.65,quad_segs=12))
        model += sketch(ref,ring,SIMPLE_SHEET_T,height,"#D0AD67",(x+2.5,y))
    # Register the component model at PCB origin. P9 and CONN1 pad 1 share X.
    raw = Path(__file__).with_name("A600Reborn_RAM_components.foremka").read_text("utf8")
    components = {}
    for block in raw.split("s = sketch(")[1:]:
        name = re.search(r'name\(b,"([^"]+)"',block)[1]
        components[name] = "s = sketch(" + block.strip()
    def outline(name):
        pts = ast.literal_eval(components[name].split("polyline(")[1].split(", closed")[0])
        return Polygon([(x,-y) for x,y in pts])
    from shapely.affinity import translate
    assert translate(outline("A600Reborn"),PCB_X,PCB_Y).hausdorff_distance(Polygon(board.exterior)) < .05
    ram_outline = Polygon(parse_edge_cuts(ram))
    expected = translate(ram_outline,185.928-118.110,122.54-53.34)
    assert outline("RAM_PCB").hausdorff_distance(expected) < .05
    def move(match):
        return f"[{float(match[1])+PCB_X:.5f},{float(match[2])-PCB_Y:.5f}]"
    for name,block in components.items():
        block = re.sub(r"\[(-?[\d.]+),(-?[\d.]+)\]",move,block)
        block = re.sub(r"plane.xy,(-?[\d.]+)",lambda m:f"plane.xy,{float(m[1])+bottom-5.24:g}",block)
        model.append(block)
    parts = {r:(x,y,w,d) for r,_,x,y,w,d,_ in parse_major_components(pcb)}
    def face(name,plane,distance,depth,contours,color):
        model.extend([f"s = sketch(offset_plane(plane.{plane},{distance:g})) {{",
                      *contours,"}",f"b = extrude(profile(s),{depth:g})",
                      f'name(b,"{name}")',f'color(b,"{color}")'])
    for ref,lab,count in [("CN9","RGB",23),("CN7","Serial",25),("CN6","Parallel",25),
                          ("CN5","Disk",23),("CN1","CN1",9),("CN2","CN2",9)]:
        side = count == 9
        x,y,w,d = parts[ref]
        u = -y if side else x
        plane = "yz" if side else "xz"
        z = bottom+7.76
        a = {9:9.5,23:19.165,25:20.55}[count]
        start,depth = (320,6.242) if side else (-3.314,8.314)
        def trapezoid(inset):
            t,b = a-inset,a-inset-1.6
            h = 4.5-inset
            return f"polyline([[{u-t},{z+h}],[{u+t},{z+h}],[{u+b},{z-h}],[{u-b},{z-h}]], closed=true)"
        face(lab+"_shell",plane,start,depth,[trapezoid(0)],"#B7C7D4")
        front = start+depth if side else start-.15
        face(lab+"_insert",plane,front,.15,[trapezoid(.55)],"#1E2B39")
        pins = []
        for row,n in enumerate(((count+1)//2,count//2)):
            for i in range(n):
                pin = u+(i-(n-1)/2)*2.77
                pins.append(f"circle([{pin},{z+1.42-row*2.84}],0.43)")
        face(lab+"_contacts",plane,front+.15 if side else front-.3,.3,pins,
             "#E9B74A" if ref not in ("CN5","CN7") else "#667886")
        half = {9:12.5,23:22.165,25:23.55}[count]
        face(lab+"_screws",plane,start,depth,[f"circle([{u+dx},{z}],1.8)" for dx in (-half,half)],"#95A5B6")
    for ref,lab,c in [("CN10","Video","#E9B32C"),("CN4","AudioL","#ECEADD"),("CN3","AudioR","#CB493C")]:
        x,y,_,_ = parts[ref]
        model.extend(sketch(lab+"_base",box(x-5,4,x+5,18),top,12,"#303743"))
        z = top+6
        face(lab,"xz",-4,8,[f"circle([{x},{z}],4)"],"#BEC6CD")
        face(lab+"_rim","xz",-4.3,.3,[f"circle([{x},{z}],3.55)"],c)
        face(lab+"_socket","xz",-4.4,.1,[f"circle([{x},{z}],1.6)"],"#161F2B")
    x = parts["CN8"][0]
    model.extend(sketch("Power",box(x-10.75,3.47,x+10.75,23.97),top,19,"#313746"))
    face("Power_inlet","xz",.47,3,[f"circle([{x},{top+9.5}],7.5)"],"#192331")
    face("Power_contacts","xz",.27,.2,[f"circle([{x+dx},{top+9.5+dz}],1)" for dx,dz in
         [(0,0),(-3,3),(3,3),(-3,-3),(3,-3)]],"#81878E")
    x = parts["X2"][0]
    # Estimated bracket lift for a centred fit in the original RF opening.
    hdmi_base = top + 4.35
    model.extend(sketch("HDMI_estimate",box(x-8,-1,x+8,15),hdmi_base,7.5,"#AAB5C0"))
    model.extend(sketch("HDMI_slot",box(x-7,-1.2,x+7,-1),hdmi_base+1,5.5,"#202B39"))
    y = parts["CN15"][1]
    model.extend(sketch("PCMCIA",box(22,y-29,40.711,y+29),top,6,"#273340"))
    for offset in (-29,27):
        model.extend(sketch("Guide"+str(offset),box(6,y+offset,22,y+offset+2),top,6,"#273340"))
    model.extend(sketch("Card_type_II",box(-10,y-27,22,y+27),bottom+3.1,5,"#D39E40"))
    # Extra thickness at the panel only, not a model of the mating connector.
    model.extend(sketch("Card_type_III_extra",box(-10,y-27,5,y+27),bottom+8.1,5.5,"#F1BE61"))
    model += ['view("home")','fit()']
    # Offset planes otherwise obscure the connectors in the editor.
    source = re.sub(r"s = sketch\((offset_plane\(.*?\))\) \{",
                    r"pl = \1\ns = sketch(pl) {", "\n".join(model))
    lines = []
    for line in source.splitlines():
        if line.startswith("s = sketch("):
            offset = line == "s = sketch(pl) {"
        lines.append(line)
        if line == "}" and offset:
            lines.append("hide(pl)")
    (out/"A600Reborn_IO.foremka").write_text("\n".join(lines)+"\n","utf8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("pcb",type=Path)
    parser.add_argument("ram",type=Path)
    args = parser.parse_args()
    build(args.pcb,args.ram,5)
