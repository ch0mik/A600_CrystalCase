"""Build the assembly catalogue and its SVG drawings from the production DXFs."""

from html import escape
from pathlib import Path

import generate_dxf as panels
from visualize_assembly import contour_points, parse_dxf


ROOT = Path(__file__).resolve().parents[1]
STANDOFFS = (panels.PCB_STANDOFF,)
OUT = ROOT / "assembly_5mm"
COLORS = ("#b1c9df", "#c3e6ee", "#89b2cd", "#67b8b2", "#98c8bd", "#f7c37a", "#dfb3cc")


def profile(number, path, *, template=False):
    """Keep cutouts transparent, including the M3 slots and circular holes."""
    rings = []
    for contour in parse_dxf(ROOT / "dxf" / path):
        if template and contour[0] == "circle":
            x, y, r = contour[1]
            rings.append(f"M{x-r:.4f},{y}a{r},{r} 0 1 0 {2*r},0a{r},{r} 0 1 0 {-2*r},0Z")
            continue
        if template:
            rings.append("M" + " ".join(f"{x},{y}" for x, y in contour[1]) + "Z")
            continue
        points = " ".join(f"{x:g},{y:g}" for x, y in contour_points(contour))
        rings.append(f"M{points}Z")
    if template:
        return f'<path fill="none" stroke="#142d42" stroke-width=".2" d="{"".join(rings)}"/>'
    return (f'<path id="p{number}" fill="{COLORS[number - 1]}" '
            f'fill-rule="evenodd" stroke="#1b4358" stroke-width=".75" '
            f'd="{"".join(rings)}"/>')


def io_template(standoff):
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 420 297">',
        '<g font-family="Arial, sans-serif" fill="#142d42" font-size="4">',
        f'<text x="15" y="16" font-size="6" font-weight="bold">A600   /   I/O   ·   {standoff} mm   ·   A3   1:1</text>',
        '<text x="15" y="24">Drukuj w skali 100% bez dopasowania.   /   Print at 100% without page fitting.</text>',
        '<path d="M285 18h100 M285 15v6 M385 15v6" stroke="#142d42" stroke-width=".2"/>',
        '<text x="335" y="15" text-anchor="middle">100 mm</text>',
    ]
    for n, name, label in [
        (3, "rear_io", "Tył od wewnątrz / Rear from inside"),
        (4, "right_io", "Prawy / Right · DE-9 × 2"),
        (5, "left_pcmcia", "Lewy / Left · PCMCIA + USB Pistorm16 adapter"),
    ]:
        bottom = 110 + 86 * (n - 3)
        shape = profile(n, f"{standoff}mm/common/0{n}_{name}_3mm.dxf", template=True)
        lines.append(f'<text x="15" y="{bottom-75}">0{n}   /   {label}</text>')
        if n != 3:
            lines.append(f'<text x="15" y="{bottom+6}">↑ Tył / Rear</text>')
        lines.append(f'<g transform="translate(15 {bottom}) scale(1 -1)">{shape}</g>')
    write(ROOT / f"samples/io_{standoff}mm_a3.svg", lines + ['</g></svg>', ''])


def rj_template():
    front = profile(6, "common/06_front_gotek_retro_joy_3mm.dxf", template=True)
    x, z = panels.RJ_ORIGIN
    w, h = panels.RJ_SIZE
    u, v = panels.rj_point(13.52, 50.51)
    write(ROOT / "samples/gotek_retro_joy_a4.svg", [
        '<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">',
        '<rect width="210" height="297" fill="white"/>',
        '<g font-family="Arial,sans-serif" fill="#142d42" font-size="4">',
        '<text x="15" y="24" font-size="7" font-weight="bold">06   /   GOTEK INTERNAL   ·   Retro Joy</text>',
        '<text x="15" y="35">Prawy koniec frontu od zewnątrz   /   Right end of front, outside view</text>',
        '<clipPath id="crop"><rect x="15" y="49" width="181" height="76"/></clipPath>',
        '<g clip-path="url(#crop)"><g transform="translate(-134 123) scale(1 -1)">',
        front,
        f'<rect x="{x}" y="{z}" width="{w}" height="{h}" fill="none" stroke="#b54a12" stroke-dasharray="2 1" stroke-width=".35"/>',
        '</g></g>',
        f'<path d="M{u-134} {123-v+4}V136H60" fill="none" stroke="#142d42" stroke-width=".3"/>',
        '<text x="15" y="137">Przewód / Cable</text>',
        '<text x="15" y="155" fill="#b54a12">Obrys podstawki / Tray outline   ·   94.5 × 54.5 mm</text>',
        '<text x="15" y="166">6 × Ø3.4 mm   ·   Przepust / Cable opening   9.6 × 5.6 mm</text>',
        '<text x="15" y="193">Przyłóż płaski spód do szablonu. Przepust na dole po prawej.</text>',
        '<text x="15" y="201">Place the flat base on the template with the cable opening at bottom right.</text>',
        '<path d="M55 246H155 M55 243v6 M155 243v6" stroke="#142d42" stroke-width=".25"/>',
        '<text x="105" y="256" text-anchor="middle">100 mm   ·   A4   ·   1:1   ·   100%</text></g></svg>'])


