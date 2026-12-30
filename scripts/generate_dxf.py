"""Generate CNC-ready R12 DXF panels for an A600Reborn plexiglass enclosure.

All coordinates and parameters are in millimetres.  The generated part files
contain only closed CUT contours; no dimensions, text, duplicated geometry or
tool-radius compensation is included.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import cos, pi, sin
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dxf"

# Enclosure envelope and assembly assumptions.
W = 329.0
D = 206.0
H = 72.0
M3_PLATE_OVERHANG = 8.0
M3_PLATE_W = W + 2 * M3_PLATE_OVERHANG
M3_PLATE_D = D + 2 * M3_PLATE_OVERHANG
M3_POST_EDGE = 4.5
PCB_X = 6.0
PCB_Y = 6.0
SIMPLE_SHEET_T = 3.0
PCB_STANDOFF = 5
PCB_Z = SIMPLE_SHEET_T + PCB_STANDOFF  # PCB underside from the lower wall edge
PCB_T = 1.6
STL_BOARD_Y = 5.3  # Assumed PCB underside at MT5/MT6 in A-600_Bot.STL
GOTEK_ABOVE_BASE = 38.0  # Offset from the underside of the motherboard plus base thickness


# Vertical limits of the replica openings, in STL Y coordinates.
PORT_LIMITS = {
    "power": (9.0, 28.5), "hdmi": (9.0, 21.0),  # RF slot in A-600_Bot.STL
    "composite": (9.5, 22.2), "audio": (10.2, 22.2),
    "rear_dsub": (6.0, 22.2), "de9": (8.5, 19.5),
}


def port_window(port, standoff):
    if port == "pcmcia":
        # 10.5 mm Type III gauge, 1.5 mm below and 1 mm above.
        return SIMPLE_SHEET_T + standoff + PCB_T + 6.5, 13.0
    low, high = PORT_LIMITS[port]
    if port == "power":
        low -= 1.1  # 1 mm below the CN8 inlet, keeping the STL top edge.
    if port == "de9":
        low -= 1.0
        high += 1.0
    if port == "composite":
        # Start with the former Ø11.5 cutout centred on the replica opening.
        mid = (low + high) / 2
        low, high = mid - 5.75, mid + 5.75
    if port in ("audio", "composite", "hdmi"):
        low -= 2.0  # Extend RCA and HDMI openings downward only.
    return SIMPLE_SHEET_T + standoff + (low + high) / 2 - STL_BOARD_Y, high - low


def aperture(port, center, width, radius=2.0):
    z, height = port_window(port, PCB_STANDOFF)
    return rounded_rect(center, z, width, height, radius)


GOTEK_CARRIER_X = 203.0
GOTEK_CARRIER_Y = 17.0
GOTEK_CARRIER_W = 120.0
GOTEK_CARRIER_D = 95.0
# Right-wall control centres for a bare SFR-series Gotek PCB mounted lengthwise
# on the carrier.  These are deliberately parameters: the supplied product
# photo has no scale and Gotek PCB revisions do not share manufacturing CAD.
GOTEK_USB_Y = 62.0
GOTEK_BUTTON_Y = (86.0, 98.0)
GOTEK_FACE_Z = GOTEK_ABOVE_BASE + PCB_STANDOFF
GTI_MOUNT_CENTER = (249.0, 36.0)
# Estimated from the rear photo relative to the 94.5 x 62 mm housing.
GTI_MOUNT_PITCH = (85.6, 52.5)
GTI_MOUNT_DIAMETER = 3.4
# Mirror the rear view for the panel as seen from outside the enclosure.
GTI_USB_OFFSET = (-34.5, 4.7)
GTI_USB_SIZE = (7.0, 13.0)  # Clearance for the vertical USB-C plug body.

# Bramble-style finger joints.  Each edge is divided into an odd number of
# roughly 16 mm sections so reversing an edge keeps the same phase.  The small
# allowance narrows every finger by 0.12 mm relative to the mating recess.
SIMPLE_FINGER_TARGET = 16.0
SIMPLE_FINGER_CLEARANCE = 0.12


@dataclass
class Entity:
    kind: str
    data: tuple
    layer: str = "CUT"


def poly(points, layer="CUT"):
    return Entity("POLY", tuple(points), layer)


def circle(x, y, diameter, layer="CUT"):
    return Entity("CIRCLE", (x, y, diameter / 2.0), layer)


def rounded_rect(cx, cy, width, height, radius=1.0, layer="CUT", steps=5):
    """Closed, counter-clockwise rounded rectangle as a segmented polyline."""
    r = min(radius, width / 2, height / 2)
    pts = []
    for ox, oy, a0 in (
        (cx + width / 2 - r, cy + height / 2 - r, 0),
        (cx - width / 2 + r, cy + height / 2 - r, 90),
        (cx - width / 2 + r, cy - height / 2 + r, 180),
        (cx + width / 2 - r, cy - height / 2 + r, 270),
    ):
        for i in range(steps + 1):
            a = (a0 + i * 90 / steps) * pi / 180
            pts.append((ox + r * cos(a), oy + r * sin(a)))
    return poly(pts, layer)


def horizontal_slot(cx, cy, length=12.0, diameter=3.4):
    return rounded_rect(cx, cy, length, diameter, diameter / 2.0)


def panel_outline(width, height):
    return rounded_rect(width / 2, height / 2, width, height, 3.0)


def finger_count(length):
    """Return an odd finger count close to SIMPLE_FINGER_TARGET."""
    count = max(3, round(length / SIMPLE_FINGER_TARGET))
    if count % 2 == 0:
        count += 1
    return count


def finger_transitions(length, count, recessed_first):
    """Transition positions with clearance assigned to the recessed side."""
    step = length / count
    positions = [0.0]
    for i in range(1, count):
        left_recessed = recessed_first if (i - 1) % 2 == 0 else not recessed_first
        # Move the boundary into the full-depth finger, widening its mating
        # recess by the requested total clearance.
        # Both mating contours move, so a quarter of the requested total at
        # each contour gives a finger/recess width difference of `clearance`.
        shift = SIMPLE_FINGER_CLEARANCE / 4
        positions.append(i * step + (shift if left_recessed else -shift))
    positions.append(length)
    return positions


def finger_edge(points, start, end, inward, recessed_first, corner_inset):
    """Append one axis-aligned, internally notched finger-joint edge."""
    x0, y0 = start
    x1, y1 = end
    length = abs(x1 - x0) + abs(y1 - y0)
    count = finger_count(length)
    breaks = finger_transitions(length, count, recessed_first)
    breaks[0] = corner_inset
    dx = (x1 - x0) / length
    dy = (y1 - y0) / length
    ix, iy = inward
    for i in range(count):
        recessed = recessed_first if i % 2 == 0 else not recessed_first
        offset = SIMPLE_SHEET_T if recessed else 0.0
        sx = x0 + dx * breaks[i] + ix * offset
        sy = y0 + dy * breaks[i] + iy * offset
        points.append((sx, sy))
        if i < count - 1:
            ex = x0 + dx * breaks[i + 1] + ix * offset
            ey = y0 + dy * breaks[i + 1] + iy * offset
            points.append((ex, ey))


def finger_panel_outline(width, height, horizontal_recessed, vertical_recessed):
    """Closed Bramble-style outline with complementary fingers on all edges."""
    # Each edge ends at the next edge's first point.  Inset that corner
    # along the edge when its neighbour is recessed, keeping the finger pitch.
    points = []
    horizontal_inset = SIMPLE_SHEET_T if horizontal_recessed else 0.0
    vertical_inset = SIMPLE_SHEET_T if vertical_recessed else 0.0
    finger_edge(points, (0.0, 0.0), (width, 0.0), (0.0, 1.0),
                horizontal_recessed, vertical_inset)
    finger_edge(points, (width, 0.0), (width, height), (-1.0, 0.0),
                vertical_recessed, horizontal_inset)
    finger_edge(points, (width, height), (0.0, height), (0.0, -1.0),
                horizontal_recessed, vertical_inset)
    finger_edge(points, (0.0, height), (0.0, 0.0), (1.0, 0.0),
                vertical_recessed, horizontal_inset)
    return poly(points)


def corner_holes(width, height, edge=7.0, diameter=3.4):
    return [
        circle(edge, edge, diameter),
        circle(width - edge, edge, diameter),
        circle(width - edge, height - edge, diameter),
        circle(edge, height - edge, diameter),
    ]


def translate_entity(entity, dx, dy):
    if entity.kind == "CIRCLE":
        x, y, radius = entity.data
        return Entity("CIRCLE", (x + dx, y + dy, radius), entity.layer)
    return Entity("POLY", tuple((x + dx, y + dy) for x, y in entity.data),
                  entity.layer)


def wall_tab_slots(length, horizontal, fixed):
    """Slots for wall tabs; recessed end segments keep corners unbroken."""
    breaks = finger_transitions(length, finger_count(length), True)
    half_width = (SIMPLE_SHEET_T + SIMPLE_FINGER_CLEARANCE) / 2
    low, high = fixed - half_width, fixed + half_width
    slots = []
    for i in range(1, len(breaks) - 1, 2):
        start = M3_PLATE_OVERHANG + breaks[i] - SIMPLE_FINGER_CLEARANCE / 2
        end = M3_PLATE_OVERHANG + breaks[i + 1] + SIMPLE_FINGER_CLEARANCE / 2
        # Square tab corners need square slots. Add router relief in CAM.
        x0, x1, y0, y1 = (start, end, low, high) if horizontal else (low, high, start, end)
        slots.append(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]))
    return slots


def m3_joinery_plate(base_entities):
    """Add wall-tab slots and external M3 columns clear of the motherboard."""
    shifted = [translate_entity(entity, M3_PLATE_OVERHANG,
                                M3_PLATE_OVERHANG)
               for entity in base_entities[5:]]
    # W and D span the outside faces. Slots follow the wall centrelines.
    rear_y = left_x = M3_PLATE_OVERHANG + SIMPLE_SHEET_T / 2
    front_y = M3_PLATE_D - rear_y
    right_x = M3_PLATE_W - left_x
    return [
        panel_outline(M3_PLATE_W, M3_PLATE_D),
        *corner_holes(M3_PLATE_W, M3_PLATE_D,
                      edge=M3_POST_EDGE, diameter=3.4),
        *wall_tab_slots(W, True, rear_y),
        *wall_tab_slots(W, True, front_y),
        *wall_tab_slots(D, False, left_x),
        *wall_tab_slots(D, False, right_x),
        *shifted,
    ]


def write_dxf(path: Path, entities: list[Entity]):
    def pair(code, value):
        lines.extend((str(code), str(value)))

    lines = []
    pair(0, "SECTION")
    pair(2, "HEADER")
    pair(9, "$ACADVER")
    pair(1, "AC1009")
    pair(9, "$MEASUREMENT")
    pair(70, 1)
    pair(0, "ENDSEC")
    pair(0, "SECTION")
    pair(2, "ENTITIES")
    for e in entities:
        if e.kind == "CIRCLE":
            x, y, r = e.data
            pair(0, "CIRCLE")
            pair(8, e.layer)
            pair(10, f"{x:.4f}")
            pair(20, f"{y:.4f}")
            pair(30, 0)
            pair(40, f"{r:.4f}")
        elif e.kind == "POLY":
            # Rounded profiles can repeat a vertex after four-place DXF
            # rounding, producing a zero-length edge that some CAM tools reject.
            clean = []
            for x, y in e.data:
                point = (round(x, 4), round(y, 4))
                if not clean or point != clean[-1]:
                    clean.append(point)
            if len(clean) > 1 and clean[0] == clean[-1]:
                clean.pop()
            pair(0, "POLYLINE")
            pair(8, e.layer)
            pair(66, 1)
            pair(70, 1)
            for x, y in clean:
                pair(0, "VERTEX")
                pair(8, e.layer)
                pair(10, f"{x:.4f}")
                pair(20, f"{y:.4f}")
                pair(30, 0)
            pair(0, "SEQEND")
            pair(8, e.layer)
    pair(0, "ENDSEC")
    pair(0, "EOF")
    path.write_text("\n".join(lines) + "\n", encoding="ascii")


def bottom(m3_columns=True):
    e = [panel_outline(W, D), *corner_holes(W, D)]
    # A600Reborn mounting coordinates taken directly from Amiga600.kicad_pcb.
    # H1, H2, H3 are 3.2 mm NPTH; MT5 and MT6 are 3.5 mm plated holes.
    for x, y, dia in (
        (311.912, 22.352, 3.4),
        (5.080, 188.976, 3.4),
        (282.956, 150.622, 3.4),
        (158.496, 187.960, 3.8),
        (274.066, 96.393, 3.8),
    ):
        e.append(circle(PCB_X + x, PCB_Y + y, dia))
    # Align CONN1 pin 1 with P9 pad 1. The RAM board is asymmetric about P9.
    ram_center_x = PCB_X + 185.928 - 118.110 + (114.300 + 198.628) / 2
    for y in range(128, 181, 8):
        e.append(rounded_rect(ram_center_x, float(y), 104.0, 3.0, 1.5))
    # The Gotek carrier shares the H1/MT6 motherboard standoff axes, so the
    # bottom plate needs no separate Gotek mounting holes.
    if m3_columns:
        return m3_joinery_plate(e)
    return [finger_panel_outline(W, D, False, False), *e[5:]]


def top(gotek_controls=False, gotek_external_box=False, m3_columns=True):
    e = [panel_outline(W, D), *corner_holes(W, D)]
    # Broad intake field above the PiStorm16 CM4 30 mm active cooler.  Its
    # coverage deliberately exceeds the photographed heatsink envelope.
    for y in range(40, 93, 7):
        e.append(rounded_rect(86.0, float(y), 62.0, 3.0, 1.5))
    # Passive exhaust over the right/front half prevents recirculation.  In
    # the integrated Gotek variant it is moved inward to clear the controls.
    exhaust_x = 176.0 if gotek_controls else 254.0
    exhaust_w = 70.0 if gotek_controls else 84.0
    # Reserve the last row for the two ribbon passages on the external lid.
    last_vent_y = 169 if gotek_external_box else 177
    for y in range(121, last_vent_y + 1, 8):
        e.append(rounded_rect(exhaust_x, float(y), exhaust_w, 3.0, 1.5))
    if gotek_controls:
        # 0.96-inch 128x64 OLED: generous viewing window for common modules.
        # EC11-style encoder bushing is retained by its own panel nut.
        e.append(rounded_rect(237.0, 176.0, 28.0, 15.0, 1.0))
        e.append(circle(278.0, 176.0, 7.5))
        # Optional activity LED beside the controls.
        e.append(circle(298.0, 176.0, 3.2))
    if gotek_external_box:
        # Ami64-style arrangement: the display/encoder stay in the supplied
        # external box and two flat cables pass through the top panel.
        e.append(rounded_rect(247.0, 178.0, 32.0, 2.2, 1.1))
        e.append(rounded_rect(286.0, 178.0, 14.0, 2.2, 1.1))
    if m3_columns:
        return m3_joinery_plate(e)
    return [finger_panel_outline(W, D, False, False), *e[5:]]


def audio_pair(x, z):
    # One slot centred between RCA jacks on a 12.7 mm pitch.
    _, height = port_window("audio", PCB_STANDOFF)
    return [rounded_rect(x + 6.35, z, 24.0, height, 6.0, steps=9)]


def check_rear_webs(openings):
    """Conservative horizontal clearance for the single row of rear ports."""
    previous = None
    for opening in openings:
        if opening.kind == "CIRCLE":
            x, _, r = opening.data
            left, right = x - r, x + r
        else:
            xs = [x for x, _ in opening.data]
            left, right = min(xs), max(xs)
        if previous is not None and left - previous < SIMPLE_SHEET_T - 1e-6:
            raise ValueError(f"Rear web at X={previous:.3f} is only {left-previous:.3f} mm")
        previous = right


def rear():
    e = [panel_outline(W, H), *corner_holes(W, H, edge=7.0, diameter=3.4)]
    # Horizontal centres from A600Reborn footprints, vertical limits from STL.
    # Rear section at STL Z=13.31. HDMI retains the original upper R6 corners.
    # Composite, RGB and audio are narrower to keep 3 mm webs in PMMA.
    e.append(aperture("power", PCB_X + 11.510, 18.2))
    z, h = port_window("hdmi", PCB_STANDOFF)
    e.append(rounded_rect(PCB_X + 39.878, z, 25.0, h, 6.0, steps=9))
    z, h = port_window("composite", PCB_STANDOFF)
    e.append(rounded_rect(PCB_X + 63.694, z, 11.5, h, 5.75, steps=24))
    # DB23 screw envelope: 44.33 mm pitch + 3.6 mm diameter.
    e.append(aperture("rear_dsub", PCB_X + 96.779, 48.4, 3.0))
    e.extend(audio_pair(PCB_X + 129.734, port_window("audio", PCB_STANDOFF)[0]))
    e.append(aperture("rear_dsub", PCB_X + 177.656, 53.0, 3.0))
    e.append(aperture("rear_dsub", PCB_X + 234.586, 53.0, 3.0))
    e.append(aperture("rear_dsub", PCB_X + 289.809, 50.0, 3.0))
    check_rear_webs(e[5:])
    return e


def right():
    e = [panel_outline(D, H), *corner_holes(D, H, edge=7.0, diameter=3.4)]
    # CN2/CN1 share a window spanning both 30.8 mm footprints and outer screws.
    center = PCB_Y + (112.014 + 144.018) / 2 - 5.54
    e.append(aperture("de9", center, 64.0, 1.0))
    return e


def right_gotek():
    e = right()
    # Access aligned with the narrow end of the bare Gotek PCB.  USB and both
    # on-board pushbuttons remain on the right wall and clear the DE-9 ports.
    e.append(rounded_rect(GOTEK_USB_Y, GOTEK_FACE_Z,
                          16.5, 8.5, 1.0))
    for y in GOTEK_BUTTON_Y:
        e.append(circle(y, GOTEK_FACE_Z, 6.5))
    return e


def gotek_carrier():
    """Adjustable carrier for a bare Gotek PCB above motherboard CN11."""
    e = [panel_outline(GOTEK_CARRIER_W, GOTEK_CARRIER_D)]
    # Stack this carrier on longer nylon standoffs above H1 and MT6.  Global
    # coordinates include the motherboard's 6 mm enclosure offset.
    for x, y in ((PCB_X + 311.912, PCB_Y + 22.352),
                 (PCB_X + 274.066, PCB_Y + 96.393)):
        e.append(circle(x - GOTEK_CARRIER_X, y - GOTEK_CARRIER_Y, 3.4))
    # Four adjustable fixing slots fit the long bare PCB shown in the supplied
    # reference while allowing for revision-to-revision hole-pitch variation.
    # Install the PCB on four nylon M3 standoffs with its USB/buttons toward
    # the enclosure's right wall; do not clamp the PCB directly to acrylic.
    for x in (20.0, 100.0):
        for y in (14.0, 81.0):
            e.append(horizontal_slot(x, y, 14.0, 3.4))
    # Cable-tie anchors for strain relief of the floppy and power leads.
    e.append(rounded_rect(60.0, 8.0, 12.0, 3.0, 1.5))
    e.append(rounded_rect(60.0, 87.0, 12.0, 3.0, 1.5))
    return e


def joined_rear():
    # Keep the production convention explicit: viewed from the front of the
    # Amiga, the power inlet is at the left end of the rear panel (small X).
    base = rear()
    return [finger_panel_outline(W, H, True, True), *base[5:]]


def joined_front(gotek_controls=False):
    base = front(gotek_controls)
    return [finger_panel_outline(W, H, True, True), *base[5:]]


# GOTEK INTERNAL (Retro Joy), viewed into the tray.
# Local coordinates from STL minimum (163.361, 45.7724), before rotation.
RJ_ORIGIN = (198.0, 8.75)
RJ_SIZE = (94.5, 54.5)
RJ_HOLES = ((5.25, 36.25), (5.25, 49.25), (23.25, 5.25),
            (23.25, 49.25), (89.25, 5.25), (89.25, 49.25))


def rj_point(u, v):
    # Rotate 180 degrees on the outside of panel 06, cable at the bottom.
    return RJ_ORIGIN[0] + RJ_SIZE[0] - u, RJ_ORIGIN[1] + RJ_SIZE[1] - v


def joined_front_rj():
    return [
        finger_panel_outline(W, H, True, True),
        *front_vents(190),
        *(circle(*rj_point(u, v), 3.4) for u, v in RJ_HOLES),
        # Clear the 9.04 x 5.04 mm opening at the mating face.
        rounded_rect(*rj_point(13.52, 50.51), 9.6, 5.6, 1.0),
    ]


def joined_front_gti():
    cx, cy = GTI_MOUNT_CENTER
    half_width, half_height = (pitch / 2 for pitch in GTI_MOUNT_PITCH)
    return [
        finger_panel_outline(W, H, True, True),
        rounded_rect(cx + GTI_USB_OFFSET[0], cy + GTI_USB_OFFSET[1],
                     *GTI_USB_SIZE, radius=1.0),
        *(circle(x, y, GTI_MOUNT_DIAMETER)
          for x in (cx - half_width, cx + half_width)
          for y in (cy - half_height, cy + half_height)),
    ]


def joined_side(side, gotek=False):
    if side == "left":
        base = left()
    elif side == "right":
        base = right_gotek() if gotek else right()
    else:
        raise ValueError(side)
    # Vertical phase is complementary to front/rear corner fingers.
    return [finger_panel_outline(D, H, True, False), *base[5:]]


def left():
    e = [panel_outline(D, H), *corner_holes(D, H, edge=7.0, diameter=3.4)]
    # CN15 rotates 270 degrees: local +X maps to increasing KiCad Y.
    center_y = PCB_Y + 102.870 + (-8.045 + 49.955) / 2
    slot_width = 64.0
    e.append(aperture("pcmcia", center_y, slot_width, 1.0))
    # Halfway between the rear edge (0) and the near end of the card slot.
    usb_y = (center_y - slot_width / 2) / 2
    # USB_Pistrom16_Bottom, mating face Y=0. USB and M3 nut pockets share Z=8.85.
    usb_z = 36.0
    e.append(rounded_rect(usb_y, usb_z, 20, 11, 1.5))
    e.extend(circle(usb_y + dx, usb_z, 3.4) for dx in (-20, 20))
    return e


def front_vents(end):
    return [rounded_rect(float(x), 22.0, 8.0, 3.0, 1.5)
            for x in range(54, end, 16)]


def front_leds():
    return circle(299.0, 22.0, 3.2), circle(310.0, 22.0, 3.2)


def front(gotek_controls=False):
    vent_end = 215 if gotek_controls else 276
    e = [panel_outline(W, H), *corner_holes(W, H, edge=7.0, diameter=3.4),
         *front_vents(vent_end)]
    if gotek_controls:
        e.append(rounded_rect(242.0, 42.0, 28.0, 15.0, 1.0))
        e.append(circle(276.0, 42.0, 7.5))
    # Optional power / floppy activity LED apertures.
    e.extend(front_leds())
    return e


def main():
    parts = {
        "m3/01_bottom_m3_3mm.dxf": bottom(True),
        "finger_only/01_bottom_finger_only_3mm.dxf":
            bottom(False),
        "m3/02_top_m3_3mm.dxf": top(m3_columns=True),
        "finger_only/02_top_finger_only_3mm.dxf": top(m3_columns=False),
        "m3/02_top_gotek_oled_rotary_m3_3mm.dxf":
            top(gotek_controls=True, m3_columns=True),
        "finger_only/02_top_gotek_oled_rotary_finger_only_3mm.dxf":
            top(gotek_controls=True, m3_columns=False),
        "m3/02_top_gotek_external_box_m3_3mm.dxf":
            top(gotek_external_box=True, m3_columns=True),
        "finger_only/02_top_gotek_external_box_finger_only_3mm.dxf":
            top(gotek_external_box=True, m3_columns=False),
        "common/03_rear_io_3mm.dxf": joined_rear(),
        "common/04_right_io_3mm.dxf": joined_side("right", False),
        "common/04_right_io_gotek_usb_3mm.dxf": joined_side("right", True),
        "common/05_left_pcmcia_3mm.dxf": joined_side("left"),
        "common/06_front_3mm.dxf": joined_front(),
        "common/06_front_gotek_retro_joy_3mm.dxf": joined_front_rj(),
        "common/06_front_gotek_oled_rotary_3mm.dxf": joined_front(gotek_controls=True),
        "common/06_front_gotek_gti_3mm.dxf": joined_front_gti(),
        "common/gotek_carrier_3mm.dxf": gotek_carrier(),
    }
    for name, entities in parts.items():
        if name.startswith(("common/03_", "common/04_", "common/05_")):
            name = f"{PCB_STANDOFF}mm/{name}"
        path = OUT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        write_dxf(path, entities)
        print(f"{name}: {len(entities)} closed contours")

    sample = ROOT / "samples" / "rca_pair_3mm.dxf"
    sample.parent.mkdir(exist_ok=True)
    write_dxf(sample, [panel_outline(45, 25), *audio_pair(16.15, 12.5)])


if __name__ == "__main__":
    main()
