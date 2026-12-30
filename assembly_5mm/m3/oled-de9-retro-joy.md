[← Katalog / Catalogue](../README.md) · [Polski](#polski) · [English](#english)

# A600 · 5 mm · m3 · oled-de9-retro-joy

**Pokrywa / prawy bok / front** — OLED + enkoder / DE-9 (mysz i joystick) / Retro Joy  
**Lid / right side / front** — OLED + encoder / DE-9 (mouse and joystick) / Retro Joy

**345 × 222 × 72 mm** · PMMA 3 mm · Prototyp / Prototype

**Dystanse PCB / PCB spacers**: M3 × 5 mm

![A600 · 5 mm · m3 · oled-de9-retro-joy](../views/m3-5mm-oled-de9-retro-joy.svg)

Przód i prawy bok po lewej, tył i lewy bok po prawej. Poniżej kontury DXF.  
Front right on the left, rear left on the right. DXF profiles below.

## DXF · 1:1 · mm

Wytnij po jednej sztuce paneli 01–06.

Cut one each of panels 01–06.

| # | Panel | DXF |
|---|---|---|
| 01 | Dno / Base | [01_bottom_m3_3mm.dxf](../../dxf/m3/01_bottom_m3_3mm.dxf) |
| 02 | Pokrywa / Lid | [02_top_gotek_oled_rotary_m3_3mm.dxf](../../dxf/m3/02_top_gotek_oled_rotary_m3_3mm.dxf) |
| 03 | Tył / Rear | [03_rear_io_3mm.dxf](../../dxf/5mm/common/03_rear_io_3mm.dxf) |
| 04 | Prawy bok / Right | [04_right_io_3mm.dxf](../../dxf/5mm/common/04_right_io_3mm.dxf) |
| 05 | Lewy bok / Left | [05_left_pcmcia_3mm.dxf](../../dxf/5mm/common/05_left_pcmcia_3mm.dxf) |
| 06 | Front / Front | [06_front_gotek_retro_joy_3mm.dxf](../../dxf/common/06_front_gotek_retro_joy_3mm.dxf) |

## 05 · USB Pistorm16 adapter + PCMCIA

[Podstawa / Base (STL)](../../stl/usb_pistorm16_adapter/USB_Pistrom16_Bottom.stl) · [Pokrywa / Cover (STL)](../../stl/usb_pistorm16_adapter/USB_Pistorm16_Cap.stl)

| Od zewnątrz / Outside | Od środka / Inside |
|---|---|
| ![M3 + PCMCIA](../../renders/5mm/usb_pistorm16_adapter_outside.png) | ![Podstawa V7 / V7 bracket](../../renders/5mm/usb_pistorm16_adapter_inside.png) |

Bez pokrywy i modułu USB. / Lid and USB module omitted.

## Polski

- **Chip RAM** — przymiarka na tulejach 5 mm z RAM powiodła się bez ścianek. Dla modelu OpenAmiga rev. 1 sprawdź luz pod P9.
- Front 06 dla GOTEK INTERNAL (Retro Joy). Wydrukuj [szablon A4 1:1](../../samples/gotek_retro_joy_a4.svg); sprawdź sześć otworów Ø3,4 mm i przepust przewodu przez panel oraz podstawkę. Płaski spód podstawki przylega od zewnątrz, przepustem na dole po prawej.
- Panel 04 nie ma wejścia USB Goteka ani otworów na jego przyciski. Przed cięciem ustal sposób podłączenia sterownika. Do obsługi nagiej płytki z boku wybierz wariant USB.
- Przymierz OLED 0,96″ do okna 28 × 15 mm i tuleję enkodera do otworu Ø7,5 mm.

### Elementy montażowe

- 5 mosiężnych tulei M3 WW × 5 mm. Kandydat do przymiarki: 5 śrub M3 × 5 mm od spodu. Potwierdź głębokość gwintów tulei.
- 10 podkładek nylonowych M3. Załóż 5 pod łby śrub od spodu dna i 5 na wierzchu PCB pod śruby lub przedłużenia.
- 5 śrub M3 × 4 mm od góry PCB w H1–H3, MT5 i MT6.
- 4 kolumny M3 × 66 mm o szerokości do 6 mm, 8 śrub M3 × 8 mm i 8 płaskich podkładek do obudowy.
- 4 gumowe nóżki min. 4 mm. Użyj śrub bez łba stożkowego.

### Kolejność montażu

1. Zmierz grubość arkusza. Zrób próbę połączenia na odpadzie (luz łączny 0,12 mm). Przy frezowaniu dodaj podcięcia narożników w CAM. Przymierz złącza do szablonów ścian 1:1.
2. Przymierz [dno 01 w skali 1:1](../../samples/ram_5mm_a3.svg). Przy RAM na P9 zmierz od spodu A600 do najniższego lutu lub elementu nad pełnym dnem. Wynik musi być mniejszy od zmierzonej wysokości tulei. Sprawdź [przekrój](../../renders/5mm/chip_ram_fit.svg), H3 przy CN14, gwinty obu śrub i przedłużeń 07. Przy oporze przerwij montaż.
3. Ułóż 01 nawiewem po prawej stronie bliżej frontu. Zamocuj tuleje 5 mm w H1–H3, MT5 i MT6. Jeśli używasz RAM, sprawdź osadzenie na P9 i prześwit przed dokręceniem PCB.
4. Przymierz PCB z panelami 03–05. Patrząc od frontu, zasilanie wypada po lewej. Sprawdź oba wtyki DE-9 we wspólnym oknie i wsuwanie karty PCMCIA. Przy typie III sprawdź też prowadnice i pełne osadzenie karty. Porównaj [wysokości otworów](../../CZYTAJTO.md#io). Przykręć PCB bez naprężania laminatu.
5. Przyłóż podstawkę GOTEK INTERNAL (Retro Joy) płaskim spodem od zewnątrz frontu 06, przepustem na dole po prawej. Dopasuj sześć otworów i sprawdź przejście przewodu przez panel oraz podstawkę na szablonie 1:1.
6. Jeśli montujesz USB Pistorm16 adapter, przykręć podstawę V7 od wewnątrz panelu 05 między tylną krawędzią a szczeliną PCMCIA. Włóż dwie nakrętki M3 w kieszenie i wkręć od zewnątrz dwie śruby M3×10 z podkładkami. Przymierz wtyk USB.
7. Załóż 05 na lewą stronę przy PCMCIA i 04 na prawą przy DE-9. Zazębiaj narożniki z 03 i 06 bez wyginania plexi. Wprowadź wypusty do szczelin 01, zachowując rant 8 mm. Przykręć kolumny 66 mm od spodu.
8. Jeśli wybrano sterowanie na pokrywie, osadź OLED i enkoder w 02. W przeciwnym razie osłoń otwory. Zostaw luz przewodów przy otwieraniu.
9. Wprowadź górne wypusty w szczeliny 02. Dokręć śruby kolumn na krzyż przez podkładki, bez ugięcia pokrywy. Przyklej nóżki z dala od nawiewu RAM.

## English

- **Chip RAM** — the 5 mm prototype fitted with RAM and no side walls. Check underside clearance for OpenAmiga rev. 1.
- Front 06 for GOTEK INTERNAL (Retro Joy). Print the [1:1 A4 template](../../samples/gotek_retro_joy_a4.svg); check the six Ø3.4 mm holes and cable path through the panel and tray. Fit the tray flat side against the outside, with its cable opening at bottom right.
- Panel 04 lacks Gotek USB and button access. Plan the controller connection before cutting. Choose the USB side for direct access to a bare Gotek board.
- Check the 0.96-inch OLED against the 28 × 15 mm window and the encoder bushing against the Ø7.5 mm hole.

### Hardware

- 5 brass M3 × 5 mm female–female spacers. Trial-fit 5 M3 × 5 mm screws from below. Confirm the spacer thread depth.
- 10 M3 nylon washers. Fit 5 under the screw heads below the base and 5 on top of the PCB under the screws or risers.
- 5 M3 × 4 mm screws on top of the PCB at H1–H3, MT5 and MT6.
- 4 M3 × 66 mm posts up to 6 mm wide, 8 M3 × 8 mm screws and 8 flat washers for the enclosure.
- 4 rubber feet at least 4 mm high. Use non-countersunk screws.

### Assembly sequence

1. Measure sheet thickness. Trial-fit a scrap joint (0.12 mm total clearance). Add internal corner relief in CAM for routing. Check connectors with 1:1 wall templates.
2. Check the [1:1 base template](../../samples/ram_5mm_a3.svg). With RAM on P9 measure from the A600 underside to the lowest joint or part above solid acrylic. Keep this below the measured spacer height. Check the [section](../../renders/5mm/chip_ram_fit.svg), H3 near CN14 and both screw and riser thread depths. Stop if the board binds.
3. Lay 01 with the vents towards the front right. Fit the 5 mm spacers at H1–H3, MT5 and MT6. If using RAM, check P9 seating and underside clearance before tightening the PCB.
4. Trial-fit the PCB with panels 03–05. Power is on the left when viewed from the front. Test both DE-9 plugs in the shared opening and insert a PCMCIA card. For Type III, also check the guides and full seating. Check the [opening heights](../../README.md#io). Secure the PCB without bending it.
5. Fit the GOTEK INTERNAL (Retro Joy) tray outside front 06 with its flat side against the panel and cable opening at bottom right. Align all six holes and check the cable path through the panel and tray on the 1:1 template.
6. For the USB Pistorm16 adapter, fit the V7 base inside panel 05 between the rear edge and the PCMCIA slot. Insert two M3 nuts in the pockets and install two M3×10 screws with washers from outside. Test the USB plug.
7. Fit 05 on the left at PCMCIA and 04 on the right at the DE-9 ports. Interlock the corners with 03 and 06 without bending the acrylic. Seat the tabs in 01 with an 8 mm rim. Fasten the 66 mm posts from below.
8. If the lid is the selected control location, fit the OLED and encoder in 02. Otherwise cover its openings. Leave cable slack for opening the lid.
9. Engage the upper tabs in 02. Tighten post screws diagonally with washers, without flexing the lid. Fit feet clear of the RAM vents.

[CZYTAJTO](../../CZYTAJTO.md) · [README](../../README.md)

DXF · [Licencja PL](../../LICENSE_PL.md) · [License EN](../../LICENSE)  |  Instrukcja / Guide · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