def gti_template():
    """A4 in physical millimetres. Crop the front, keep the carrier full size."""
    front = profile(6, f"common/{FRONTS['gti']}_3mm.dxf", template=True)
    carrier = profile(7, "common/gotek_carrier_3mm.dxf", template=True)
    left = 185 - panels.W
    wall = 45 + panels.W - panels.SIMPLE_SHEET_T - panels.GOTEK_CARRIER_X
    write(ROOT / "samples/gti_a4.svg", [
        '<svg xmlns="http://www.w3.org/2000/svg" width="210mm" height="297mm" viewBox="0 0 210 297">',
        '<title>A600 · GTI · A4 · 1:1</title>',
        '<defs><clipPath id="crop"><rect x="25" y="42" width="161" height="74"/></clipPath></defs>',
        '<g font-family="Arial, sans-serif" fill="#142d42" font-size="3.5">',
        '<text x="15" y="17" font-size="6" font-weight="bold">A600   /   GTI     ·     A4   1:1</text>',
        '<text x="15" y="25">Drukuj w skali 100% bez dopasowania. Sprawdź podziałkę przed przymiarką.</text>',
        '<text x="15" y="30">Print at actual size (100%). Disable page fitting. Check the scale before use.</text>',
        '<text x="15" y="39" font-weight="bold">06   /   Prawa część frontu od zewnątrz   ·   Right end of front, outside view</text>',
        f'<g clip-path="url(#crop)"><g transform="translate({left:g} 115) scale(1 -1)">{front}</g></g>',
        '<path d="M25 43V115" stroke="#64788a" stroke-width=".2" stroke-dasharray="2 1"/>',
        '<text x="15" y="122">Linia przerywana oznacza granicę rysunku. Panel ciągnie się w lewo.</text>',
        '<text x="15" y="127">The dashed line marks the crop. The front panel continues to the left.</text>',
        '<text x="15" y="140" font-weight="bold">07   /   Nośnik z góry, tył u góry   ·   Carrier from above, rear at top</text>',
        f'<g transform="translate(45 146)">{carrier}</g>',
        f'<path d="M{wall:g} 146v95" stroke="#a34820" stroke-width=".3" stroke-dasharray="2 1"/>',
        f'<text transform="translate({wall+5:g} 193.5) rotate(90)" text-anchor="middle">04   /   Wnętrze boku   ·   Inside face of side wall</text>',
        '<text x="15" y="250">Przymierz LCD, wtyk i przewód. Sprawdź osobno luz pod pokrywą.</text>',
        '<text x="15" y="255">Check the LCD, plug and cable. Verify lid clearance separately.</text>',
        '<path d="M55 270H155 M55 267v6 M105 267v6 M155 267v6" stroke="#142d42" stroke-width=".25"/>',
        '<g text-anchor="middle"><text x="55" y="279">0</text><text x="105" y="279">50</text><text x="155" y="279">100 mm</text></g>',
        '</g></svg>', '',
    ])


def drawing(files, family, title):
    """Two orthographic projections above numbered flat layouts, in mm."""
    rim = 8 if family == "m3" else 0
    width, depth = 329 + 2 * rim, 206 + 2 * rim
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        'width="1200" height="940" viewBox="0 0 1200 940">',
        f'<title>{escape(title)}</title>', '<defs>',
        *(profile(i, path) for i, path in enumerate(files, 1)), '</defs>',
        '<rect width="1200" height="940" fill="#f3f7fa"/>',
        '<g font-family="Segoe UI,Arial,sans-serif" fill="#163249" font-size="21">',
    ]

    def label(x, y, text):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="middle" font-weight="600">{escape(text)}</text>')

    def panel(n, transform):
        svg.append(f'<use xlink:href="#p{n}" transform="{transform}"/>')

    label(300, 40, "06  /  04  /  02")
    label(900, 40, "03  /  05  /  02")
    # Local X goes right, Y goes towards the front, Z goes up.
    # Reverse both horizontal axes for the view from the back left.
    for cx, back in [(300, False), (900, True)]:
        svg.append(f'<g transform="translate({cx} 243) scale(1.16)">')
        plane = "matrix(.84 .30 -.54 .47 0 0)"
        turn = "rotate(180)" if back else ""
        for n, z in [(1, 0), (2, 72)]:
            if n == 2:
                # The two near walls sit between base and lid.
                panel(3 if back else 6,
                      'matrix(.84 .30 0 -.83 -193.80 28.94)' +
                      (' translate(329 0) scale(-1 1)' if back else ''))
                panel(5 if back else 4,
                      'matrix(-.54 .47 0 -.83 193.80 30.82)' +
                      (' translate(206 0) scale(-1 1)' if back else ''))
                if rim:
                    for x, y in [(-168, 106.5), (168, 106.5), (168, -106.5)]:
                        u, v = .84*x - .54*y, .30*x + .47*y
                        svg.append(f'<path d="M{u} {v+27}v-54" stroke="#526778" stroke-width="5"/>')
            panel(n, f'translate(0 {(.83*(36-z)):.2f}) {plane} {turn} translate({-width/2} {-depth/2})')
        svg.append('</g>')
    svg.append('<path d="M32 427H1168" stroke="#b6cdd9"/>')
    for n, x, y, w, h in [(1, 207, 489, width, depth), (2, 600, 489, width, depth),
                          (3, 993, 489, 329, 72), (6, 993, 635, 329, 72),
                          (4, 207, 792, 206, 72), (5, 600, 792, 206, 72),
                          (7, 993, 792, 120, 95)]:
        if n <= len(files):
            label(x, y-18, f"{n:02}   ·   {w} × {h} mm")
            panel(n, f'translate({x-w/2} {y})' if n in (1, 2, 7)
                  else f'translate({x-w/2} {y+h}) scale(1 -1)')
    return "\n".join(svg + ["</g></svg>", ""])

