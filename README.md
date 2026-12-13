# A600Reborn + PiStorm16 CM4 acrylic enclosure

[Polska wersja](CZYTAJTO.md)

<p align="center">
  <a href="https://www.youtube.com/watch?v=OgmVV87s8YA">
    <img src="https://i.ytimg.com/vi/OgmVV87s8YA/hqdefault.jpg" alt="Watch the video on YouTube" width="480"><br>
    <strong>▶ Watch on YouTube</strong>
  </a>
</p>

**Free for non-commercial use.** You may pay a workshop to cut parts for your own use. Commercial production and resale require prior written permission. [License terms](LICENSE) · [Polish translation](LICENSE_PL.md)

**[6 mm](assembly_6mm/README.md)** · **[12 mm assembly catalogue](assembly_12mm/README.md)** · **[18 mm assembly catalogue](assembly_18mm/README.md)** · 30 bilingual guides and 6 GTI comparisons per height.
For an internal Gotek with GTI, use the standard DE-9 side in the [6 mm finger_only](assembly_6mm/finger_only/plain-de9-gti.md), [6 mm M3](assembly_6mm/m3/plain-de9-gti.md), [12 mm finger_only](assembly_12mm/finger_only/plain-de9-gti.md), [12 mm M3](assembly_12mm/m3/plain-de9-gti.md), [18 mm finger_only](assembly_18mm/finger_only/plain-de9-gti.md) or [18 mm M3](assembly_18mm/m3/plain-de9-gti.md) set.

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

## License

The [A600 CrystalCase Non-Commercial Hardware License v1.0](LICENSE) covers the original enclosure design, DXFs, ForemkaCAD scripts and Python programs. You may modify and share them non-commercially with credit, a copy of the license and a dated description of changes. Share modifications under the same terms.

For a personal build, send the workshop the selected DXFs and a copy of [LICENSE](LICENSE). Section 4 allows paid fabrication for your order. Contact the author through this repository for commercial permission.

