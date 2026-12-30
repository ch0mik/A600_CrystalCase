# A600 · 3 mm · dystanse 5 mm / 5 mm spacers

[Polski](../CZYTAJTO.md) · [English](../README.md)

DXF · [Licencja PL](../LICENSE_PL.md) · [License EN](../LICENSE)  |  Instrukcja / Guide · [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)

**42 instrukcje montażu i 6 porównań.** Zestaw używa dystansów PCB M3 × 5 mm. Wybierz mocowanie, pokrywę, wiersz prawego boku i kolumnę frontu. Karty porównawcze pokazują wykluczone boki GTI. Nie zamawiaj ich do tej wersji.

**42 assembly guides and 6 comparisons.** This package uses M3 × 5 mm PCB spacers. Choose the fastening system, lid, right-side row and front column. Comparison cards show excluded GTI sides. Do not order them for GTI.

## GTI · Gotek wewnętrzny / Internal Gotek

[Finger only · GTI](finger_only/plain-de9-gti.md) · [M3 · GTI](m3/plain-de9-gti.md)

Gotek na nośniku 07, standardowy prawy bok 04 z dwoma DE-9, pokrywa bez otworów sterowania.  
Gotek on carrier 07, standard right side 04 with two DE-9 ports, lid without controls.

![GTI](views/finger_only-5mm-plain-de9-gti.svg)

## Wybór paneli / Panel selection

Zestawy opisują geometrię. Przed cięciem przymierz wyposażenie do szablonu 1:1.  
The kits describe panel geometry. Check your hardware against a 1:1 template before cutting.

## Gotek · dopasowanie / fit

FlashFloppy rozróżnia modele SFR według obudowy, PCB i mikrokontrolera. Nośnik z DXF jest projektowany pod nagą płytkę i ma regulację w osi X; nie jest uniwersalnym mocowaniem dla każdej rewizji ani obudowy. Przed cięciem sprawdź wymiary, otwory, położenie USB/przycisków i wysokość. Unikaj wariantów UFA, DU26/TU26, FDD-UDD U144K i SFRA619; modele z CH32F103 są nieobsługiwane.
FlashFloppy distinguishes SFR models by case, PCB and microcontroller. The DXF carrier is for a bare board and adjusts in X; it is not a universal mount for every revision or case. Check dimensions, holes, USB/button positions and height before cutting. Avoid UFA, DU26/TU26, FDD-UDD U144K and SFRA619 variants; CH32F103 models are unsupported.
[FlashFloppy · Gotek Models](https://github.com/keirf/FlashFloppy/wiki/Gotek-Models)

**Prześwit nad PCB** wynosi nominalnie 59,4 mm. Sprawdź, czy pod pokrywą zmieści się chłodzenie PiStorm i inne wysokie elementy.

**Nominal clearance from the PCB top to the inside of the lid** is 59.4 mm. Check that the PiStorm cooler and other tall parts fit.

**Chip RAM** · Przymiarka 5 mm z RAM bez ścianek powiodła się. Model OpenAmiga rev. 1 przewiduje kolizję z dnem. Zmierz swój moduł przed cięciem.

**Chip RAM** · The 5 mm test with RAM and no walls succeeded. The OpenAmiga rev. 1 model predicts base interference. Measure your module before cutting.

### finger_only · 02 · Wentylacja / Vented

| 04 ↓ / 06 → | LED | OLED | GTI | Retro Joy |
|---|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](finger_only/plain-de9-vent.md) | [Montaż / Build](finger_only/plain-de9-oled.md) | [Montaż / Build](finger_only/plain-de9-gti.md) | [Montaż / Build](finger_only/plain-de9-retro-joy.md) |
| DE-9 + Gotek USB | [Montaż / Build](finger_only/plain-usb-vent.md) | [Montaż / Build](finger_only/plain-usb-oled.md) | [Porównaj / Compare](finger_only/plain-usb-gti.md) | [Montaż / Build](finger_only/plain-usb-retro-joy.md) |

### finger_only · 02 · OLED + enkoder / OLED + encoder

| 04 ↓ / 06 → | LED | OLED | GTI | Retro Joy |
|---|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](finger_only/oled-de9-vent.md) | [Montaż / Build](finger_only/oled-de9-oled.md) | [Montaż / Build](finger_only/oled-de9-gti.md) | [Montaż / Build](finger_only/oled-de9-retro-joy.md) |
| DE-9 + Gotek USB | [Montaż / Build](finger_only/oled-usb-vent.md) | [Montaż / Build](finger_only/oled-usb-oled.md) | [Porównaj / Compare](finger_only/oled-usb-gti.md) | [Montaż / Build](finger_only/oled-usb-retro-joy.md) |

### finger_only · 02 · Dwie taśmy / Twin ribbons

| 04 ↓ / 06 → | LED | OLED | GTI | Retro Joy |
|---|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](finger_only/box-de9-vent.md) | [Montaż / Build](finger_only/box-de9-oled.md) | [Montaż / Build](finger_only/box-de9-gti.md) | [Montaż / Build](finger_only/box-de9-retro-joy.md) |
| DE-9 + Gotek USB | [Montaż / Build](finger_only/box-usb-vent.md) | [Montaż / Build](finger_only/box-usb-oled.md) | [Porównaj / Compare](finger_only/box-usb-gti.md) | [Montaż / Build](finger_only/box-usb-retro-joy.md) |

### m3 · 02 · Wentylacja / Vented

| 04 ↓ / 06 → | LED | OLED | GTI | Retro Joy |
|---|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](m3/plain-de9-vent.md) | [Montaż / Build](m3/plain-de9-oled.md) | [Montaż / Build](m3/plain-de9-gti.md) | [Montaż / Build](m3/plain-de9-retro-joy.md) |
| DE-9 + Gotek USB | [Montaż / Build](m3/plain-usb-vent.md) | [Montaż / Build](m3/plain-usb-oled.md) | [Porównaj / Compare](m3/plain-usb-gti.md) | [Montaż / Build](m3/plain-usb-retro-joy.md) |

### m3 · 02 · OLED + enkoder / OLED + encoder

| 04 ↓ / 06 → | LED | OLED | GTI | Retro Joy |
|---|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](m3/oled-de9-vent.md) | [Montaż / Build](m3/oled-de9-oled.md) | [Montaż / Build](m3/oled-de9-gti.md) | [Montaż / Build](m3/oled-de9-retro-joy.md) |
| DE-9 + Gotek USB | [Montaż / Build](m3/oled-usb-vent.md) | [Montaż / Build](m3/oled-usb-oled.md) | [Porównaj / Compare](m3/oled-usb-gti.md) | [Montaż / Build](m3/oled-usb-retro-joy.md) |

### m3 · 02 · Dwie taśmy / Twin ribbons

| 04 ↓ / 06 → | LED | OLED | GTI | Retro Joy |
|---|---|---|---|---|
| DE-9 (mysz i joystick) | [Montaż / Build](m3/box-de9-vent.md) | [Montaż / Build](m3/box-de9-oled.md) | [Montaż / Build](m3/box-de9-gti.md) | [Montaż / Build](m3/box-de9-retro-joy.md) |
| DE-9 + Gotek USB | [Montaż / Build](m3/box-usb-vent.md) | [Montaż / Build](m3/box-usb-oled.md) | [Porównaj / Compare](m3/box-usb-gti.md) | [Montaż / Build](m3/box-usb-retro-joy.md) |