FAMILIES = ("finger_only", "m3")
LIDS = {"plain": "02_top", "oled": "02_top_gotek_oled_rotary", "box": "02_top_gotek_external_box"}
SIDES = {"de9": "04_right_io", "usb": "04_right_io_gotek_usb"}
FRONTS = {"vent": "06_front", "oled": "06_front_gotek_oled_rotary", "gti": "06_front_gotek_gti",
          "retro-joy": "06_front_gotek_retro_joy"}
NAMES = {
    "plain": ("Wentylacja", "Vented"), "oled": ("OLED + enkoder", "OLED + encoder"),
    "box": ("Dwie taśmy", "Twin ribbons"), "vent": ("Nawiew i LED", "Vents and LEDs"),
    "de9": ("DE-9 (mysz i joystick)", "DE-9 (mouse and joystick)"), "usb": ("DE-9 + Gotek USB", "DE-9 + Gotek USB"),
    "gti": ("GTI", "GTI"),
    "retro-joy": ("Retro Joy", "Retro Joy"),
}
PARTS = [("Dno", "Base"), ("Pokrywa", "Lid"), ("Tył", "Rear"),
         ("Prawy bok", "Right"), ("Lewy bok", "Left"), ("Front", "Front"),
         ("Nośnik Goteka¹", "Gotek carrier¹")]


def carrier_mode(side, front):
    """Return required, optional, or none according to panel selection."""
    if front == "gti":
        return "required"
    if side == "usb":
        return "optional"
    return "none"


def kit(family, lid, side, front, standoff=panels.PCB_STANDOFF):
    prefix = f"{standoff:g}mm/"

    def plate(name):
        return f"{family}/{name}_{family}_3mm.dxf"

    files = [plate("01_bottom"), plate(LIDS[lid])]
    files.extend(f"{prefix}common/{name}_3mm.dxf" for name in
                 ("03_rear_io", SIDES[side], "05_left_pcmcia"))
    files.append(f"common/{FRONTS[front]}_3mm.dxf")
    if carrier_mode(side, front) != "none":
        files.append("common/gotek_carrier_3mm.dxf")
    return files


def link(path):
    return f"[{Path(path).name}](../../dxf/{path})"


