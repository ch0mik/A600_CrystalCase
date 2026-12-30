# A600Reborn + PiStorm16 CM4 acrylic enclosure

[Polska wersja](CZYTAJTO.md)

<p align="center">
  <a href="https://www.youtube.com/watch?v=OgmVV87s8YA">
    <img src="https://i.ytimg.com/vi/OgmVV87s8YA/hqdefault.jpg" alt="Watch the video on YouTube" width="480"><br>
    <strong>▶ Watch on YouTube</strong>
  </a>
</p>

**Free for non-commercial use.** You may pay a workshop to cut parts for your own use. Commercial production and resale require prior written permission. [License terms](LICENSE) · [Polish translation](LICENSE_PL.md)

**[5 mm catalogue](assembly_5mm/README.md)** · 30 guides and 6 GTI comparisons.
Use the DE-9 side for GTI with an internal Gotek.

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

> **Status: mechanical prototype.** The enclosure has been trial-fitted with an
> A600 motherboard. Panel fit, connector alignment and lid closure were
> confirmed. The motherboard outline and connector positions come from KiCad,
> but no manufacturing drawings are publicly available for the HDMI bracket,
> Ami64 Gotek assembly or the exact CM4 cooler. Before cutting the final acrylic,
> make a test I/O panel from 1 mm cardboard or HDF and verify the dimensions
> listed below.

## License

The [A600 CrystalCase Non-Commercial Hardware License v1.0](LICENSE) covers the original enclosure design, DXFs, ForemkaCAD scripts and Python programs. You may modify and share them non-commercially with credit, a copy of the license and a dated description of changes. Share modifications under the same terms.

For a personal build, send the workshop the selected DXFs and a copy of [LICENSE](LICENSE). Section 4 allows paid fabrication for your order. Contact the author through this repository for commercial permission.

