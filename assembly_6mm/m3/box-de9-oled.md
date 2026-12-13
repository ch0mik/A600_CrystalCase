[← Katalog / Catalogue](../README.md) · [Polski](#polski) · [English](#english)

# A600 · 6 mm · m3 · box-de9-oled

**Pokrywa / prawy bok / front** — Dwie taśmy / DE-9 (mysz i joystick) / OLED + enkoder  
**Lid / right side / front** — Twin ribbons / DE-9 (mouse and joystick) / OLED + encoder

**345 × 222 × 72 mm** · PMMA 3 mm · Prototyp / Prototype

**Dystanse PCB / PCB spacers**: M3 × 6 mm

![A600 · 6 mm · m3 · box-de9-oled](../views/m3-6mm-box-de9-oled.svg)

Przód i prawy bok po lewej, tył i lewy bok po prawej. Poniżej kontury DXF.  
Front right on the left, rear left on the right. DXF profiles below.

## DXF · 1:1 · mm

Wytnij po jednej sztuce paneli 01–06.

Cut one each of panels 01–06.

| # | Panel | DXF |
|---|---|---|
| 01 | Dno / Base | [01_bottom_m3_3mm.dxf](../../dxf/m3/01_bottom_m3_3mm.dxf) |
| 02 | Pokrywa / Lid | [02_top_gotek_external_box_m3_3mm.dxf](../../dxf/m3/02_top_gotek_external_box_m3_3mm.dxf) |
| 03 | Tył / Rear | [03_rear_io_3mm.dxf](../../dxf/6mm/common/03_rear_io_3mm.dxf) |
| 04 | Prawy bok / Right | [04_right_io_3mm.dxf](../../dxf/6mm/common/04_right_io_3mm.dxf) |
| 05 | Lewy bok / Left | [05_left_pcmcia_3mm.dxf](../../dxf/6mm/common/05_left_pcmcia_3mm.dxf) |
| 06 | Front / Front | [06_front_gotek_oled_rotary_3mm.dxf](../../dxf/common/06_front_gotek_oled_rotary_3mm.dxf) |

## Polski

- **6 mm + OpenAmiga rev. 1 — kolizja z dnem.** Siedem szczelin 01 nie mieści wszystkich pinów. PCMCIA (60 × 6,8 mm) i oba DE-9 (64 × 12 mm) mają dodatkowy 1 mm u góry. Przymierz pięć równych podkładek pod tuleje (+1 mm próbnie) i sprawdź porty lub wybierz [12 mm](../../assembly_12mm/README.md).
- Panel 04 nie ma wejścia USB Goteka ani otworów na jego przyciski. Przed cięciem ustal sposób podłączenia sterownika. Do obsługi nagiej płytki z boku wybierz wariant USB.
- Zarówno 02, jak i 06 mają otwory sterowania. Zdecyduj, gdzie montujesz moduł. Osłoń nieużywany otwór. Karta pokazuje oba warianty, nie dwa wymagane moduły.
- Sprawdź, czy taśmy przechodzą przez szczeliny 32 × 2,2 i 14 × 2,2 mm. Zaplanuj kolejność zakładania wtyków.
- Przymierz OLED 0,96″ do okna 28 × 15 mm i tuleję enkodera do otworu Ø7,5 mm.

### Elementy montażowe

- 5 mosiężnych tulei M3 WW × 6 mm. Kandydat do przymiarki: 5 śrub M3 × 6 mm od spodu. Potwierdź głębokość gwintów tulei.
- 10 podkładek nylonowych M3. Załóż 5 pod łby śrub od spodu dna i 5 na wierzchu PCB pod śruby lub przedłużenia.
- 5 śrub M3 × 4 mm od góry PCB w H1–H3, MT5 i MT6.
- 4 kolumny M3 × 66 mm o szerokości do 6 mm, 8 śrub M3 × 8 mm i 8 płaskich podkładek do obudowy.
- 4 gumowe nóżki min. 4 mm. Użyj śrub bez łba stożkowego.

### Kolejność montażu

1. Zmierz grubość arkusza. Zrób próbę połączenia na odpadzie (luz łączny 0,12 mm). Przy frezowaniu dodaj podcięcia narożników w CAM. Przymierz złącza do szablonów ścian 1:1.
2. Przymierz [dno 01 w skali 1:1](../../samples/ram_6mm_a3.svg). Przy RAM na P9 zmierz od spodu A600 do najniższego lutu lub elementu nad pełnym dnem. Wynik musi być mniejszy od zmierzonej wysokości tulei wraz z podkładką. Sprawdź [przekrój](../../renders/6mm/chip_ram_fit.svg), H3 przy CN14, gwinty obu śrub i przedłużeń 07. Przy oporze przerwij montaż.
3. Ułóż 01 nawiewem po prawej stronie bliżej frontu. Zamocuj tuleje 6 mm w H1–H3, MT5 i MT6. Jeśli używasz RAM, sprawdź osadzenie na P9 i prześwit przed dokręceniem PCB.
4. Przymierz PCB z panelami 03–05. Patrząc od frontu, zasilanie wypada po lewej. Sprawdź oba wtyki DE-9 we wspólnym oknie i wsuwanie karty PCMCIA. Porównaj [wysokości otworów](../../CZYTAJTO.md#io). Przykręć PCB bez naprężania laminatu.
5. Jeśli wybrano sterowanie na froncie, umieść OLED za oknem 06 i zamocuj enkoder nakrętką od zewnątrz. W przeciwnym razie osłoń otwory w 06.
6. Załóż 05 na lewą stronę przy PCMCIA i 04 na prawą przy DE-9. Zazębiaj narożniki z 03 i 06 bez wyginania plexi. Wprowadź wypusty do szczelin 01, zachowując rant 8 mm. Przykręć kolumny 66 mm od spodu.
7. Jeśli wybierasz moduł zewnętrzny, przeprowadź obie taśmy przez 02 i odsuń je od wentylatora. Przy sterowaniu na froncie osłoń przepusty.
8. Wprowadź górne wypusty w szczeliny 02. Dokręć śruby kolumn na krzyż przez podkładki, bez ugięcia pokrywy. Przyklej nóżki z dala od nawiewu RAM.

## English

- **6 mm + OpenAmiga rev. 1 — base interference.** The seven vents in 01 miss some pins. PCMCIA (60 × 6.8 mm) and the shared DE-9 opening (64 × 12 mm) gain 1 mm at the top. Trial-fit five equal shims under the spacers (+1 mm initially) and check ports or use [12 mm](../../assembly_12mm/README.md).
- Panel 04 lacks Gotek USB and button access. Plan the controller connection before cutting. Choose the USB side for direct access to a bare Gotek board.
- Both 02 and 06 have control openings. Choose where to mount the module and cover the unused opening. The guide shows two options, not two required modules.
- Check cable fit through the 32 × 2.2 and 14 × 2.2 mm slots. Plan when to attach the plugs.
- Check the 0.96-inch OLED against the 28 × 15 mm window and the encoder bushing against the Ø7.5 mm hole.

### Hardware

- 5 brass M3 × 6 mm female–female spacers. Trial-fit 5 M3 × 6 mm screws from below. Confirm the spacer thread depth.
- 10 M3 nylon washers. Fit 5 under the screw heads below the base and 5 on top of the PCB under the screws or risers.
- 5 M3 × 4 mm screws on top of the PCB at H1–H3, MT5 and MT6.
- 4 M3 × 66 mm posts up to 6 mm wide, 8 M3 × 8 mm screws and 8 flat washers for the enclosure.
- 4 rubber feet at least 4 mm high. Use non-countersunk screws.

### Assembly sequence

1. Measure sheet thickness. Trial-fit a scrap joint (0.12 mm total clearance). Add internal corner relief in CAM for routing. Check connectors with 1:1 wall templates.
2. Check the [1:1 base template](../../samples/ram_6mm_a3.svg). With RAM on P9 measure from the A600 underside to the lowest joint or part above solid acrylic. Keep this below the measured spacer and shim height. Check the [section](../../renders/6mm/chip_ram_fit.svg), H3 near CN14 and both screw and riser thread depths. Stop if the board binds.
3. Lay 01 with the vents towards the front right. Fit the 6 mm spacers at H1–H3, MT5 and MT6. If using RAM, check P9 seating and underside clearance before tightening the PCB.
4. Trial-fit the PCB with panels 03–05. Power is on the left when viewed from the front. Test both DE-9 plugs in the shared opening and insert a PCMCIA card. Check the [opening heights](../../README.md#io). Secure the PCB without bending it.
5. For front controls, place the OLED behind the window in 06 and fasten the encoder with its external nut. Otherwise cover the openings in 06.
6. Fit 05 on the left at PCMCIA and 04 on the right at the DE-9 ports. Interlock the corners with 03 and 06 without bending the acrylic. Seat the tabs in 01 with an 8 mm rim. Fasten the 66 mm posts from below.
7. For an external module, route both ribbons through 02 clear of the fan. For front controls, cover the cable slots.
8. Engage the upper tabs in 02. Tighten post screws diagonally with washers, without flexing the lid. Fit feet clear of the RAM vents.

[CZYTAJTO](../../CZYTAJTO.md) · [README](../../README.md)

DXF · [Licencja PL](../../LICENSE_PL.md) · [License EN](../../LICENSE)  |  Instrukcja / Guide · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