def instructions(family, lid, side, front, lang, standoff):
    def t(pl, en):
        return (pl, en)[lang]

    m3 = family == "m3"
    gotek_face_z = panels.GOTEK_ABOVE_BASE + standoff
    notes = []
    steps = []
    mode = carrier_mode(side, front)
    if front == "gti":
        notes.append(t("GTI na froncie. Przymierz Guition JC3248W535C do szablonu 1:1. Rozstaw 85,6 × 52,5 mm, otwory Ø3,4 i przepust USB-C 7 × 13 mm są szacunkowe.",
                       "Front GTI. Check the Guition JC3248W535C on a 1:1 template. The 85.6 × 52.5 mm pattern, Ø3.4 holes and 7 × 13 mm USB-C opening are estimates."))
    if front == "retro-joy":
        notes.append(t("Front 06 dla GOTEK INTERNAL (Retro Joy). Wydrukuj [szablon A4 1:1](../../samples/gotek_retro_joy_a4.svg); sprawdź sześć otworów Ø3,4 mm i przepust przewodu przez panel oraz podstawkę. Płaski spód podstawki przylega od zewnątrz, przepustem na dole po prawej.",
                       "Front 06 for GOTEK INTERNAL (Retro Joy). Print the [1:1 A4 template](../../samples/gotek_retro_joy_a4.svg); check the six Ø3.4 mm holes and cable path through the panel and tray. Fit the tray flat side against the outside, with its cable opening at bottom right."))
    if front != "gti" and side != "usb" and (lid != "plain" or front != "vent"):
        notes.append(t("Panel 04 nie ma wejścia USB Goteka ani otworów na jego przyciski. Przed cięciem ustal sposób podłączenia sterownika. Do obsługi nagiej płytki z boku wybierz wariant USB.",
                       "Panel 04 lacks Gotek USB and button access. Plan the controller connection before cutting. Choose the USB side for direct access to a bare Gotek board."))
    if front == "gti" and lid != "plain":
        notes.append(t("Sterowanie GTI montujesz na froncie 06. Osłoń dodatkowe wycięcia w pokrywie 02.",
                       "Use the GTI controls on front 06. Cover the extra openings in lid 02."))
    elif front == "oled" and lid != "plain":
        notes.append(t("Zarówno 02, jak i 06 mają otwory sterowania. Zdecyduj, gdzie montujesz moduł. Osłoń nieużywany otwór. Karta pokazuje oba warianty, nie dwa wymagane moduły.",
                       "Both 02 and 06 have control openings. Choose where to mount the module and cover the unused opening. The guide shows two options, not two required modules."))
    if mode == "required":
        notes.append(t("[Szablon A4 dla 06 i 07](../../samples/gti_a4.svg) wydrukuj w skali 100%. Sprawdź linijką odcinek 100 mm.",
                       "Print the [A4 template for 06 and 07](../../samples/gti_a4.svg) at 100%. Check the 100 mm scale with a ruler."))
        notes.append(t("¹ Wewnętrzny Gotek wymaga nośnika 07 i boku DE-9. **Przed cięciem** sprawdź na szablonie rozstaw mocowań LCD, przejście wtyku przez 06 i miejsce na zgięcie przewodu przy Goteku. Pasowanie przewodu wymaga pomiaru.",
                       "¹ The internal Gotek requires carrier 07 and the DE-9 side. **Before cutting**, check the LCD mounting pattern, plug fit through 06 and room for the cable bend at the Gotek on a template. Cable clearance still needs measurement."))
        if lid != "plain":
            notes.append(t("[Zalecany zestaw GTI](plain-de9-gti.md) pomija dodatkowe wycięcia. Ten wariant wybierz tylko wtedy, gdy są potrzebne.",
                           "The [recommended GTI kit](plain-de9-gti.md) omits extra openings. Choose this variant only if you need them."))
    elif mode == "optional":
        notes.append(t(f"¹ Panel 07 jest opcjonalny. Wytnij go tylko do montażu nagiej płytki Goteka nad CN11. Otwory USB i przycisków są na wysokości {gotek_face_z:g} mm. Sprawdź położenie otworów i złączy na swojej rewizji PCB przed cięciem.",
                       f"¹ Panel 07 is optional. Cut it only when mounting a bare Gotek board above CN11. The USB and button openings are at {gotek_face_z:g} mm. Check the openings and connector positions on your PCB revision before cutting."))
    if lid == "box" and front != "gti":
        notes.append(t("Sprawdź, czy taśmy przechodzą przez szczeliny 32 × 2,2 i 14 × 2,2 mm. Zaplanuj kolejność zakładania wtyków.",
                       "Check cable fit through the 32 × 2.2 and 14 × 2.2 mm slots. Plan when to attach the plugs."))
    if "oled" in (lid, front) and front != "gti":
        notes.append(t("Przymierz OLED 0,96″ do okna 28 × 15 mm i tuleję enkodera do otworu Ø7,5 mm.",
                       "Check the 0.96-inch OLED against the 28 × 15 mm window and the encoder bushing against the Ø7.5 mm hole."))
    if not notes:
        notes.append(t("Wersja z dwoma DE-9 i diodami na froncie, bez otworów do obsługi napędu.",
                       "Two DE-9 ports and front LEDs, with no drive access openings."))
    bottom_screw = 5
    top_screw = 4
    hardware = [
        t(f"5 mosiężnych tulei M3 WW × {standoff} mm. Kandydat do przymiarki: 5 śrub M3 × {bottom_screw} mm od spodu. Potwierdź głębokość gwintów tulei.",
          f"5 brass M3 × {standoff} mm female–female spacers. Trial-fit 5 M3 × {bottom_screw} mm screws from below. Confirm the spacer thread depth."),
        t("10 podkładek nylonowych M3. Załóż 5 pod łby śrub od spodu dna i 5 na wierzchu PCB pod śruby lub przedłużenia.",
          "10 M3 nylon washers. Fit 5 under the screw heads below the base and 5 on top of the PCB under the screws or risers."),
    ]
    if mode == "optional":
        hardware.append(t("Wybierz jeden z dwóch sposobów mocowania PCB.",
                          "Choose one of the two motherboard mounting options."))
    if mode != "required":
        label = t("**Bez 07** — ", "**Without 07** — ") if mode == "optional" else ""
        hardware.append(label + t(f"5 śrub M3 × {top_screw} mm od góry PCB w H1–H3, MT5 i MT6.",
                                  f"5 M3 × {top_screw} mm screws on top of the PCB at H1–H3, MT5 and MT6."))
    if mode != "none":
        hardware.append(t(f"**Z nośnikiem 07** — 3 śruby M3 × {top_screw} mm w H2, H3 i MT5 oraz 2 przedłużenia M3 męsko-żeńskie w H1 i MT6. Do 07 dodaj 2 śruby M3 i 2 podkładki. Dobierz 4 dystanse Goteka i śruby po przymiarce.",
                          f"**With carrier 07** — 3 M3 × {top_screw} mm screws at H2, H3 and MT5 plus 2 male–female M3 risers at H1 and MT6. Add 2 M3 screws and 2 washers for 07. Size the 4 Gotek spacers and screws by trial fitting."))
    if m3:
        hardware.append(t("4 kolumny M3 × 66 mm o szerokości do 6 mm, 8 śrub M3 × 8 mm i 8 płaskich podkładek do obudowy.",
                          "4 M3 × 66 mm posts up to 6 mm wide, 8 M3 × 8 mm screws and 8 flat washers for the enclosure."))
    hardware.append(t("4 gumowe nóżki min. 4 mm. Użyj śrub bez łba stożkowego.",
                      "4 rubber feet at least 4 mm high. Use non-countersunk screws."))
    steps.append(t("Zmierz grubość arkusza. Zrób próbę połączenia na odpadzie (luz łączny 0,12 mm). Przy frezowaniu dodaj podcięcia narożników w CAM. Przymierz złącza do szablonów ścian 1:1.",
                   "Measure sheet thickness. Trial-fit a scrap joint (0.12 mm total clearance). Add internal corner relief in CAM for routing. Check connectors with 1:1 wall templates."))
    steps.append(t(f"Ułóż 01 nawiewem po prawej stronie bliżej frontu. Zamocuj tuleje {standoff} mm w H1–H3, MT5 i MT6. Jeśli używasz RAM, sprawdź osadzenie na P9 i prześwit przed dokręceniem PCB.",
                   f"Lay 01 with the vents towards the front right. Fit the {standoff} mm spacers at H1–H3, MT5 and MT6. If using RAM, check P9 seating and underside clearance before tightening the PCB."))
    notes.insert(0, t("**Chip RAM** — przymiarka na tulejach 5 mm z RAM powiodła się bez ścianek. Dla modelu OpenAmiga rev. 1 sprawdź luz pod P9.",
                      "**Chip RAM** — the 5 mm prototype fitted with RAM and no side walls. Check underside clearance for OpenAmiga rev. 1."))
    steps.insert(1, t("Przymierz [dno 01 w skali 1:1](../../samples/ram_5mm_a3.svg). Przy RAM na P9 zmierz od spodu A600 do najniższego lutu lub elementu nad pełnym dnem. Wynik musi być mniejszy od zmierzonej wysokości tulei. Sprawdź [przekrój](../../renders/5mm/chip_ram_fit.svg), H3 przy CN14, gwinty obu śrub i przedłużeń 07. Przy oporze przerwij montaż.",
                      "Check the [1:1 base template](../../samples/ram_5mm_a3.svg). With RAM on P9 measure from the A600 underside to the lowest joint or part above solid acrylic. Keep this below the measured spacer height. Check the [section](../../renders/5mm/chip_ram_fit.svg), H3 near CN14 and both screw and riser thread depths. Stop if the board binds."))
    steps.append(t("Przymierz PCB z panelami 03–05. Patrząc od frontu, zasilanie wypada po lewej. Sprawdź oba wtyki DE-9 we wspólnym oknie i wsuwanie karty PCMCIA. Przy typie III sprawdź też prowadnice i pełne osadzenie karty. Porównaj [wysokości otworów](../../CZYTAJTO.md#io). Przykręć PCB bez naprężania laminatu.",
                   "Trial-fit the PCB with panels 03–05. Power is on the left when viewed from the front. Test both DE-9 plugs in the shared opening and insert a PCMCIA card. For Type III, also check the guides and full seating. Check the [opening heights](../../README.md#io). Secure the PCB without bending it."))
    if mode != "none":
        setup = t("Ustaw Goteka elementami do góry na czterech dystansach w podłużnych otworach 07. Przyłóż 07 nad CN11 do przedłużeń H1 i MT6. Wkręć luźno dwie śruby M3 z podkładkami.",
                  "Fit the Gotek component side up on four spacers in the slots of 07. Place 07 above CN11 on the H1 and MT6 risers. Start both M3 screws with washers and leave them loose.")
        if mode == "optional":
            setup = t("**Tylko z 07.** ", "**Only with 07.** ") + setup
            setup += t(" Przymierz bok 04 i pokrywę 02. Dopasuj USB-A i oba przyciski do otworów 04. Sprawdź luz nad złączami i pod pokrywą, zdejmij pokrywę i dokręć 07. Zabezpiecz przewody opaskami.",
                       " Trial-fit side 04 and lid 02. Align USB-A and both buttons with 04. Check clearance above the connectors and below the lid, remove the lid and tighten 07. Secure the cables with ties.")
        steps.append(setup)
    if front == "gti":
        steps.append(t("Przykręć ekran GTI od zewnątrz do 06, przeprowadź przewód przez przepust USB-C i poprowadź go wewnątrz do Goteka. Zostaw zapas na zgięcie wtyku.",
                       "Mount the GTI screen on the outside of 06. Feed the cable through the USB-C opening and route it internally to the Gotek. Leave room for the plug and cable bend."))
    elif front == "retro-joy":
        steps.append(t("Przyłóż podstawkę GOTEK INTERNAL (Retro Joy) płaskim spodem od zewnątrz frontu 06, przepustem na dole po prawej. Dopasuj sześć otworów i sprawdź przejście przewodu przez panel oraz podstawkę na szablonie 1:1.",
                       "Fit the GOTEK INTERNAL (Retro Joy) tray outside front 06 with its flat side against the panel and cable opening at bottom right. Align all six holes and check the cable path through the panel and tray on the 1:1 template."))
    elif front == "oled":
        steps.append(t("Jeśli wybrano sterowanie na froncie, umieść OLED za oknem 06 i zamocuj enkoder nakrętką od zewnątrz. W przeciwnym razie osłoń otwory w 06.",
                       "For front controls, place the OLED behind the window in 06 and fasten the encoder with its external nut. Otherwise cover the openings in 06."))
    else:
        steps.append(t("Jeśli używasz diod, załóż je w dwóch otworach 06 i odsuń przewody od szczelin nawiewu.",
                       "Fit optional LEDs in the two holes in 06 and keep their wires clear of the vents."))
    steps.append(t("Jeśli montujesz USB Pistorm16 adapter, przykręć podstawę V7 od wewnątrz panelu 05 między tylną krawędzią a szczeliną PCMCIA. Włóż dwie nakrętki M3 w kieszenie i wkręć od zewnątrz dwie śruby M3×10 z podkładkami. Przymierz wtyk USB.",
                   "For the USB Pistorm16 adapter, fit the V7 base inside panel 05 between the rear edge and the PCMCIA slot. Insert two M3 nuts in the pockets and install two M3×10 screws with washers from outside. Test the USB plug."))
    steps.append(t("Załóż 05 na lewą stronę przy PCMCIA i 04 na prawą przy DE-9. Zazębiaj narożniki z 03 i 06 bez wyginania plexi. " +
                   ("Wprowadź wypusty do szczelin 01, zachowując rant 8 mm. Przykręć kolumny 66 mm od spodu." if m3 else "Połącz dolne palce z krawędziami 01."),
                   "Fit 05 on the left at PCMCIA and 04 on the right at the DE-9 ports. Interlock the corners with 03 and 06 without bending the acrylic. " +
                   ("Seat the tabs in 01 with an 8 mm rim. Fasten the 66 mm posts from below." if m3 else "Engage the lower fingers with the edges of 01.")))
    if mode == "required":
        wall = panels.W - panels.SIMPLE_SHEET_T
        gap = wall - panels.GOTEK_CARRIER_X - panels.GOTEK_CARRIER_W
        ceiling = panels.H - panels.SIMPLE_SHEET_T
        datum = t("od lewej krawędzi dna 01", "from the left edge of base 01")
        limit = wall + (panels.M3_PLATE_OVERHANG if m3 else 0)
        steps.append(t(f"Przymierz 02 z założonym bokiem DE-9 i przewodem podłączonym do Goteka i LCD. Między krawędzią 07 a bokiem jest {gap:g} mm. Przy gnieździe skierowanym w prawo zmierz {datum} najdalszy punkt wtyku i zgiętego przewodu. Zapisz luz boczny ({limit:g} mm minus pomiar) i luz pod pokrywą ({ceiling:g} mm od spodu dna minus wysokość zestawu od tego samego poziomu). Oba muszą być dodatnie bez docisku. Sprawdź też przewód przy przepuście 06. Po udanej przymiarce zdejmij 02 i dokręć 07.",
                       f"Trial-fit 02 with the DE-9 side in place and the cable connected to the Gotek and LCD. The edge of 07 is {gap:g} mm from the wall. For a right-facing socket, measure {datum} to the furthest point of the plug and bent cable. Record side clearance ({limit:g} mm minus that distance) and lid clearance ({ceiling:g} mm minus the assembly height measured from the underside of the base). Both must be positive without compression. Check cable fit at the opening in 06. Once everything clears, remove 02 and tighten 07."))
    if lid == "box" and front != "gti":
        steps.append(t("Jeśli wybierasz moduł zewnętrzny, przeprowadź obie taśmy przez 02 i odsuń je od wentylatora. Przy sterowaniu na froncie osłoń przepusty.",
                       "For an external module, route both ribbons through 02 clear of the fan. For front controls, cover the cable slots."))
    elif lid == "oled" and front != "gti":
        steps.append(t("Jeśli wybrano sterowanie na pokrywie, osadź OLED i enkoder w 02. W przeciwnym razie osłoń otwory. Zostaw luz przewodów przy otwieraniu.",
                       "If the lid is the selected control location, fit the OLED and encoder in 02. Otherwise cover its openings. Leave cable slack for opening the lid."))
    else:
        steps.append(t("Ustaw 02 mniejszym polem wentylacji nad chłodzeniem po lewej stronie z tyłu.",
                       "Orient 02 with the smaller vent field over the cooler at the rear left."))
    if m3:
        steps.append(t("Wprowadź górne wypusty w szczeliny 02. Dokręć śruby kolumn na krzyż przez podkładki, bez ugięcia pokrywy. Przyklej nóżki z dala od nawiewu RAM.",
                       "Engage the upper tabs in 02. Tighten post screws diagonally with washers, without flexing the lid. Fit feet clear of the RAM vents."))
    else:
        steps.append(t("Nałóż 02 równomiernie na wszystkie ściany. To połączenie bez kolumn. Sprawdź, czy pokrywa się trzyma, i przenoś obudowę za dno. Przyklej nóżki poza nawiewem RAM.",
                       "Seat 02 evenly on all walls. There are no clamping posts. Check lid retention and lift the case by its base. Fit feet clear of the RAM vents."))
    return [
        "## " + t("Polski", "English"), "",
        *("- " + n for n in notes), "",
        "### " + t("Elementy montażowe", "Hardware"), "",
        *("- " + h for h in hardware), "",
        "### " + t("Kolejność montażu", "Assembly sequence"), "",
        *(f"{i}. {s}" for i, s in enumerate(steps, 1)), "",
    ]


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def license_links(prefix):
    return (f"DXF · [Licencja PL]({prefix}LICENSE_PL.md) · [License EN]({prefix}LICENSE)"
            "  |  Instrukcja / Guide · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)")


