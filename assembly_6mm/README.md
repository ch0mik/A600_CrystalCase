# A600 · 3 mm · dystanse 6 mm / 6 mm spacers

[Polski](../CZYTAJTO.md) · [English](../README.md) | Dystanse PCB / PCB spacers · **6 mm** · [12 mm](../assembly_12mm/README.md) · [18 mm](../assembly_18mm/README.md)

DXF · [Licencja PL](../LICENSE_PL.md) · [License EN](../LICENSE)  |  Instrukcja / Guide · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

**30 instrukcji montażu i 6 porównań.** Zestaw używa dystansów PCB M3 × 6 mm. Wybierz mocowanie, pokrywę, wiersz prawego boku i kolumnę frontu. Karty porównawcze pokazują wykluczone boki GTI. Nie zamawiaj ich do tej wersji.

**30 assembly guides and 6 comparisons.** This package uses M3 × 6 mm PCB spacers. Choose the fastening system, lid, right-side row and front column. Comparison cards show excluded GTI sides. Do not order them for GTI.

## GTI · Gotek wewnętrzny / Internal Gotek

[Finger only · GTI](finger_only/plain-de9-gti.md) · [M3 · GTI](m3/plain-de9-gti.md)

Gotek na nośniku 07, standardowy prawy bok 04 z dwoma DE-9, pokrywa bez otworów sterowania.  
Gotek on carrier 07, standard right side 04 with two DE-9 ports, lid without controls.

![GTI](views/finger_only-6mm-plain-de9-gti.svg)

## Wybór paneli / Panel selection

Zestawy opisują geometrię. Przed cięciem przymierz wyposażenie do szablonu 1:1.  
The kits describe panel geometry. Check your hardware against a 1:1 template before cutting.

## Gotek · dopasowanie / fit

FlashFloppy rozróżnia modele SFR według obudowy, PCB i mikrokontrolera. Nośnik z DXF jest projektowany pod nagą płytkę i ma regulację w osi X; nie jest uniwersalnym mocowaniem dla każdej rewizji ani obudowy. Przed cięciem sprawdź wymiary, otwory, położenie USB/przycisków i wysokość. Unikaj wariantów UFA, DU26/TU26, FDD-UDD U144K i SFRA619; modele z CH32F103 są nieobsługiwane.
FlashFloppy distinguishes SFR models by case, PCB and microcontroller. The DXF carrier is for a bare board and adjusts in X; it is not a universal mount for every revision or case. Check dimensions, holes, USB/button positions and height before cutting. Avoid UFA, DU26/TU26, FDD-UDD U144K and SFRA619 variants; CH32F103 models are unsupported.
[FlashFloppy · Gotek Models](https://github.com/keirf/FlashFloppy/wiki/Gotek-Models)

**Prześwit nad PCB** wynosi nominalnie 58,4 mm dla 6 mm, 52,4 mm przy dystansach 12 mm i 46,4 mm przy dystansach 18 mm. Sprawdź, czy pod pokrywą zmieści się chłodzenie PiStorm i inne wysokie elementy.

**Nominal clearance from the PCB top to the inside of the lid** is 58.4 mm with 6 mm spacers, 52.4 mm with 12 mm spacers and 46.4 mm with 18 mm spacers. Check that the PiStorm cooler and other tall parts fit.

**Chip RAM · przymiarka wymagana.** OpenAmiga rev. 1 koliduje z wentylowanym dnem przy tulejach 6 mm. Przymierz równe podkładki i sprawdź I/O lub wybierz 12 albo 18 mm. Płytka Sordan ma obrys katalogowy 89 × 48 × 10 mm. Przymierz ją na P9 do szablonu 1:1 przed cięciem. PiggyBackNot v2 ma inny układ i wymaga pomiaru strony zwróconej do dna.
**Chip RAM · trial fit required.** OpenAmiga rev. 1 interferes with the vented base at 6 mm. Trial-fit equal shims and check I/O or choose 12 or 18 mm. Sordan lists the board as 89 × 48 × 10 mm. Check it on P9 against a 1:1 template before cutting. PiggyBackNot v2 uses a different layout and its underside must be measured.

### finger_only · 02 · Wentylacja / Vented

| 04 ↓ / 06 → | LED | OLED | GTI |
|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](finger_only/plain-de9-vent.md) | [Montaż / Build](finger_only/plain-de9-oled.md) | [Montaż / Build](finger_only/plain-de9-gti.md) |
| DE-9 + Gotek USB | [Montaż / Build](finger_only/plain-usb-vent.md) | [Montaż / Build](finger_only/plain-usb-oled.md) | [Porównaj / Compare](finger_only/plain-usb-gti.md) |

### finger_only · 02 · OLED + enkoder / OLED + encoder

| 04 ↓ / 06 → | LED | OLED | GTI |
|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](finger_only/oled-de9-vent.md) | [Montaż / Build](finger_only/oled-de9-oled.md) | [Montaż / Build](finger_only/oled-de9-gti.md) |
| DE-9 + Gotek USB | [Montaż / Build](finger_only/oled-usb-vent.md) | [Montaż / Build](finger_only/oled-usb-oled.md) | [Porównaj / Compare](finger_only/oled-usb-gti.md) |

### finger_only · 02 · Dwie taśmy / Twin ribbons

| 04 ↓ / 06 → | LED | OLED | GTI |
|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](finger_only/box-de9-vent.md) | [Montaż / Build](finger_only/box-de9-oled.md) | [Montaż / Build](finger_only/box-de9-gti.md) |
| DE-9 + Gotek USB | [Montaż / Build](finger_only/box-usb-vent.md) | [Montaż / Build](finger_only/box-usb-oled.md) | [Porównaj / Compare](finger_only/box-usb-gti.md) |

### m3 · 02 · Wentylacja / Vented

| 04 ↓ / 06 → | LED | OLED | GTI |
|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](m3/plain-de9-vent.md) | [Montaż / Build](m3/plain-de9-oled.md) | [Montaż / Build](m3/plain-de9-gti.md) |
| DE-9 + Gotek USB | [Montaż / Build](m3/plain-usb-vent.md) | [Montaż / Build](m3/plain-usb-oled.md) | [Porównaj / Compare](m3/plain-usb-gti.md) |

### m3 · 02 · OLED + enkoder / OLED + encoder

| 04 ↓ / 06 → | LED | OLED | GTI |
|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](m3/oled-de9-vent.md) | [Montaż / Build](m3/oled-de9-oled.md) | [Montaż / Build](m3/oled-de9-gti.md) |
| DE-9 + Gotek USB | [Montaż / Build](m3/oled-usb-vent.md) | [Montaż / Build](m3/oled-usb-oled.md) | [Porównaj / Compare](m3/oled-usb-gti.md) |

### m3 · 02 · Dwie taśmy / Twin ribbons

| 04 ↓ / 06 → | LED | OLED | GTI |
|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](m3/box-de9-vent.md) | [Montaż / Build](m3/box-de9-oled.md) | [Montaż / Build](m3/box-de9-gti.md) |
| DE-9 + Gotek USB | [Montaż / Build](m3/box-usb-vent.md) | [Montaż / Build](m3/box-usb-oled.md) | [Porównaj / Compare](m3/box-usb-gti.md) |