Original documentation and illustrations are available under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Third-party materials retain their own terms, including the [OpenAmiga600RamExpansion design by SukkoPera](https://github.com/SukkoPera/OpenAmiga600RamExpansion#license) under CERN OHL v1.2.

The two [USB Pistorm16 adapter STL files](stl/usb_pistorm16_adapter/) are by the CrystalCase author. The Amiga 600 lower case model `uploads_files_3116956_A-600_Bot.STL` is a third-party work used locally for dimensional reference. This repository does not distribute that model or its section drawing. The CrystalCase license does not cover it.

## Repository contents

```text
.
├── dxf/                 production DXFs at 1:1 scale
│   ├── 5mm/common/     I/O walls for 5 mm spacers
│   ├── common/          shared fronts and Gotek carrier
│   ├── finger_only/     finger-jointed bases and lids
│   └── m3/              bases and lids with M3 post holes
├── assembly_5mm/       guides for 5 mm spacers
├── samples/             GTI template and RCA sample
├── scripts/
│   ├── generate_guides.py   guide and GTI template generator
│   ├── generate_dxf.py      dependency-free parametric generator
│   └── visualize_assembly.py deterministic DXF/KiCad 3D projection
├── renders/             shared panel diagram
│   └── 5mm/            views for 5 mm spacers
├── .gitignore
├── LICENSE
├── LICENSE_PL.md
├── README.md            English documentation
└── CZYTAJTO.md          Polish documentation
```

You can send the supplied DXFs for cutting without installing Python.
After changing parameters, run these commands from the project root.

```powershell
python -B scripts/generate_dxf.py
python -B scripts/generate_guides.py
```


### ForemkaCAD assembly · finger_only + GTI

The panel script shows a closed case. The fit model includes electronics with the lid removed.

Run the script for your spacer height in an empty project to reproduce the assembly.

#### 5 mm spacers

[ForemkaCAD script](renders/5mm/finger_only_gti.foremka) · [Assembly drawing](assembly_5mm/views/finger_only-5mm-plain-de9-gti.svg) · [A3 I/O template](samples/io_5mm_a3.svg)

[ForemkaCAD · A600Reborn + 1 MB Chip RAM](renders/5mm/A600Reborn_1MB_5mm.fmk) · [I/O](renders/5mm/fit_rear.jpg) · [DE-9](renders/5mm/fit_de9.jpg) · [PCMCIA](renders/5mm/fit_pcmcia.jpg)

The [fit model](renders/5mm/A600Reborn_IO.foremka) uses estimated connector heights and faces. Foremka reports 1.06 mm clearance below both DE-9 shells and 1 mm above the Type III PCMCIA gauge. The modelled Ø8 mm RCA barrels have 0.63 mm clearance at both audio jacks and 0.80 mm at Composite. The CN8 power inlet has 1 mm clearance below its face and 0.47 mm between its housing and the panel. Check these against the A3 template before cutting.

To rebuild the fit model, use Python with Shapely 2 and both KiCad projects.

```powershell
python scripts/simulate_io.py C:\tmp\A600Reborn\A600_Svideo_Working\KiCAD\Amiga600.kicad_pcb C:\tmp\OpenAmiga600RamExpansion\OpenAmiga600RamExpansion.kicad_pcb
python scripts/validate_5mm.py
```

![A600Reborn + 1 MB](renders/5mm/fit_iso.jpg)

### M3 assembly with motherboard

Rebuild the two separate M3 projections from DXF and KiCad with:

```powershell
python -B scripts/visualize_assembly.py --pcb C:\path\to\Amiga600.kicad_pcb --standoff 5
```

[5 mm · M3 ↘](renders/5mm/assembly_front-right.svg) · [5 mm · M3 ↖](renders/5mm/assembly_rear-left.svg)

The M3 views show the GTI front and standard DE-9 side. The board outline,
mounting holes and component footprints come from KiCad. Carrier 07 is shown
at an illustrative height. Check the actual Gotek, PiStorm cooler and cables
under the lid before cutting.

For the **OLED and encoder front with side USB**, see the DXF layouts and
assembly instructions for [5 mm](assembly_5mm/m3/plain-usb-oled.md).

## Production files

Choose the top and bottom from the same mounting directory. Fronts and carrier 07 are in `dxf/common/`. GTI requires 07. With the USB side, cut 07 only to mount a bare Gotek board over CN11.

| Directory | Contents | Files |
|---|---|---:|
| [`dxf/finger_only/`](dxf/finger_only/) | 329 × 206 mm top and bottom plates with finger joints | 4 |
| [`dxf/m3/`](dxf/m3/) | 345 × 222 mm top and bottom plates with tab slots and M3 standoff holes | 4 |
| [`dxf/common/`](dxf/common/) | Shared fronts and Gotek carrier | 5 |
| [`dxf/5mm/common/`](dxf/5mm/common/) | 5 mm walls 03–05 | 4 |

![Exploded view of the enclosure showing panel prefixes 01 to 06](renders/panel-prefixes.svg)

[Open both assemblies in ForemkaCAD](renders/panel-prefixes.foremka) · Run the script in an empty project. Both variants use the vented lid, standard DE-9 side and vented LED front. To regenerate the SVG and CAD script from the DXFs, run `python -B scripts/generate_panel_prefixes.py`.

**01** Bottom | **02** Top | **03** Rear | **04** Right side | **05** Left side | **06** Front

The numbers in the diagram match the `01`–`06` filename prefixes.
Left and right are given from the front of the enclosure.

Available parts:

- `01_bottom_*_3mm.dxf` — bottom plate, five motherboard mounting points and
  ventilation below the RAM expansion;
- `02_top_*_3mm.dxf` — top plate with PiStorm16 intake and exhaust ventilation;
- `02_top_gotek_oled_rotary_*_3mm.dxf` — top with a 0.96-inch OLED window,
  rotary encoder and activity LED;
- `02_top_gotek_external_box_*_3mm.dxf` — top with two ribbon-cable passages for
  the Ami64 external display box;
- `03_rear_io_3mm.dxf` — power, HDMI, composite, RGB, audio, serial, parallel
  and external floppy ports; every rear D-sub uses one continuous
  shell-and-screw-ear cutout;
- `04_right_io_3mm.dxf` — one 64 × 13 mm opening for both DE-9 ports.
- `04_right_io_gotek_usb_3mm.dxf` — Gotek side panel with rear-positioned
  USB-A access and two 6.5 mm control-button openings;
  their centres are 43 mm above the lower edge. Positions along the side depend on the drive.
- `05_left_pcmcia_3mm.dxf` — PCMCIA and USB Pistorm16 adapter (V7).
- `06_front_3mm.dxf` — ventilated front panel with two 3 mm LED openings;
- [06_front_gotek_retro_joy_3mm.dxf](dxf/common/06_front_gotek_retro_joy_3mm.dxf) replaces panel 06 in either family. Place the flat bottom of `GOTEK INTERNAL (Retro Joy)` against the outside face with the cable opening at bottom right. Use the [1:1 A4 template](samples/gotek_retro_joy_a4.svg) to check the six Ø3.4 mm holes and the cable path through both parts. The panel opening measures 9.6 × 5.6 mm and the tray opening is narrower.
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

Both families use six 3 mm panels. The walls occupy a 329 × 206 mm footprint. Overall height is 72 mm.

| Family | Base and lid | Fastening |
|---|---|---|
| `finger_only` | 329 × 206 mm | Finger joints around the edges, no enclosure posts |
| `m3` | 345 × 222 mm | 8 mm rim, tab slots and four M3 × 66 mm posts |

Both families require five PCB spacers at H1–H3, MT5 and MT6. Match the wall set to the spacer length. Measure heights from the underside of the base.

<a id="io"></a>

### I/O opening heights

| Opening | Width × height (mm) | Centre at 5 mm |
|---|---:| ---: |
| Power | 18.2 × 20.6 | 20.90 |
| HDMI in RF position | 25 × 14 | 16.70 |
| Composite | 11.5 × 13.5 | 17.55 |
| RGB DB23 | 48.4 × 16.2 | 16.80 |
| External drive DB23 | 50 × 16.2 | 16.80 |
| Shared RCA audio opening | 24 × 14 | 17.90 |
| Serial and parallel DB25 | 53 × 16.2 | 16.80 |
| Shared DE-9 opening | 64 × 13 | 16.70 |
| PCMCIA | 64 × 13 | 16.10 |
| USB Pistorm16 adapter | 20 × 11 | 36.00 |
| V7 mounting holes | 2 × Ø3.4 on 40 mm centres | 36.00 |


Measure centres from the bottom of the case. The 3 mm base and 5 mm spacers put the PCB underside at 8 mm. A 1.6 mm PCB leaves 59.4 mm above it. Vertical positions are based on the replica `A-600_Bot.STL`.

The [Type III card](https://literature.rockwellautomation.com/idc/groups/literature/documents/in/1784-in029_-en-p.pdf#page=16) gauge measures 54 × 10.5 mm at panel 05. The model adds 5.5 mm above the Type II gauge at the panel, leaving 1.5 mm below and 1 mm above. Test your card in the A600 guides and connector before cutting.

### USB Pistorm16 adapter

Print one [base (STL)](stl/usb_pistorm16_adapter/USB_Pistrom16_Bottom.stl) and one [cover (STL)](stl/usb_pistorm16_adapter/USB_Pistorm16_Cap.stl) for version V7.

| Outside · panel 05 | Inside · V7 bracket |
|---|---|
| ![USB opening and two M3 screws behind the PCMCIA slot](renders/5mm/usb_pistorm16_adapter_outside.png) | ![V7 bracket with nuts in the mounting pockets](renders/5mm/usb_pistorm16_adapter_inside.png) |

Fit the orange bracket against the inside of panel 05 with its open side up. Seat two M3 nuts in the pockets and insert two M3×10 screws with washers from outside. The USB centre is 48.9125 mm from the rear edge, halfway to the PCMCIA slot. Both screw centres and the USB centre are 36 mm above the underside of the case. The views show the base without the lid or USB module. Fasteners are illustrative.

Print the [A3 template for panels 03–05](samples/io_5mm_a3.svg) at 100%. Check the 100 mm scale and both DE-9 plugs together.

Check the PiStorm cooler, CM4 and cables before closing the enclosure.

MT1–MT4 are intentionally unused. They are 3.75 × 1.50 mm slots on the PCB,
not M3 mounting holes. MT7 is not drilled through. H1–H3 and MT5–MT6 provide
five stable mounting points without modifying the motherboard.

### PCB mounting

Hole centres in millimetres come from A600Reborn’s `Amiga600.kicad_pcb`. The STL column shows the corresponding bosses in the replica `uploads_files_3116956_A-600_Bot.STL`.

| Point | STL X, Z (mm) | KiCad X, Y (mm) | finger_only (mm) | M3 (mm) |
|---|---|---|---|---|
| H1 | — | 311.912, 22.352 | 317.912, 28.352 | 325.912, 36.352 |
| H2 | — | 5.080, 188.976 | 11.080, 194.976 | 19.080, 202.976 |
| H3 | — | 282.956, 150.622 | 288.956, 156.622 | 296.956, 164.622 |
| MT5 | 177.5, 205.0 | 158.496, 187.960 | 164.496, 193.960 | 172.496, 201.960 |
| MT6 | 293.4, 113.7 | 274.066, 96.393 | 280.066, 102.393 | 288.066, 110.393 |

The base section at Y = 5.13 mm shows two Ø6 bosses with Ø2.2 bores. Their positions suggest MT5 and MT6. The centre distance is 147.542 mm in the replica and 147.448 mm in A600Reborn. With axes parallel and MT5 aligned, MT6 differs by 0.33 mm across and 0.267 mm towards the front. No matching H1–H3 bosses were identified. Both DXF bases match the five KiCad centres with a 6 mm offset on both axes for finger_only and 14 mm for M3.

### GTI fit check

For GTI use [carrier 07](dxf/common/gotek_carrier_3mm.dxf) and the DE-9 side. Print the [A4 GTI template](samples/gti_a4.svg) at 100% with page fitting disabled. Measure the 100 mm scale. The sheet shows the right end of front 06 and the entire carrier 07. Allow for the 3 mm acrylic thickness when checking plug fit.

**Confirm on the actual hardware.** Check the LCD mounting pattern and plug fit through panel 06. With the cable connected, measure the furthest point of the plug and cable from the left edge of the base (X) and the assembly height from the underside of the base (Z). Side clearance is `326 − X` for `finger_only` or `334 − X` for M3. Lid clearance is `69 − Z`. Both values in mm must be positive without compression. Repeat after changing spacers.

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

The current arrangement uses panels `01`, `02_top`, `04_right_io_gotek_usb`, `06_front_gotek_oled_rotary`, and carrier `gotek_carrier`.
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
before CNC. Edit the `GOTEK_*` parameters in `scripts/generate_dxf.py` if needed.

FlashFloppy supports most 34-pin SFR Goteks, but its model guide identifies
several PCB, case and MCU variants. The adjustable carrier is for a bare PCB,
not the factory case, and is not universal across revisions. Confirm the model
and measure its PCB, mounting holes, USB/button positions and total height
before use. The guide says to avoid UFA, DU26/TU26, FDD-UDD U144K and SFRA619;
CH32F103 models are unsupported. See
[FlashFloppy's Gotek model guide](https://github.com/keirf/FlashFloppy/wiki/Gotek-Models).

The plates overhang every wall by 8 mm. The slots position the 329 × 206 mm
wall assembly centrally, while the four M3 columns sit outside the walls and
motherboard. Use pan or button-head screws with flat washers; do not
countersink or overtighten acrylic. Dry-fit the finger joints and check D-sub
plug clearance before final assembly.

## Mechanical BOM

This list covers the recommended `*_m3_3mm.dxf` plates: 345 × 222 mm
top/bottom plates, finger-jointed walls, four external columns, and the
motherboard on 5 mm spacers above the base. Omit the top-to-bottom hardware when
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

Use five identical brass M3 female–female spacers at H1–H3, MT5 and MT6. Match the assembly instructions and walls 03–05 to the spacer length.

| PCB spacers | Assembly guides | Walls 03–05 | Gotek USB centre above base underside |
|---|---|---|---|
| M3 × 5 mm | [assembly_5mm](assembly_5mm/README.md) | [dxf/5mm](dxf/5mm/common/) | 43 mm |

Trial-fit screws with washers. Engagement before washers totals 2 + 2.4 = 4.4 mm. Check the studs for 07 and CN14 solder near H3.

| Qty | Part | Requirements / notes |
|---:|---|---|
| 5 | M3 × 5 mm screw | From below the base, through the washer and into each spacer. |
| 3 / 5 | M3 × 4 mm screw | Use three with carrier 07, replacing the H1 and MT6 screws with risers. Use five without the carrier. |
| 10 | M3 nylon washer | Five under the screw heads below the base, five above the PCB under the screw or riser heads. Insulate MT5 and MT6. |

With carrier 07, replace the H1 and MT6 top screws with male–female risers.

Do not buy self-tapping acrylic screws or countersunk screws. The 66 mm
dimension is measured between the inner faces of the plates; adding both 3 mm
plates gives the 72 mm overall height. If an exact 66 mm female–female spacer
is unavailable, use an M3 threaded rod inside a 66 mm smooth sleeve. Select
the Gotek carrier hardware only after measuring the actual PCB and its required
height above A600Reborn.

## OpenAmiga600RamExpansion · 1 MB Chip RAM

**The 5 mm trial fit with RAM on P9 succeeded without walls.** The I/O openings moved down 1 mm. Test the walls before cutting. At 7 mm insertion the OpenAmiga rev. 1 model predicts base overlap of 0.24 mm for the RAM PCB, 1.44 mm for pins and 1.84 mm for C8. Measure your module and do not force it down with screws.

[01 · A3 1:1](samples/ram_5mm_a3.svg) · [Sordan 1 MB + RTC](https://sordan.ie/product/1660/amiga-600-1mb-memory-extra-chip-ram-extension--rtc-clock/) uses OpenAmiga. Listed dimensions of 89 × 48 × 10 mm differ from the 84.328 × 48.260 mm KiCad board outline. Measure Sordan and Archi-TECH undersides separately.

![OpenAmiga · 5 mm](renders/5mm/chip_ram_fit.svg)

Install the expansion on P9 with the
RAM chips facing the keyboard. The base vents are centred at X = 230.282 mm
in the wall frame, under the 84.328 × 48.260 mm card (add 8 mm for M3 plates).

## HDMI and FrameThrower

The [1:1 rear panel template](samples/rear_io_a3.svg) shows the CrystalCase DXF and the HDMI fit detail. The HDMI opening extends 2 mm farther down with R6 corners and an unchanged upper edge. Panel 03 retains the horizontal KiCad centres. To keep 3 mm webs, Composite narrows from Ø12.7 to 11.5 mm wide, RGB from 50 to 48.4 mm and audio from 25 to 24 mm. Both RCA openings extend 2 mm farther down with their upper edges unchanged. Audio retains R6 corners and Composite has R5.75 ends. All Parallel corners use R3.

The model uses a horizontally centred 16 × 7.5 mm HDMI face. The adapter fits the original A600 case. A 4.35 mm lift above the PCB gives 4.25 mm of vertical clearance below the centre of the face and about 1.94 mm at the closest upper corner. This lift is an estimate. Check the plug housing too.

The design assumes the Archi-TECH kit containing a full-size HDMI connector
PCB, flex cable, mini-HDMI connector and printed bracket fitted in place of the
RF modulator. The rear panel has a 25 × 14 mm aperture with its horizontal centre at the
A600Reborn X2/RF position. The bracket remains attached to the motherboard;
the thin rear panel acts only as a bezel.

FrameThrower 600 clips onto Denise and connects to the PiStorm through CSI, so
it does not require a separate enclosure opening.

## Checks required before machining

The board outline and horizontal connector positions come from
`Amiga600.kicad_pcb`. Mechanical drawings are not published for every
HDMI bracket, RAM expansion or Gotek revision. Make a trial rear panel
from 1 mm cardboard or HDF and verify:

1. Check [opening heights](#io) with the A3 template.
2. The 25 × 14 mm HDMI aperture and its centre position.
3. Measure from the motherboard underside to the lowest part of the fitted
   expansion. Subtract that measurement from the selected spacer length (5 mm) to get the free gap.
4. Cut the [45 × 25 mm RCA sample](samples/rca_pair_3mm.dxf) from the same 3 mm sheet with the production settings. Test both plugs in the shared opening. Test the Composite plug and RGB screws on a panel 03 sample. The narrowest web (audio to Serial) measures 3.072 mm in the DXF. Without compensation, subtract one kerf width and measure the result after cutting.
5. For the USB side, check socket and button positions. For OLED, measure the encoder bushing. For GTI, check LCD mounting points and cable clearance with the lid closed.
6. Measure the sheet thickness with callipers and cut a trial finger joint.

Adjust `PORT_LIMITS`, `SIMPLE_FINGER_CLEARANCE` or the relevant
opening parameters in `scripts/generate_dxf.py`. Run `python -B scripts/generate_dxf.py` then `python -B scripts/generate_guides.py`. `port_window` calculates the height of each opening.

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
- Use nylon screws or insulating washers near the motherboard.
- Never connect a second power supply to the Raspberry Pi/PiStorm while the
  Amiga is also supplying power.