def guide(family, lid, side, front, standoff=panels.PCB_STANDOFF):
    files = kit(family, lid, side, front, standoff)
    mode = carrier_mode(side, front)
    cut = {
        "none": ("Wytnij po jednej sztuce paneli 01–06.", "Cut one each of panels 01–06."),
        "optional": ("Wytnij po jednej sztuce paneli 01–06. Dodaj 07 tylko do montażu płytki Goteka nad CN11.",
                     "Cut one each of panels 01–06. Add 07 only to mount a bare Gotek board over CN11."),
        "required": ("Wytnij po jednej sztuce paneli 01–07. GTI wymaga nośnika 07.",
                     "Cut one each of panels 01–07. GTI requires carrier 07."),
    }[mode]
    slug = f"{lid}-{side}-{front}"
    title = f"A600 · {standoff} mm · {family} · {slug}"
    size = "345 × 222" if family == "m3" else "329 × 206"
    headings = [" / ".join(NAMES[key][lang] for key in (lid, side, front)) for lang in (0, 1)]
    lines = [
        "[← Katalog / Catalogue](../README.md) · [Polski](#polski) · [English](#english)", "",
        f"# {title}", "",
        f"**Pokrywa / prawy bok / front** — {headings[0]}  ",
        f"**Lid / right side / front** — {headings[1]}", "",
        f"**{size} × 72 mm** · PMMA 3 mm · Prototyp / Prototype", "",
        f"**Dystanse PCB / PCB spacers**: M3 × {standoff} mm", "",
        f"![{title}](../views/{family}-{standoff}mm-{slug}.svg)", "",
        "Przód i prawy bok po lewej, tył i lewy bok po prawej. Poniżej kontury DXF.  ",
        "Front right on the left, rear left on the right. DXF profiles below.", "",
        "## DXF · 1:1 · mm", "",
        cut[0], "", cut[1], "",
        "| # | Panel | DXF |", "|---|---|---|",
    ]
    for i, path in enumerate(files, 1):
        part = PARTS[i-1]
        if i == 7:
            part = (("Nośnik Goteka¹ (opcjonalny)", "Gotek carrier¹ (optional)") if mode == "optional"
                    else ("Nośnik Goteka¹ (wymagany)", "Gotek carrier¹ (required)"))
        lines.append(f"| {i:02} | {' / '.join(part)} | {link(path)} |")
    lines.append("")
    lines.extend([
        "## 05 · USB Pistorm16 adapter + PCMCIA", "",
        "[Podstawa / Base (STL)](../../stl/usb_pistorm16_adapter/USB_Pistrom16_Bottom.stl) · "
        "[Pokrywa / Cover (STL)](../../stl/usb_pistorm16_adapter/USB_Pistorm16_Cap.stl)", "",
        "| Od zewnątrz / Outside | Od środka / Inside |",
        "|---|---|",
        "| ![M3 + PCMCIA](../../renders/5mm/usb_pistorm16_adapter_outside.png) | "
        "![Podstawa V7 / V7 bracket](../../renders/5mm/usb_pistorm16_adapter_inside.png) |", "",
        "Bez pokrywy i modułu USB. / Lid and USB module omitted.", "",
    ])
    for lang in (0, 1):
        lines.extend(instructions(family, lid, side, front, lang, standoff))
    lines.extend(["[CZYTAJTO](../../CZYTAJTO.md) · [README](../../README.md)", "",
                  license_links("../../"), ""])
    write(OUT / family / f"{slug}.md", lines)
    write(OUT / "views" / f"{family}-{standoff}mm-{slug}.svg", [drawing(files, family, title)])
    return f"{family}/{slug}.md"


