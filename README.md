# A600Reborn + PiStorm16 CM4 acrylic enclosure

[Polska wersja](CZYTAJTO.md)

Flat CNC-cut enclosure panels for an Amiga 600 motherboard compatible with the
[A600Reborn](https://github.com/istedman/A600Reborn) project, a PiStorm16/CM4
with active cooling, a bottom-mounted 1 MB Chip RAM expansion and a
FrameThrower 600. Video is exposed through a full-size HDMI ribbon adapter and
bracket installed in place of the RF modulator.

> **Disclaimer:** This is an experimental, unverified mechanical design. I
> accept no responsibility for damage to equipment, data loss, injury, or any
> other loss resulting from its manufacture, assembly, or use. You build and
> use it entirely at your own risk. Verify every dimension, clearance, wiring
> connection, and electrical polarity on your own hardware before power-up.

> **Status: mechanical prototype.** The motherboard outline and connector
> positions come from KiCad, but no manufacturing drawings are publicly
> available for the HDMI bracket, Ami64 Gotek assembly or the exact CM4 cooler.
> Before cutting the final acrylic, make a test I/O panel from 1 mm cardboard
> or HDF and verify the dimensions listed below.

## Repository contents

```text
.
├── dxf/                 production CNC files at 1:1 scale
├── generate_dxf.py      dependency-free parametric generator
├── visualize_assembly.py deterministic DXF/KiCad 3D projection
├── renders/             generated SVG and PNG assembly views
├── .gitignore
├── README.md            English documentation
└── CZYTAJTO.md          Polish documentation
```

The generated DXF files are intentionally committed so they can be sent to a
manufacturer without installing Python. After changing parameters, regenerate
them with:

```powershell
python generate_dxf.py
```

The technical views in `renders/` are generated deterministically from the DXF
and source PCB rather than by an image generator. Rebuild both views with:

```powershell
python visualize_assembly.py --pcb C:\path\to\Amiga600.kicad_pcb
```

The command rebuilds both views of the finger-joint enclosure.

![Front-right assembly preview](renders/assembly_front-right.png)

![Rear-left assembly preview](renders/assembly_rear-left.png)

> **AI disclosure:** The conceptual photorealistic image below was generated
> by AI from the supplied assembled A600 photo. It is visibly labelled in the
> image in line with the transparency principle described in the
> [European Commission's AI regulatory framework](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai).

![AI-generated conceptual photorealistic enclosure preview](renders/assembly_realistic.png)

The AI-generated image is illustrative only. It shows the requested bare Gotek
PCB on a carrier, with its USB and buttons at the right wall and the 0.96-inch
OLED/encoder at the front. Use the non-AI SVG/DXF technical views for dimensions
and manufacturing decisions.

Only geometry confirmed by the DXF/KiCad sources is shown. The PCB `Edge.Cuts`,
mounting-drill diameters and flat footprint bounds are read directly from the
KiCad file. No arbitrary component heights are assigned. PiStorm16/CM4 and
Gotek electronics are deliberately omitted because no public mechanical CAD
is available; the visualizer does not replace them with invented models.

## Production files

Choose the top and bottom from the same mounting directory. Choose the four
walls and the optional Gotek carrier from the shared directory.

| Directory | Contents | Files |
|---|---|---:|
| [`dxf/finger_only/`](dxf/finger_only/) | 329 × 206 mm top and bottom plates with finger joints | 6 |
| [`dxf/m3/`](dxf/m3/) | 345 × 222 mm top and bottom plates with tab slots and M3 standoff holes | 6 |
| [`dxf/common/`](dxf/common/) | Wall variants and the separate Gotek carrier | 9 |

![Exploded view of the enclosure showing panel prefixes 01 to 06](renders/panel-prefixes.svg)

**01** Bottom | **02** Top | **03** Rear | **04** Right side | **05** Left side | **06** Front

The numbers in the diagram match the `01`–`06` filename prefixes.
Left and right are given from the front of the enclosure.

Available parts:

- `01_bottom_*_3mm.dxf` — bottom plate, five motherboard mounting points and
  ventilation below the RAM expansion;
- `01_bottom_gotek_*_3mm.dxf` — compatible Gotek bottom; the carrier shares
  motherboard H1/MT6 standoff axes and needs no extra bottom holes;
- `02_top_*_3mm.dxf` — top plate with PiStorm16 intake and exhaust ventilation;
- `02_top_gotek_oled_rotary_*_3mm.dxf` — top with a 0.96-inch OLED window,
  rotary encoder and activity LED;
- `02_top_gotek_external_box_*_3mm.dxf` — top with two ribbon-cable passages for
  the Ami64 external display box;
- `02_top_gotek_carrier_above_cn11_*_3mm.dxf` — unpierced top for a Gotek
  mounted above CN11 on motherboard standoffs;
- `03_rear_io_3mm.dxf` — power, HDMI, composite, RGB, audio, serial, parallel
  and external floppy ports; every rear D-sub uses one continuous
  shell-and-screw-ear cutout;
- `04_right_io_3mm.dxf` — two DE-9 mouse/joystick ports, each using one
  continuous shell-and-screw-ear cutout to avoid fragile acrylic webs;
- `04_right_io_floppy_3mm.dxf` — alternative side panel with a generic floppy
  drive opening;
- `04_right_io_gotek_usb_3mm.dxf` — Gotek side panel with rear-positioned
  USB-A access and two 6.5 mm control-button openings;
- `05_left_pcmcia_3mm.dxf` — PCMCIA opening;
- `06_front_3mm.dxf` — ventilated front panel with two 3 mm LED openings;
- `06_front_gotek_oled_rotary_3mm.dxf` — front panel with the 0.96-inch OLED
  and rotary encoder;
- `06_front_gotek_gti_3mm.dxf` — prototype front panel for the Guition
  JC3248W535C touchscreen and [Gotek Touchscreen Interface](https://github.com/mesarim/Gotek-Touchscreen-interface).
  The panel has a vertical 7 × 13 mm pass-through aligned with the rear
  USB-C port and four Ø3.4 mm clearance holes. The 85.6 × 52.5 mm pattern
  and port position are estimated from a rear photo. Verify insert spacing,
  screw size and plug clearance against the actual unit before cutting.
- `gotek_carrier_3mm.dxf` — adjustable carrier for the bare Gotek PCB.

The files use ASCII AutoCAD R12 DXF, **millimetres**, and **1:1 scale**. Every
production file contains closed contours on the `CUT` layer only. Tool-radius
compensation is not included and must be applied on the correct side of each
contour in CAM.

All Ø3.4 mm M3 holes are **clearance holes**, not threads. The acrylic is not
thick enough to retain an M3 thread reliably. Use threaded metal/nylon
standoffs and washers. Never drive an M3 screw directly into acrylic and do
not countersink any panel.

## Dimensions and assembly

- M3 top/bottom envelope: 345 × 222 mm, including an 8 mm external rim;
- finger-only top/bottom envelope: 329 × 206 mm;
- wall footprint: 329 × 206 mm, located by tabs in the top/bottom slots;
- vertical panel height: 72 mm;
- top, bottom and side panels: 3 mm acrylic;
- all six enclosure panels: 3 mm acrylic;
- motherboard underside: 18 mm above the bottom plate, using nylon M3
  standoffs;
- top/bottom plates: four external M3 columns with 66 mm spacing length,
  positioned outside the walls and motherboard outline;
- H1–H3 mounting points: M3 screws installed without stressing the PCB;
- MT5–MT6 mounting points: M3 screws with insulating washers.

MT1–MT4 are intentionally unused. They are 3.75 × 1.50 mm slots on the PCB,
not M3 mounting holes. MT7 is not drilled through. H1–H3 and MT5–MT6 provide
five stable mounting points without modifying the motherboard.

Standard, current front-mounted OLED/encoder, and legacy top-ribbon variants
are provided. The Gotek carrier is `dxf/common/gotek_carrier_3mm.dxf`.

## Finger joints and M3 assembly

The production design is inspired by the
[BRAMBLE Pi case](https://www.tindie.com/products/Nick/bramble-pi-raspberry-pi-case/).
Adjacent walls use complementary rectangular fingers. In the `m3` version,
tabs along their upper and lower edges enter slots in the lid and base, and
four M3 columns clamp the assembly. In the `finger_only` version, complementary
fingers around the lid and base replace the slots and columns. All I/O openings
and the standard and two Gotek configurations are retained.

Every wall, including the rear panel, uses **3 mm** sheet. Fingers are roughly
16 mm wide and the generator gives each finger/recess pair 0.12 mm total
clearance (`SIMPLE_FINGER_CLEARANCE`). Treat this as a starting value: cut a
small fit sample from the production sheet and tune it for the actual kerf.
Sharp internal corners suit laser cutting; add dog-bones in CAM when routing.

Rear-panel orientation is stated from the user's position in front of the
Amiga: the power inlet is on the left (small X coordinate).

## Ami64 OLED + Rotary Gotek variant

The current arrangement uses panels `01`, `02_top_gotek_carrier_above_cn11`, `04_right_io_gotek_usb`, `06_front_gotek_oled_rotary`, and carrier `gotek_carrier`.
The Gotek carrier sits above floppy connector CN11 in the motherboard's rear
right area. Longer nylon standoffs share the motherboard H1 and MT6 mounting
axes, so neither the top nor bottom receives separate carrier holes. The
0.96-inch OLED and rotary encoder are installed in the right side of the front
panel.

The OLED window is 28 × 15 mm and the encoder-bushing hole is 7.5 mm. The
`04_right_io_gotek_usb` panel provides a 16.5 × 8.5 mm USB-A opening and two 6.5 mm button holes
on the right wall, between the rear and the DE-9 ports. The 120 × 95 mm carrier
is a separate laser-cut mounting element for the **bare, enclosure-less Gotek
PCB** shown in the [supplied product reference](https://www.simulant.uk/shop/image/cache/catalog/Product%20Images/RETRO/amiga/amiga1200-gotek-full-kit-750x750.jpg).
Install the Gotek component-side up on four nylon M3 standoffs, with USB and
both buttons toward the right wall. Its four horizontal slots allow X-axis
adjustment for different PCB revisions; the two carrier-to-motherboard holes
share the H1 and MT6 axes. The product photo has no dimensional scale and the
manufacturer does not publish a manufacturing drawing, so measure the actual
PCB hole pitch, connector centres, overall height, and standoff clearance
before CNC. Edit the `GOTEK_*` parameters in `generate_dxf.py` if needed.

The plates overhang every wall by 8 mm. The slots position the 329 × 206 mm
wall assembly centrally, while the four M3 columns sit outside the walls and
motherboard. Use pan or button-head screws with flat washers; do not
countersink or overtighten acrylic. Dry-fit the finger joints and check D-sub
plug clearance before final assembly.

## Mechanical BOM

This list covers the recommended `*_m3_3mm.dxf` plates: 345 × 222 mm
top/bottom plates, finger-jointed walls, four external columns, and the
motherboard 18 mm above the bottom plate. Omit the top-to-bottom hardware when
using the `finger_only` plates.

### Top-to-bottom connection

| Qty | Part | Requirements / notes |
|---:|---|---|
| 4 | M3 × 66 mm female–female threaded spacer | Aluminium or brass, body no wider than 6 mm. This is the clear distance between two 3 mm plates in the 72 mm enclosure. |
| 8 | M3 × 8 mm screw | Pan or button head; one above and one below each column. Do not use countersunk screws. |
| 8 | M3 flat washer | Plastic or metal, 7–8 mm outside diameter; always place one between each screw head and the acrylic. |
| 4 | Rubber foot, at least 4 mm high | Provides clearance for the lower screw heads and reduces vibration transfer. |

As an alternative to ready-made spacers, use four M3 threaded-rod sections,
four smooth 66 mm sleeves with at least 3.2 mm inside diameter, eight M3 cap
nuts, and eight M3 washers. Cut the rod only after a trial assembly; it must
not protrude into the enclosure.

### Motherboard mounting

| Qty | Part | Requirements / notes |
|---:|---|---|
| 5 | M3 × 18 mm female–female spacer | Nylon recommended; used at H1–H3 and MT5–MT6. |
| 10 | M3 × 6 mm screw | One below and one above every motherboard spacer. |
| 10 | M3 insulating washer | Nylon or fibre; mandatory at MT5 and MT6 and recommended at every mounting point. |

Do not buy self-tapping acrylic screws or countersunk screws. The 66 mm
dimension is measured between the inner faces of the plates; adding both 3 mm
plates gives the 72 mm overall height. If an exact 66 mm female–female spacer
is unavailable, use an M3 threaded rod inside a 66 mm smooth sleeve. Select
the Gotek carrier hardware only after measuring the actual PCB and its required
height above A600Reborn.

## HDMI and FrameThrower

The design assumes the Archi-TECH kit containing a full-size HDMI connector
PCB, flex cable, mini-HDMI connector and printed bracket fitted in place of the
RF modulator. The rear panel has a 16.0 × 7.5 mm aperture centred on the
A600Reborn X2/RF position. The bracket remains attached to the motherboard;
the thin rear panel acts only as a bezel.

FrameThrower 600 clips onto Denise and connects to the PiStorm through CSI, so
it does not require a separate enclosure opening.

## Checks required before machining

The motherboard and port geometry comes from the source
`Amiga600.kicad_pcb`. Mechanical drawings are not published for every floppy
drive, HDMI bracket, RAM expansion or Gotek revision. Make a trial rear panel
from 1 mm cardboard or HDF and verify:

1. Connector centre height — this design uses 26.6 mm from the lower panel
   edge.
2. The 16.0 × 7.5 mm HDMI aperture and its centre position.
3. At least 15 mm clearance below the motherboard for the RAM expansion.
4. Floppy slot position before using the `04_right_io_floppy` panel.
5. Gotek USB position and encoder-bushing diameter before using `02_top_gotek_oled_rotary`/`04_right_io_gotek_usb`.
6. Actual acrylic thickness with callipers before cutting the finger joints.

If measurements differ, edit `PCB_Z`, `IO_Z`, `SIMPLE_FINGER_CLEARANCE`, or the relevant
opening parameters in `generate_dxf.py`, then run `python generate_dxf.py`.

## Dimensional sources

- [A600Reborn](https://github.com/istedman/A600Reborn), KiCad PCB and connector
  footprints: maximum outline 316.992 × 194.056 mm;
- H1 `(311.912; 22.352)`, H2 `(5.080; 188.976)`, H3
  `(282.956; 150.622)`, MT5 `(158.496; 187.960)`, and MT6
  `(274.066; 96.393)` relative to the PCB origin;
- [PiStorm16 CM4](https://programatory.archi-tech.com.pl/pl/p/Pistorm16-RPi-CM4-Gotowy-do-pracy/359)
  — active cooling and ribbon-mounted HDMI;
- [HDMI bracket replacing RF](https://programatory.archi-tech.com.pl/pl/p/Mocowanie-portu-HDMI-w-miejscu-modulatora-Amiga-600/354);
- [FrameThrower 600](https://programatory.archi-tech.com.pl/pl/p/Framethrower-600-FT600-Pistorm/375)
  — Denise mounting and CSI connection;
- [Ami64 OLED + Rotary Gotek](https://www.ami64.com/product-page/internal-amiga-a600-gotek-with-oled-rotary)
  — internal floppy emulator and external 0.96-inch OLED/encoder unit.

## Manufacturing notes

- Apply cutter compensation toward the waste side; DXFs do not include tool
  compensation.
- Use a single-flute plastic-cutting bit for acrylic and leave the protective
  film attached while machining.
- PETG or polycarbonate is preferable to brittle PMMA for the 1 mm rear panel.
- Use nylon screws or insulating washers near the motherboard.
- Never connect a second power supply to the Raspberry Pi/PiStorm while the
  Amiga is also supplying power.