Original documentation and illustrations are available under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). Third-party materials retain their own terms, including the [OpenAmiga600RamExpansion design by SukkoPera](https://github.com/SukkoPera/OpenAmiga600RamExpansion#license) under CERN OHL v1.2.

## Repository contents

```text
.
├── dxf/                 production DXFs at 1:1 scale
│   ├── 6mm/common/     I/O walls for 6 mm spacers
│   ├── 12mm/common/     I/O walls for 12 mm spacers
│   ├── 18mm/common/     I/O walls for 18 mm spacers
│   ├── common/          shared fronts and Gotek carrier
│   ├── finger_only/     finger-jointed bases and lids
│   └── m3/              bases and lids with M3 post holes
├── assembly_6mm/       guides for 6 mm spacers
├── assembly_12mm/       guides for 12 mm spacers
├── assembly_18mm/       guides for 18 mm spacers
├── samples/             GTI template and RCA sample
├── scripts/
│   ├── generate_guides.py   guide and GTI template generator
│   ├── generate_dxf.py      dependency-free parametric generator
│   └── visualize_assembly.py deterministic DXF/KiCad 3D projection
├── renders/             shared panel diagram
│   ├── 6mm/            views for 6 mm spacers
│   ├── 12mm/            views for 12 mm spacers
│   └── 18mm/            views for 18 mm spacers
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

All three heights share panels 01, 02, 06 and Gotek carrier 07. Choose panels 03–05 for [6 mm](dxf/6mm/common/), [12 mm](dxf/12mm/common/) or [18 mm](dxf/18mm/common/) spacers. See [PCB mounting measurements](#pcb-mounting).

### ForemkaCAD assembly · finger_only + GTI

The ForemkaCAD views show all six panels without electronics. Both DE-9 ports share one opening on the right. The 18 mm version raises the I/O openings by 6 mm. In the rear view, power is on the right.

Run the script for your spacer height in an empty project to reproduce the assembly.

#### 6 mm spacers

[ForemkaCAD script](renders/6mm/finger_only_gti.foremka) · [Assembly drawing](assembly_6mm/views/finger_only-6mm-plain-de9-gti.svg) · [A3 I/O template](samples/io_6mm_a3.svg)

![Six enclosure views · GTI · 6 mm](renders/6mm/finger_only_gti_views.png)

<details>
<summary>GTI front, right side and rear I/O panel</summary>

![GTI front and shared DE-9 opening · 6 mm](renders/6mm/finger_only_gti_front.jpg)

![Rear I/O panel · 6 mm](renders/6mm/finger_only_gti_rear.jpg)

</details>

#### 12 mm spacers

[ForemkaCAD script](renders/12mm/finger_only_gti.foremka) · [Assembly drawing](assembly_12mm/views/finger_only-12mm-plain-de9-gti.svg) · [A3 I/O template](samples/io_12mm_a3.svg)

![Six enclosure views · GTI · 12 mm](renders/12mm/finger_only_gti_views.png)

<details>
<summary>GTI front, right side and rear I/O panel</summary>

![GTI front and shared DE-9 opening · 12 mm](renders/12mm/finger_only_gti_front.jpg)

![Rear I/O panel · 12 mm](renders/12mm/finger_only_gti_rear.jpg)

</details>

#### 18 mm spacers

[ForemkaCAD script](renders/18mm/finger_only_gti.foremka) · [Assembly drawing](assembly_18mm/views/finger_only-18mm-plain-de9-gti.svg) · [A3 I/O template](samples/io_18mm_a3.svg)

![Six enclosure views · GTI · 18 mm](renders/18mm/finger_only_gti_views.png)

<details>
<summary>GTI front, right side and rear I/O panel</summary>

![GTI front and shared DE-9 opening · 18 mm](renders/18mm/finger_only_gti_front.jpg)

![Rear I/O panel · 18 mm](renders/18mm/finger_only_gti_rear.jpg)

</details>

### M3 assembly with motherboard

Rebuild the two separate M3 projections from DXF and KiCad with:

```powershell
python -B scripts/visualize_assembly.py --pcb C:\path\to\Amiga600.kicad_pcb --standoff 6
python -B scripts/visualize_assembly.py --pcb C:\path\to\Amiga600.kicad_pcb --standoff 12
python -B scripts/visualize_assembly.py --pcb C:\path\to\Amiga600.kicad_pcb --standoff 18
```

[6 mm · M3 ↘](renders/6mm/assembly_front-right.svg) · [6 mm · M3 ↖](renders/6mm/assembly_rear-left.svg)

![12 mm front-right assembly preview](renders/12mm/assembly_front-right.svg)

![12 mm rear-left assembly preview](renders/12mm/assembly_rear-left.svg)

The 18 mm variant is raised by 6 mm and has its own wall port heights:
[front-right](renders/18mm/assembly_front-right.svg) ·
[rear-left](renders/18mm/assembly_rear-left.svg).

The M3 views show the GTI front and standard DE-9 side. The board outline,
mounting holes and component footprints come from KiCad. Carrier 07 is shown
at an illustrative height. Check the actual Gotek, PiStorm cooler and cables
under the lid before cutting.

For the **OLED and encoder front with side USB**, see the DXF layouts and
assembly instructions for [6 mm](assembly_6mm/m3/plain-usb-oled.md), [12 mm](assembly_12mm/m3/plain-usb-oled.md) or
[18 mm](assembly_18mm/m3/plain-usb-oled.md) spacers.

## Production files

Choose the top and bottom from the same mounting directory. Fronts and carrier 07 are in `dxf/common/`. GTI requires 07. With the USB side, cut 07 only to mount a bare Gotek board over CN11.

| Directory | Contents | Files |
|---|---|---:|
| [`dxf/finger_only/`](dxf/finger_only/) | 329 × 206 mm top and bottom plates with finger joints | 4 |
| [`dxf/m3/`](dxf/m3/) | 345 × 222 mm top and bottom plates with tab slots and M3 standoff holes | 4 |
| [`dxf/common/`](dxf/common/) | Shared fronts and Gotek carrier | 4 |
| [`dxf/6mm/common/`](dxf/6mm/common/) | 6 mm walls 03–05 | 4 |
| [`dxf/12mm/common/`](dxf/12mm/common/) | 12 mm walls 03–05 | 4 |
| [`dxf/18mm/common/`](dxf/18mm/common/) | 18 mm walls 03–05 | 4 |

![Exploded view of the enclosure showing panel prefixes 01 to 06](renders/panel-prefixes.svg)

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
- `04_right_io_3mm.dxf` — one 64 × 11 mm (6 mm → 64 × 12 mm) opening for both DE-9 ports.
- `04_right_io_gotek_usb_3mm.dxf` — Gotek side panel with rear-positioned
  USB-A access and two 6.5 mm control-button openings;
  their centres are 44 mm for 6 mm spacers, 50 mm above the lower edge in the 12 mm set and 56 mm in
  the 18 mm set; the XY positions remain model-specific estimates;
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

Both families use six 3 mm panels. The walls occupy a 329 × 206 mm footprint. Overall height is 72 mm.

| Family | Base and lid | Fastening |
|---|---|---|
| `finger_only` | 329 × 206 mm | Finger joints around the edges, no enclosure posts |
| `m3` | 345 × 222 mm | 8 mm rim, tab slots and four M3 × 66 mm posts |

Both families require five PCB spacers at H1–H3, MT5 and MT6. Match the wall set to the spacer length. Measure heights from the underside of the base.

<a id="io"></a>

### I/O opening heights

| Opening | Width × height (mm) | Centre at 6 mm | Centre at 12 mm | Centre at 18 mm |
|---|---:| ---: |---:|---:|
| Power | 19 × 19.5 | 22.45 | 28.45 | 34.45 |
| HDMI in RF position | 30 × 12 | 18.70 | 24.70 | 30.70 |
| Composite | Ø12.7 | 19.55 | 25.55 | 31.55 |
| RGB and external drive DB23 | 50 × 16.2 | 17.80 | 23.80 | 29.80 |
| Shared RCA audio opening | 25 × 12 | 19.90 | 25.90 | 31.90 |
| Serial and parallel DB25 | 53 × 16.2 | 17.80 | 23.80 | 29.80 |
| Shared DE-9 opening | 64 × 11 (6 mm → 64 × 12) | 18.20 | 23.70 | 29.70 |
| PCMCIA | 60 × 5.8 (6 mm → 60 × 6.8) | 15.10 | 20.60 | 26.60 |

Only the 6 mm set raises the upper edges of PCMCIA and the shared DE-9 opening by 1 mm. Lower edges remain at 11.7 and 12.2 mm respectively.

Centres are in mm from the lower panel edge. Opening heights and vertical positions follow the replica `A-600_Bot.STL`, assuming the PCB underside rests on MT5 and MT6 at Y = 5.3 mm. With 6 / 12 / 18 mm spacers the PCB underside is at 9 / 15 / 21 mm and clearance above the board is 58.4 / 52.4 / 46.4 mm. Verify this assumption on your board.

**A3 templates** for [6 mm](samples/io_6mm_a3.svg), [12 mm](samples/io_12mm_a3.svg) and [18 mm](samples/io_18mm_a3.svg) include panels 03, 04 without USB and 05. Print at 100% and check the 100 mm scale. Test both DE-9 plugs together and check plug insertion depth through 3 mm acrylic.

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
motherboard on 12 or 18 mm spacers above the base. Omit the top-to-bottom hardware when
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
| M3 × 6 mm | [assembly_6mm](assembly_6mm/README.md) | [dxf/6mm](dxf/6mm/common/) | 44 mm |
| M3 × 12 mm (DMM3WW12) | [assembly_12mm](assembly_12mm/README.md) | [dxf/12mm](dxf/12mm/common/) | 50 mm |
| M3 × 18 mm | [assembly_18mm](assembly_18mm/README.md) | [dxf/18mm](dxf/18mm/common/) | 56 mm |

For 6 mm try five M3 × 6 screws below and three or five M3 × 4 above with ten nylon washers. Engagement before washers totals 3 + 2.4 = 5.4 mm. Check both thread depths and the studs for 07. At H3 a Ø6 end leaves only 0.365 mm to the CN14 pad before solder. The following table covers 12 and 18 mm.

| Qty | Part | Requirements / notes |
|---:|---|---|
| 5 | M3 × 8 mm screw | From below the base, through the washer and into each spacer. |
| 3 / 5 | M3 × 6 mm screw | Use three with carrier 07, replacing the H1 and MT6 screws with risers. Use five without the carrier. |
| 10 | M3 nylon washer | Five under the screw heads below the base, five above the PCB under the screw or riser heads. Insulate MT5 and MT6. |

With carrier 07, replace the H1 and MT6 top screws with male–female risers. Keep the same riser length above the motherboard for the same Gotek assembly. Switching from 12 to 18 mm spacers raises both the motherboard and carrier by 6 mm. For the USB side panel, check the socket centre against the table. The carrier height in the M3 view is illustrative.

Do not buy self-tapping acrylic screws or countersunk screws. The 66 mm
dimension is measured between the inner faces of the plates; adding both 3 mm
plates gives the 72 mm overall height. If an exact 66 mm female–female spacer
is unavailable, use an M3 threaded rod inside a 66 mm smooth sleeve. Select
the Gotek carrier hardware only after measuring the actual PCB and its required
height above A600Reborn.

## OpenAmiga600RamExpansion · 1 MB Chip RAM

**Trial-fit 6 mm spacers.** Base 01 retains seven vents. At 7 mm insertion some pins overlap the acrylic by 0.44 mm and the estimated C8 body by 0.84 mm. Try five equal 1 mm shims under the spacers. This leaves 0.16 mm under C8 in the model. Check solder joints, flatness and screw length. Ports move up 1 mm relative to the 6 mm walls. Check PCMCIA and both DE-9 plugs. Never force RAM down with screws.

[01 · A3 1:1](samples/ram_6mm_a3.svg) · [Sordan 1 MB + RTC](https://sordan.ie/product/1660/amiga-600-1mb-memory-extra-chip-ram-extension--rtc-clock/) uses OpenAmiga. Listed dimensions of 89 × 48 × 10 mm differ from the 84.328 × 48.260 mm KiCad board outline. Measure Sordan and Archi-TECH undersides separately.

![OpenAmiga · 6 mm](renders/6mm/chip_ram_fit.svg)

![RAM board over the seven base vents and estimated 3.76 mm gap with 12 mm standoffs](renders/12mm/chip_ram_fit.svg)

![RAM board clearance estimate with 18 mm standoffs](renders/18mm/chip_ram_fit.svg)

Install the expansion on P9 with the
RAM chips facing the keyboard. The base vents are centred at X = 230.282 mm
in the wall frame, under the 84.328 × 48.260 mm card (add 8 mm for M3 plates).

For the [4UCON 10156 connector](https://github.com/SukkoPera/OpenAmiga600RamExpansion/blob/master/doc/10156.pdf),
the estimate assumes a centred slot in the 8.88 mm housing and two 1.6 mm
boards. The lower face of the RAM PCB sits about 6.76 mm above the inner
base (12 + 0.8 − 4.44 − 1.6). This gives an estimated 3.76 mm clearance with an
assumed 3 mm allowance for solder tails and underside components. Check the
actual projection if using another connector or taller parts.

With 18 mm spacers, the same nominal stack gives 9.76 mm estimated clearance
after that 3 mm allowance. This estimate uses the OpenAmiga 4UCON geometry;
measure the fitted Archi-TECH module before relying on it. The 18 mm spacers
also reduce the space above the A600 PCB by 6 mm.

## HDMI and FrameThrower

The design assumes the Archi-TECH kit containing a full-size HDMI connector
PCB, flex cable, mini-HDMI connector and printed bracket fitted in place of the
RF modulator. The rear panel has a 30 × 12 mm aperture with its horizontal centre at the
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
2. The 30 × 12 mm HDMI aperture and its centre position.
3. Measure from the motherboard underside to the lowest part of the fitted
   expansion. Subtract that measurement from the selected spacer length (12 or 18 mm) to get the free gap.
4. Cut the [45 × 25 mm RCA sample](samples/rca_pair_3mm.dxf) from the same 3 mm sheet with the production settings. Test both plugs in the shared opening. Check the narrow webs next to RGB on a panel 03 test cut (minimum 1.735 mm before cutting).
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