def comparison(family, lid, side, standoff=panels.PCB_STANDOFF):
    slug = f"{lid}-{side}-gti"
    target = f"{lid}-de9-gti"
    files = kit(family, lid, "de9", "gti", standoff)
    prefix = f"{standoff:g}mm/"
    other = f"{prefix}common/{SIDES[side]}_3mm.dxf"
    extra = ("USB-A i przyciski", "USB-A and buttons")
    title = f"GTI · {standoff} mm · {family} · {lid} · {side}"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1000 260" width="1000" height="260">',
        f'<title>{title}</title><defs>', profile(4, files[3]), profile(6, other), '</defs>',
        '<rect width="1000" height="260" fill="#f3f7fa"/>',
        '<g font-family="Segoe UI,Arial,sans-serif" fill="#163249" text-anchor="middle" font-size="21">',
        '<text x="250" y="46">GTI · 04_right_io</text>',
        f'<text x="750" y="46">Poza zestawem / Excluded · {side.upper()}</text>',
        '<use xlink:href="#p4" transform="translate(44 216) scale(2 -2)"/>',
        '<use xlink:href="#p6" transform="translate(544 216) scale(2 -2)"/>',
        '</g></svg>', '',
    ]
    write(OUT / "views" / f"{family}-{standoff}mm-{slug}.svg", svg)
    write(OUT / family / f"{slug}.md", [
        "[← Katalog / Catalogue](../README.md)", "", f"# {title}", "",
        "**Tylko porównanie / Comparison only**", "",
        f"[Pełna instrukcja i DXF dla GTI / GTI assembly guide and DXFs]({target}.md)", "",
        f"![{title}](../views/{family}-{standoff}mm-{slug}.svg)", "",
        f"Po lewej bok do wycięcia dla GTI. Po prawej dodatkowe wycięcia ({extra[0]}). "
        "Wewnętrzny Gotek na nośniku 07 korzysta z frontu GTI. Zachowaj wspólne okno DE-9 i wybierz lewy rysunek.", "",
        f"Cut the left profile for GTI. The right profile adds unnecessary openings ({extra[1]}). "
        "The internal Gotek on carrier 07 uses the GTI front. Keep the shared DE-9 opening.", "",
        f"- **GTI · wytnij / cut** — {link(files[3])}",
        f"- Tylko porównanie / reference only — {link(other)}", "",
        f"![GTI · {target}](../views/{family}-{standoff}mm-{target}.svg)", "",
        license_links("../../"), "",
    ])
    return f"{family}/{slug}.md"


