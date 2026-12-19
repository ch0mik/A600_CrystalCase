[← Katalog / Catalogue](../README.md) · [Polski](#polski) · [English](#english)

# A600 · 5 mm · m3 · oled-de9-gti

**Pokrywa / prawy bok / front** — OLED + enkoder / DE-9 (mysz i joystick) / GTI  
**Lid / right side / front** — OLED + encoder / DE-9 (mouse and joystick) / GTI

**345 × 222 × 72 mm** · PMMA 3 mm · Prototyp / Prototype

**Dystanse PCB / PCB spacers**: M3 × 5 mm

![A600 · 5 mm · m3 · oled-de9-gti](../views/m3-5mm-oled-de9-gti.svg)

Przód i prawy bok po lewej, tył i lewy bok po prawej. Poniżej kontury DXF.  
Front right on the left, rear left on the right. DXF profiles below.

## DXF · 1:1 · mm

Wytnij po jednej sztuce paneli 01–07. GTI wymaga nośnika 07.

Cut one each of panels 01–07. GTI requires carrier 07.

| # | Panel | DXF |
|---|---|---|
| 01 | Dno / Base | [01_bottom_m3_3mm.dxf](../../dxf/m3/01_bottom_m3_3mm.dxf) |
| 02 | Pokrywa / Lid | [02_top_gotek_oled_rotary_m3_3mm.dxf](../../dxf/m3/02_top_gotek_oled_rotary_m3_3mm.dxf) |
| 03 | Tył / Rear | [03_rear_io_3mm.dxf](../../dxf/5mm/common/03_rear_io_3mm.dxf) |
| 04 | Prawy bok / Right | [04_right_io_3mm.dxf](../../dxf/5mm/common/04_right_io_3mm.dxf) |
| 05 | Lewy bok / Left | [05_left_pcmcia_3mm.dxf](../../dxf/5mm/common/05_left_pcmcia_3mm.dxf) |
| 06 | Front / Front | [06_front_gotek_gti_3mm.dxf](../../dxf/common/06_front_gotek_gti_3mm.dxf) |
| 07 | Nośnik Goteka¹ (wymagany) / Gotek carrier¹ (required) | [gotek_carrier_3mm.dxf](../../dxf/common/gotek_carrier_3mm.dxf) |

## 05 · USB Pistorm16 adapter + PCMCIA

[Podstawa / Base (STL)](../../stl/usb_pistorm16_adapter/USB_Pistrom16_Bottom.stl) · [Pokrywa / Cover (STL)](../../stl/usb_pistorm16_adapter/USB_Pistorm16_Cap.stl)

| Od zewnątrz / Outside | Od środka / Inside |
|---|---|
| ![M3 + PCMCIA](../../renders/5mm/usb_pistorm16_adapter_outside.png) | ![Podstawa V7 / V7 bracket](../../renders/5mm/usb_pistorm16_adapter_inside.png) |

Bez pokrywy i modułu USB. / Lid and USB module omitted.

## Polski

- **Chip RAM** — przymiarka na tulejach 5 mm z RAM powiodła się bez ścianek. Dla modelu OpenAmiga rev. 1 sprawdź luz pod P9.
- GTI na froncie. Przymierz Guition JC3248W535C do szablonu 1:1. Rozstaw 85,6 × 52,5 mm, otwory Ø3,4 i przepust USB-C 7 × 13 mm są szacunkowe.
- Sterowanie GTI montujesz na froncie 06. Osłoń dodatkowe wycięcia w pokrywie 02.
- [Szablon A4 dla 06 i 07](../../samples/gti_a4.svg) wydrukuj w skali 100%. Sprawdź linijką odcinek 100 mm.
- ¹ Wewnętrzny Gotek wymaga nośnika 07 i boku DE-9. **Przed cięciem** sprawdź na szablonie rozstaw mocowań LCD, przejście wtyku przez 06 i miejsce na zgięcie przewodu przy Goteku. Pasowanie przewodu wymaga pomiaru.
- [Zalecany zestaw GTI](plain-de9-gti.md) pomija dodatkowe wycięcia. Ten wariant wybierz tylko wtedy, gdy są potrzebne.

### Elementy montażowe

- 5 mosiężnych tulei M3 WW × 5 mm. Kandydat do przymiarki: 5 śrub M3 × 5 mm od spodu. Potwierdź głębokość gwintów tulei.
- 10 podkładek nylonowych M3. Załóż 5 pod łby śrub od spodu dna i 5 na wierzchu PCB pod śruby lub przedłużenia.
- **Z nośnikiem 07** — 3 śruby M3 × 4 mm w H2, H3 i MT5 oraz 2 przedłużenia M3 męsko-żeńskie w H1 i MT6. Do 07 dodaj 2 śruby M3 i 2 podkładki. Dobierz 4 dystanse Goteka i śruby po przymiarce.
- 4 kolumny M3 × 66 mm o szerokości do 6 mm, 8 śrub M3 × 8 mm i 8 płaskich podkładek do obudowy.
- 4 gumowe nóżki min. 4 mm. Użyj śrub bez łba stożkowego.

### Kolejność montażu

1. Zmierz grubość arkusza. Zrób próbę połączenia na odpadzie (luz łączny 0,12 mm). Przy frezowaniu dodaj podcięcia narożników w CAM. Przymierz złącza do szablonów ścian 1:1.
2. Przymierz [dno 01 w skali 1:1](../../samples/ram_5mm_a3.svg). Przy RAM na P9 zmierz od spodu A600 do najniższego lutu lub elementu nad pełnym dnem. Wynik musi być mniejszy od zmierzonej wysokości tulei. Sprawdź [przekrój](../../renders/5mm/chip_ram_fit.svg), H3 przy CN14, gwinty obu śrub i przedłużeń 07. Przy oporze przerwij montaż.
3. Ułóż 01 nawiewem po prawej stronie bliżej frontu. Zamocuj tuleje 5 mm w H1–H3, MT5 i MT6. Jeśli używasz RAM, sprawdź osadzenie na P9 i prześwit przed dokręceniem PCB.
4. Przymierz PCB z panelami 03–05. Patrząc od frontu, zasilanie wypada po lewej. Sprawdź oba wtyki DE-9 we wspólnym oknie i wsuwanie karty PCMCIA. Przy typie III sprawdź też prowadnice i pełne osadzenie karty. Porównaj [wysokości otworów](../../CZYTAJTO.md#io). Przykręć PCB bez naprężania laminatu.
5. Ustaw Goteka elementami do góry na czterech dystansach w podłużnych otworach 07. Przyłóż 07 nad CN11 do przedłużeń H1 i MT6. Wkręć luźno dwie śruby M3 z podkładkami.
6. Przykręć ekran GTI od zewnątrz do 06, przeprowadź przewód przez przepust USB-C i poprowadź go wewnątrz do Goteka. Zostaw zapas na zgięcie wtyku.
7. Jeśli montujesz USB Pistorm16 adapter, przykręć podstawę V7 od wewnątrz panelu 05 między tylną krawędzią a szczeliną PCMCIA. Włóż dwie nakrętki M3 w kieszenie i wkręć od zewnątrz dwie śruby M3×10 z podkładkami. Przymierz wtyk USB.
8. Załóż 05 na lewą stronę przy PCMCIA i 04 na prawą przy DE-9. Zazębiaj narożniki z 03 i 06 bez wyginania plexi. Wprowadź wypusty do szczelin 01, zachowując rant 8 mm. Przykręć kolumny 66 mm od spodu.
9. Przymierz 02 z założonym bokiem DE-9 i przewodem podłączonym do Goteka i LCD. Między krawędzią 07 a bokiem jest 3 mm. Przy gnieździe skierowanym w prawo zmierz od lewej krawędzi dna 01 najdalszy punkt wtyku i zgiętego przewodu. Zapisz luz boczny (334 mm minus pomiar) i luz pod pokrywą (69 mm od spodu dna minus wysokość zestawu od tego samego poziomu). Oba muszą być dodatnie bez docisku. Sprawdź też przewód przy przepuście 06. Po udanej przymiarce zdejmij 02 i dokręć 07.
10. Ustaw 02 mniejszym polem wentylacji nad chłodzeniem po lewej stronie z tyłu.
11. Wprowadź górne wypusty w szczeliny 02. Dokręć śruby kolumn na krzyż przez podkładki, bez ugięcia pokrywy. Przyklej nóżki z dala od nawiewu RAM.

## English

- **Chip RAM** — the 5 mm prototype fitted with RAM and no side walls. Check underside clearance for OpenAmiga rev. 1.
- Front GTI. Check the Guition JC3248W535C on a 1:1 template. The 85.6 × 52.5 mm pattern, Ø3.4 holes and 7 × 13 mm USB-C opening are estimates.
- Use the GTI controls on front 06. Cover the extra openings in lid 02.
- Print the [A4 template for 06 and 07](../../samples/gti_a4.svg) at 100%. Check the 100 mm scale with a ruler.
- ¹ The internal Gotek requires carrier 07 and the DE-9 side. **Before cutting**, check the LCD mounting pattern, plug fit through 06 and room for the cable bend at the Gotek on a template. Cable clearance still needs measurement.
- The [recommended GTI kit](plain-de9-gti.md) omits extra openings. Choose this variant only if you need them.

### Hardware

- 5 brass M3 × 5 mm female–female spacers. Trial-fit 5 M3 × 5 mm screws from below. Confirm the spacer thread depth.
- 10 M3 nylon washers. Fit 5 under the screw heads below the base and 5 on top of the PCB under the screws or risers.
- **With carrier 07** — 3 M3 × 4 mm screws at H2, H3 and MT5 plus 2 male–female M3 risers at H1 and MT6. Add 2 M3 screws and 2 washers for 07. Size the 4 Gotek spacers and screws by trial fitting.
- 4 M3 × 66 mm posts up to 6 mm wide, 8 M3 × 8 mm screws and 8 flat washers for the enclosure.
- 4 rubber feet at least 4 mm high. Use non-countersunk screws.

### Assembly sequence

1. Measure sheet thickness. Trial-fit a scrap joint (0.12 mm total clearance). Add internal corner relief in CAM for routing. Check connectors with 1:1 wall templates.
2. Check the [1:1 base template](../../samples/ram_5mm_a3.svg). With RAM on P9 measure from the A600 underside to the lowest joint or part above solid acrylic. Keep this below the measured spacer height. Check the [section](../../renders/5mm/chip_ram_fit.svg), H3 near CN14 and both screw and riser thread depths. Stop if the board binds.
3. Lay 01 with the vents towards the front right. Fit the 5 mm spacers at H1–H3, MT5 and MT6. If using RAM, check P9 seating and underside clearance before tightening the PCB.
4. Trial-fit the PCB with panels 03–05. Power is on the left when viewed from the front. Test both DE-9 plugs in the shared opening and insert a PCMCIA card. For Type III, also check the guides and full seating. Check the [opening heights](../../README.md#io). Secure the PCB without bending it.
5. Fit the Gotek component side up on four spacers in the slots of 07. Place 07 above CN11 on the H1 and MT6 risers. Start both M3 screws with washers and leave them loose.
6. Mount the GTI screen on the outside of 06. Feed the cable through the USB-C opening and route it internally to the Gotek. Leave room for the plug and cable bend.
7. For the USB Pistorm16 adapter, fit the V7 base inside panel 05 between the rear edge and the PCMCIA slot. Insert two M3 nuts in the pockets and install two M3×10 screws with washers from outside. Test the USB plug.
8. Fit 05 on the left at PCMCIA and 04 on the right at the DE-9 ports. Interlock the corners with 03 and 06 without bending the acrylic. Seat the tabs in 01 with an 8 mm rim. Fasten the 66 mm posts from below.
9. Trial-fit 02 with the DE-9 side in place and the cable connected to the Gotek and LCD. The edge of 07 is 3 mm from the wall. For a right-facing socket, measure from the left edge of base 01 to the furthest point of the plug and bent cable. Record side clearance (334 mm minus that distance) and lid clearance (69 mm minus the assembly height measured from the underside of the base). Both must be positive without compression. Check cable fit at the opening in 06. Once everything clears, remove 02 and tighten 07.
10. Orient 02 with the smaller vent field over the cooler at the rear left.
11. Engage the upper tabs in 02. Tighten post screws diagonally with washers, without flexing the lid. Fit feet clear of the RAM vents.

[CZYTAJTO](../../CZYTAJTO.md) · [README](../../README.md)

DXF · [Licencja PL](../../LICENSE_PL.md) · [License EN](../../LICENSE)  |  Instrukcja / Guide · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