def generate_catalog(out, standoff):
    global OUT
    OUT = out
    index = [
        f"# A600 · 3 mm · dystanse {standoff} mm / {standoff} mm spacers", "",
        "[Polski](../CZYTAJTO.md) · [English](../README.md)", "",
        license_links("../"), "",
        f"**42 instrukcje montażu i 6 porównań.** Zestaw używa dystansów PCB M3 × {standoff} mm. Wybierz mocowanie, pokrywę, wiersz prawego boku i kolumnę frontu. "
        "Karty porównawcze pokazują wykluczone boki GTI. Nie zamawiaj ich do tej wersji.", "",
        f"**42 assembly guides and 6 comparisons.** This package uses M3 × {standoff} mm PCB spacers. Choose the fastening system, lid, right-side row and front column. "
        "Comparison cards show excluded GTI sides. Do not order them for GTI.", "",
        "## GTI · Gotek wewnętrzny / Internal Gotek", "",
        "[Finger only · GTI](finger_only/plain-de9-gti.md) · [M3 · GTI](m3/plain-de9-gti.md)", "",
        "Gotek na nośniku 07, standardowy prawy bok 04 z dwoma DE-9, pokrywa bez otworów sterowania.  ",
        "Gotek on carrier 07, standard right side 04 with two DE-9 ports, lid without controls.", "",
        f"![GTI](views/finger_only-{standoff}mm-plain-de9-gti.svg)", "",
        "## Wybór paneli / Panel selection", "",
        "Zestawy opisują geometrię. Przed cięciem przymierz wyposażenie do szablonu 1:1.  ",
        "The kits describe panel geometry. Check your hardware against a 1:1 template before cutting.", "",
        "## Gotek · dopasowanie / fit", "",
        "FlashFloppy rozróżnia modele SFR według obudowy, PCB i mikrokontrolera. Nośnik z DXF jest projektowany pod nagą płytkę i ma regulację w osi X; nie jest uniwersalnym mocowaniem dla każdej rewizji ani obudowy. Przed cięciem sprawdź wymiary, otwory, położenie USB/przycisków i wysokość. Unikaj wariantów UFA, DU26/TU26, FDD-UDD U144K i SFRA619; modele z CH32F103 są nieobsługiwane.",
        "FlashFloppy distinguishes SFR models by case, PCB and microcontroller. The DXF carrier is for a bare board and adjusts in X; it is not a universal mount for every revision or case. Check dimensions, holes, USB/button positions and height before cutting. Avoid UFA, DU26/TU26, FDD-UDD U144K and SFRA619 variants; CH32F103 models are unsupported.",
        "[FlashFloppy · Gotek Models](https://github.com/keirf/FlashFloppy/wiki/Gotek-Models)", "",
        "**Prześwit nad PCB** wynosi nominalnie 59,4 mm. Sprawdź, czy pod pokrywą zmieści się chłodzenie PiStorm i inne wysokie elementy.", "",
        "**Nominal clearance from the PCB top to the inside of the lid** is 59.4 mm. Check that the PiStorm cooler and other tall parts fit.", "",
        "**Chip RAM** · Przymiarka 5 mm z RAM bez ścianek powiodła się. Model OpenAmiga rev. 1 przewiduje kolizję z dnem. Zmierz swój moduł przed cięciem.", "",
        "**Chip RAM** · The 5 mm test with RAM and no walls succeeded. The OpenAmiga rev. 1 model predicts base interference. Measure your module before cutting.", "",
    ]
    for family in FAMILIES:
        for lid in LIDS:
            index.extend([
                f"### {family} · 02 · {' / '.join(NAMES[lid])}", "",
                "| 04 ↓ / 06 → | LED | OLED | GTI | Retro Joy |", "|---|---|---|---|---|",
            ])
            for side in SIDES:
                row = [NAMES[side][0]]
                for front in FRONTS:
                    if front == "gti" and side != "de9":
                        path = comparison(family, lid, side, standoff)
                        label = "Porównaj / Compare"
                    else:
                        path = guide(family, lid, side, front, standoff)
                        label = "Montaż / Build"
                    row.append(f"[{label}]({path})")
                index.append("| " + " | ".join(row) + " |")
            index.append("")
    write(OUT / "README.md", index)


def foremka_model(standoff):
    out = ROOT / f"renders/{standoff}mm"
    out.mkdir(parents=True, exist_ok=True)
    files = kit("finger_only", "plain", "de9", "gti", standoff)
    template = """s = sketch(plane.xy) {
}
b = extrude(profile(s, near=[10,-10]),3)
name(b,"01_bottom_finger_only_3mm")
color(b,"#709BAF")
s = sketch(offset_plane(plane.xy,69)) {
}
b = extrude(profile(s, near=[10,-10]),3)
name(b,"02_top_finger_only_3mm")
color(b,"#B7DCE8")
s = sketch(plane.xz) {
}
b = extrude(profile(s, near=[10,10]),3)
name(b,"03_rear_io_3mm")
color(b,"#83B8C6")
s = sketch(offset_plane(plane.yz,326)) {
}
b = extrude(profile(s, near=[-10,10]),3)
name(b,"04_right_io_3mm")
color(b,"#6596AB")
s = sketch(plane.yz) {
}
b = extrude(profile(s, near=[-10,10]),3)
name(b,"05_left_pcmcia_3mm")
color(b,"#6596AB")
s = sketch(offset_plane(plane.xz,203)) {
}
b = extrude(profile(s, near=[10,10]),3)
name(b,"06_front_gotek_gti_3mm")
color(b,"#83B8C6")
view("home")
fit()"""
    source = []
    n = 0
    for line in template.splitlines():
        if line.startswith(("polyline(", "circle(")):
            continue
        source.append(line)
        if line.startswith("s = sketch"):
            n += 1
            def point(x, y):
                return f"[{-x if n in (4, 5) else x:.4f},{-y if n <= 2 else y:.4f}]"
            for kind, data in parse_dxf(ROOT / "dxf" / files[n-1]):
                if kind == "circle":
                    source.append(f"circle({point(*data[:2])},{data[2]:g})")
                else:
                    coords = ",".join(point(*xy) for xy in data)
                    source.append(f"polyline([{coords}], closed=true)")
    if n != 6:
        raise ValueError("Expected six Foremka sketches")
    write(out / "finger_only_gti.foremka", source)


def low_profile_assets():
    files = kit("finger_only", "plain", "de9", "gti", 6)
    write(ROOT / "samples/ram_5mm_a3.svg", [
        '<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 420 297">',
        '<g font-family="Arial" font-size="5" fill="#163249">',
        '<text x="40" y="18">A600 · 5 mm · 01 finger_only · 100% · Tył / Rear ↑ · M3 +8 mm X/Y</text>',
        '<g transform="translate(40 32)">', profile(1, files[0], template=True), '</g>',
        '<path d="M40 265h100m-100 -3v6m100 -6v6" stroke="black" stroke-width=".2"/>',
        '<text x="150" y="267">100 mm · Sprawdź skalę / Check scale · Front ↓</text></g></svg>'])


def main():
    low_profile_assets()
    rj_template()
    gti_template()
    for standoff in STANDOFFS:
        foremka_model(standoff)
        io_template(standoff)
        generate_catalog(ROOT / f"assembly_{standoff}mm", standoff)


if __name__ == "__main__":
    main()
