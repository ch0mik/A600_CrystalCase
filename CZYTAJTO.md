# Obudowa plexi A600Reborn + PiStorm16 CM4

[English version](README.md)

<p align="center">
  <a href="https://www.youtube.com/watch?v=OgmVV87s8YA">
    <img src="https://i.ytimg.com/vi/OgmVV87s8YA/hqdefault.jpg" alt="Obejrzyj film na YouTube" width="480"><br>
    <strong>▶ Obejrzyj na YouTube</strong>
  </a>
</p>

**Bezpłatnie do użytku niekomercyjnego.** Możesz zlecić firmie odpłatne cięcie na własny użytek. Produkcja komercyjna i odsprzedaż wymagają uprzedniej pisemnej zgody. [Licencja po polsku](LICENSE_PL.md) · [Tekst angielski](LICENSE)

**[Katalog 5 mm](assembly_5mm/README.md)** · 30 instrukcji i 6 porównań GTI.
Dla GTI z wewnętrznym Gotekiem wybierz bok DE-9.

Zestaw płaskich paneli CNC dla płyty Amiga 600 zgodnej z projektem
[A600Reborn](https://github.com/istedman/A600Reborn), PiStorm16/CM4 z aktywnym
chłodzeniem, dolnego rozszerzenia 1 MB Chip RAM oraz FrameThrower 600. Wyjście
obrazu stanowi pełnowymiarowe HDMI na taśmie i uchwycie montowanym w miejscu
modulatora RF.

> **Zastrzeżenie:** To eksperymentalny, niezweryfikowany projekt mechaniczny.
> Nie odpowiadam za uszkodzenie sprzętu, utratę danych, obrażenia ani inne
> szkody powstałe podczas wykonania, montażu lub użytkowania. Wykonujesz i
> używasz go wyłącznie na własne ryzyko. Przed włączeniem zasilania samodzielnie
> sprawdź wszystkie wymiary, luzy, połączenia oraz polaryzację zasilania.

> **Status: prototyp mechaniczny.** Wykonaną obudowę przymierzono z płytą
> główną A600; spasowanie paneli, położenie złączy i zamknięcie pokrywy
> potwierdzono. Geometria płyty i złączy pochodzi z KiCad, ale uchwyt HDMI,
> Gotek Ami64 i konkretne chłodzenie CM4 nie mają publicznych rysunków
> wykonawczych. Przed cięciem docelowej plexi wykonaj próbny panel I/O z HDF
> lub kartonu 1 mm i sprawdź wymiary opisane niżej.

## Licencja

[A600 CrystalCase Non-Commercial Hardware License v1.0](LICENSE_PL.md) obejmuje własny projekt obudowy, pliki DXF, skrypty ForemkaCAD i programy w Pythonie. Możesz je modyfikować i udostępniać niekomercyjnie. Podaj autorstwo, dołącz licencję i opisz zmiany wraz z datami. Modyfikacje udostępniaj na tych samych warunkach.

Jeśli zlecasz wykonanie obudowy na własny użytek, przekaż firmie wybrane DXF i kopię pliku [LICENSE](LICENSE). Punkt 4 pozwala wykonawcy pobrać opłatę za realizację Twojego zamówienia. W sprawie zgody komercyjnej skontaktuj się z autorem przez to repozytorium.

Własna dokumentacja i ilustracje są dostępne na licencji [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pl). Cudze materiały zachowują własne warunki. Dotyczy to m.in. [projektu OpenAmiga600RamExpansion autorstwa SukkoPery](https://github.com/SukkoPera/OpenAmiga600RamExpansion#license) na licencji CERN OHL v1.2.

Oba [modele STL adaptera USB Pistorm16](stl/usb_pistorm16_adapter/) stworzył autor CrystalCase. Model dolnej obudowy Amigi 600 `uploads_files_3116956_A-600_Bot.STL` pochodzi od innego autora i służył lokalnie do pomiarów. Repozytorium nie zawiera tego modelu ani rysunku jego przekroju. Licencja CrystalCase nie obejmuje tego modelu.

## Zawartość repozytorium

```text
.
├── dxf/                 pliki DXF do cięcia w skali 1:1
│   ├── 5mm/common/     ściany I/O dla dystansów 5 mm
│   ├── common/          wspólne fronty i nośnik Goteka
│   ├── finger_only/     dna i pokrywy z połączeniami palcowymi
│   └── m3/              dna i pokrywy z otworami na kolumny M3
├── assembly_5mm/       instrukcje dla dystansów 5 mm
├── samples/             szablon GTI i próbka RCA
├── scripts/
│   ├── generate_guides.py   generator kart i szablonu GTI
│   ├── generate_dxf.py      parametryczny generator bez zależności zewnętrznych
│   └── visualize_assembly.py deterministyczny rzut 3D z DXF i KiCad
├── renders/             wspólny schemat paneli
│   └── 5mm/            widoki dla dystansów 5 mm
├── .gitignore
├── LICENSE
├── LICENSE_PL.md
├── README.md            dokumentacja angielska
└── CZYTAJTO.md          dokumentacja polska
```

Gotowe pliki DXF można wysłać do cięcia bez instalowania Pythona.
Po zmianie parametrów uruchom poniższe polecenia z katalogu głównego projektu.

```powershell
python -B scripts/generate_dxf.py
python -B scripts/generate_guides.py
```

### Złożenie w ForemkaCAD · finger_only + GTI

Skrypt paneli pokazuje zamkniętą obudowę. Model przymiarki zawiera elektronikę i ma zdjętą pokrywę.

Aby odtworzyć złożenie, uruchom skrypt wybranego wariantu w pustym projekcie.

#### Dystanse 5 mm

[Skrypt ForemkaCAD](renders/5mm/finger_only_gti.foremka) · [Rysunek złożenia](assembly_5mm/views/finger_only-5mm-plain-de9-gti.svg) · [Szablon I/O A3](samples/io_5mm_a3.svg)

[ForemkaCAD · A600Reborn + 1 MB Chip RAM](renders/5mm/A600Reborn_1MB_5mm.fmk) · [I/O](renders/5mm/fit_rear.jpg) · [DE-9](renders/5mm/fit_de9.jpg) · [PCMCIA](renders/5mm/fit_pcmcia.jpg)

W [modelu przymiarki](renders/5mm/A600Reborn_IO.foremka) wysokości i czoła gniazd są przybliżone. Foremka pokazuje 1,06 mm luzu pod oboma DE-9 i 1 mm nad wzorcem karty PCMCIA typu III. Przy gniazdach RCA Ø8 mm model pokazuje 0,63 mm luzu przy audio i 0,80 mm przy Composite. Pod czołem gniazda zasilania CN8 pozostaje 1 mm luzu, a między korpusem i panelem 0,47 mm. Zweryfikuj te miejsca na szablonie A3 przed cięciem.

Do odtworzenia przymiarki użyj Pythona z Shapely 2 oraz obu projektów KiCad.

```powershell
python scripts/simulate_io.py C:\tmp\A600Reborn\A600_Svideo_Working\KiCAD\Amiga600.kicad_pcb C:\tmp\OpenAmiga600RamExpansion\OpenAmiga600RamExpansion.kicad_pcb
python scripts/validate_5mm.py
```

![A600Reborn + 1 MB](renders/5mm/fit_iso.jpg)

### Wariant M3 z płytą główną

Oba widoki wariantu M3 można odtworzyć z DXF i KiCada poleceniem:

```powershell
python -B scripts/visualize_assembly.py --pcb C:\ścieżka\do\Amiga600.kicad_pcb --standoff 5
```

[5 mm · M3 ↘](renders/5mm/assembly_front-right.svg) · [5 mm · M3 ↖](renders/5mm/assembly_rear-left.svg)

Widoki M3 pokazują front GTI i standardowy bok DE-9. Obrys płyty, otwory
montażowe i obrysy elementów pochodzą z KiCada. Wysokość nośnika 07 jest
poglądowa. Przed cięciem sprawdź, czy pod pokrywą zmieszczą się Gotek,
chłodzenie PiStorm i przewody.

Dla **frontu OLED z enkoderem i bocznym USB** zobacz rysunki z DXF oraz
instrukcje montażu dla dystansów [5 mm](assembly_5mm/m3/plain-usb-oled.md).

## Pliki do produkcji

Wybierz dno i pokrywę z jednego katalogu montażowego. Ściany 03–05 są w katalogu `dxf/5mm/common/`. GTI wymaga 07. Przy boku USB wytnij 07 tylko do montażu płytki Goteka nad CN11. Zobacz [pomiary mocowań PCB](#mocowanie-pcb).

| Katalog | Zawartość | Pliki |
|---|---|---:|
| [`dxf/finger_only/`](dxf/finger_only/) | Dno i góra 329 × 206 mm na połączenia palcowe | 4 |
| [`dxf/m3/`](dxf/m3/) | Dno i góra 345 × 222 mm ze szczelinami na wypusty i otworami na kolumny M3 | 4 |
| [`dxf/common/`](dxf/common/) | Wspólne fronty i nośnik Goteka | 5 |
| [`dxf/5mm/common/`](dxf/5mm/common/) | Ściany 03–05 dla 5 mm | 4 |

![Widok rozstrzelony obudowy z prefiksami paneli 01 do 06](renders/panel-prefixes.svg)

[Oba złożenia w ForemkaCAD](renders/panel-prefixes.foremka) · Uruchom skrypt w pustym projekcie. Obie wersje mają wentylowaną pokrywę, standardowy bok DE-9 i wentylowany front z otworami na diody. Aby odtworzyć SVG i skrypt CAD z plików DXF, uruchom `python -B scripts/generate_panel_prefixes.py`.

**01** Dno | **02** Góra | **03** Tył | **04** Prawy bok | **05** Lewy bok | **06** Front

Numery na schemacie odpowiadają prefiksom `01`–`06`. Lewy i prawy bok
są określone z perspektywy osoby stojącej przed frontem.

Dostępne elementy:

- `01_bottom_*_3mm.dxf` — dno, pięć punktów montażowych PCB i nawiew pod RAM;
- `02_top_*_3mm.dxf` — góra, nawiew PiStorm16 i wylot po przeciwnej stronie;
- `02_top_gotek_oled_rotary_*_3mm.dxf` — góra z OLED-em 0,96 cala,
  enkoderem i diodą aktywności;
- `02_top_gotek_external_box_*_3mm.dxf` — góra z dwoma przepustami taśm,
  zgodna z zewnętrznym pudełkiem dostarczanym przez Ami64;
- `03_rear_io_3mm.dxf` — zasilanie, HDMI, composite, RGB, audio, serial,
  parallel i external floppy; każdy tylny D-sub ma jeden wspólny kontur
  gniazda i uszu śrub;
- `04_right_io_3mm.dxf` — wspólne okno 64 × 13 mm dla myszy i joysticka DE-9.
- `04_right_io_gotek_usb_3mm.dxf` — panel Goteka z USB-A w tylnej strefie
  oraz dwoma otworami 6,5 mm na przyciski sterujące;
  środki leżą 43 mm nad dolną krawędzią. Pozycje wzdłuż boku zależą od modelu.
- `05_left_pcmcia_3mm.dxf` — PCMCIA i USB Pistorm16 adapter (V7).
- `06_front_3mm.dxf` — front z wentylacją i dwiema diodami 3 mm;
- [06_front_gotek_retro_joy_3mm.dxf](dxf/common/06_front_gotek_retro_joy_3mm.dxf) — zamiennik frontu 06 dla obu wersji obudowy. Przyłóż płaski spód `GOTEK INTERNAL (Retro Joy)` od zewnątrz, przepustem na dole po prawej. Na [szablonie A4 1:1](samples/gotek_retro_joy_a4.svg) sprawdź sześć otworów Ø3,4 mm i przejście przewodu przez oba elementy. Przepust w panelu ma 9,6 × 5,6 mm, a w podstawce jest węższy.
- `06_front_gotek_oled_rotary_3mm.dxf` — front z OLED-em 0,96 cala i
  enkoderem;
- `06_front_gotek_gti_3mm.dxf` — prototyp frontu z ekranem dotykowym
  Guition JC3248W535C do [Gotek Touchscreen Interface](https://github.com/mesarim/Gotek-Touchscreen-interface).
  Panel ma pionowy przepust USB-C 7 × 13 mm naprzeciw gniazda z tyłu modułu
  i cztery otwory przelotowe Ø3,4 mm. Rozstaw 85,6 × 52,5 mm i położenie
  gniazda oszacowano ze zdjęcia. Przed cięciem sprawdź rozstaw tulei,
  średnicę śrub oraz prześwit dla wtyku na swoim egzemplarzu.
  Geometrię można skorygować parametrami `GTI_*` w generatorze.
- `gotek_carrier_3mm.dxf` — regulowany nośnik nagiej płytki PCB Goteka.

DXF jest w formacie ASCII AutoCAD R12, jednostki: **mm**, skala **1:1**. Każdy
plik produkcyjny zawiera wyłącznie zamknięte kontury na warstwie `CUT`. Nie ma
kompensacji średnicy frezu — operator CAM powinien ustawić ją po właściwej
stronie konturu.

Wszystkie otwory Ø3,4 mm pod M3 są **otworami przelotowymi**, a nie gwintami.
Plexi nie utrzyma pewnie gwintu M3. Należy stosować gwintowane dystanse
metalowe/nylonowe i podkładki. Nie wolno wkręcać M3 bezpośrednio w plexi ani
wykonywać pogłębień pod łeb stożkowy.

## Wymiary i montaż

W obu rodzinach sześć paneli ma grubość 3 mm. Obrys ścian wynosi 329 × 206 mm, a wysokość obudowy 72 mm.

| Rodzina | Dno i pokrywa | Mocowanie |
|---|---|---|
| `finger_only` | 329 × 206 mm | Palce na obwodzie, bez kolumn obudowy |
| `m3` | 345 × 222 mm | Rant 8 mm, szczeliny na wypusty i cztery kolumny M3 × 66 mm |

Obie rodziny wymagają pięciu tulei PCB w H1–H3, MT5 i MT6. Wybierz komplet ścian zgodny z długością tulei. Wysokości licz od spodu dna.

<a id="io"></a>

### Wysokości otworów I/O

| Otwór | Szerokość × wysokość (mm) | Oś przy 5 mm |
|---|---:| ---: |
| Zasilanie | 18,2 × 20,6 | 20,90 |
| HDMI w miejscu RF | 25 × 14 | 16,70 |
| Composite | 11,5 × 13,5 | 17,55 |
| RGB DB23 | 48,4 × 16,2 | 16,80 |
| Zewnętrzna stacja DB23 | 50 × 16,2 | 16,80 |
| Wspólne okno audio RCA | 24 × 14 | 17,90 |
| Serial i parallel DB25 | 53 × 16,2 | 16,80 |
| Wspólne okno DE-9 | 64 × 13 | 16,70 |
| PCMCIA | 64 × 13 | 16,10 |
| USB Pistorm16 adapter | 20 × 11 | 36,00 |
| Mocowanie V7 | 2 × Ø3,4 w rozstawie 40 | 36,00 |


Wysokości osi licz od spodu dna. Dno 3 mm i tuleje 5 mm dają 8 mm do spodu PCB. Przy laminacie 1,6 mm zostaje 59,4 mm nad płytą. Położenie pionowe otworów oszacowano na podstawie repliki `A-600_Bot.STL`.

Wzorzec [karty typu III](https://literature.rockwellautomation.com/idc/groups/literature/documents/in/1784-in029_-en-p.pdf#page=16) ma przy panelu 05 przekrój 54 × 10,5 mm. W modelu dodatkowe 5,5 mm grubości znajduje się nad wzorcem typu II przy ściance. Zostaje 1,5 mm luzu od dołu i 1 mm od góry. Przed cięciem sprawdź kartę w prowadnicach i złączu A600.

### USB Pistorm16 adapter

Do wersji V7 wydrukuj jedną [podstawę (STL)](stl/usb_pistorm16_adapter/USB_Pistrom16_Bottom.stl) i jedną [pokrywę (STL)](stl/usb_pistorm16_adapter/USB_Pistorm16_Cap.stl).

| Od zewnątrz · panel 05 | Od środka · podstawa V7 |
|---|---|
| ![Okno USB i dwie śruby M3 za szczeliną PCMCIA](renders/5mm/usb_pistorm16_adapter_outside.png) | ![Podstawa V7 z nakrętkami w kieszeniach](renders/5mm/usb_pistorm16_adapter_inside.png) |

Przyłóż pomarańczową podstawę do panelu 05 od środka, otwartą stroną do góry. Osadź dwie nakrętki M3 w kieszeniach i wkręć od zewnątrz dwie śruby M3×10 z podkładkami. Środek USB leży 48,9125 mm od tylnej krawędzi, w połowie odległości do szczeliny PCMCIA. Osie obu śrub i USB są na wysokości 36 mm od spodu obudowy. Widoki pokazują podstawę bez pokrywy i modułu USB. Śruby i nakrętki są uproszczone.

[Szablon A3 paneli 03–05](samples/io_5mm_a3.svg) drukuj w skali 100%. Sprawdź odcinek 100 mm i oba wtyki DE-9 jednocześnie.

Przymierz chłodzenie PiStorm, CM4 i przewody przed zamknięciem obudowy.

Nie użyto MT1–MT4: na PCB są to szczeliny 3,75 × 1,50 mm, a nie otwory pod
M3. MT7 nie ma przewiercenia. Pięć zastosowanych punktów daje stabilne podparcie
bez przerabiania płyty.

### Mocowanie PCB

Współrzędne otworów w milimetrach pochodzą z `Amiga600.kicad_pcb` projektu A600Reborn. Dla porównania podano położenie słupków w replice `uploads_files_3116956_A-600_Bot.STL`.

| Punkt | STL X, Z (mm) | KiCad X, Y (mm) | finger_only (mm) | M3 (mm) |
|---|---|---|---|---|
| H1 | — | 311.912, 22.352 | 317.912, 28.352 | 325.912, 36.352 |
| H2 | — | 5.080, 188.976 | 11.080, 194.976 | 19.080, 202.976 |
| H3 | — | 282.956, 150.622 | 288.956, 156.622 | 296.956, 164.622 |
| MT5 | 177.5, 205.0 | 158.496, 187.960 | 164.496, 193.960 | 172.496, 201.960 |
| MT6 | 293.4, 113.7 | 274.066, 96.393 | 280.066, 102.393 | 288.066, 110.393 |

Przekrój dna na Y = 5,13 mm pokazuje dwa słupki Ø6 z otworami Ø2,2 mm. Przypisanie do MT5 i MT6 wynika z ich położenia. Rozstaw wynosi 147,542 mm w replice i 147,448 mm w A600Reborn. Przy wyrównaniu osi i nałożeniu MT5 różnica pozycji MT6 wynosi 0,33 mm w X i 0,267 mm w kierunku frontu. Dla H1–H3 nie zidentyfikowałem odpowiedników w STL. W obu dnach DXF osie pięciu otworów odpowiadają KiCadowi z przesunięciem o 6 mm w obu osiach dla finger_only i 14 mm dla M3.

### Przymiarka GTI

Do GTI użyj [nośnika 07](dxf/common/gotek_carrier_3mm.dxf) i boku DE-9. Wydrukuj [szablon GTI na A4](samples/gti_a4.svg) w skali 100% bez dopasowania do strony. Zmierz odcinek kontrolny 100 mm. Arkusz pokazuje prawą część frontu 06 i cały nośnik 07. Uwzględnij grubość plexi 3 mm przy przymiarce wtyku.

**Do potwierdzenia na rzeczywistych częściach.** Sprawdź rozstaw mocowań LCD i przejście wtyku przez panel 06. Przy podłączonym przewodzie zmierz jego najdalszy punkt wraz z wtykiem od lewej krawędzi dna (X) oraz wysokość całego zestawu od spodu dna (Z). Luz boczny wynosi `326 − X` dla `finger_only` lub `334 − X` dla M3. Luz pod pokrywą wynosi `69 − Z`. Oba wyniki w mm muszą być dodatnie bez docisku. Powtórz przymiarkę po zmianie dystansów.

## Połączenia finger-joint i montaż M3

Docelowa konstrukcja jest wzorowana na
[obudowie BRAMBLE Pi](https://www.tindie.com/products/Nick/bramble-pi-raspberry-pi-case/).
Sąsiednie ściany łączą się komplementarnymi palcami. W wersji `m3` wypusty na
ich górnej i dolnej krawędzi wchodzą w szczeliny pokrywy i dna, a cztery
kolumny M3 dociskają cały zespół. W wersji `finger_only` szczeliny i kolumny
zastępują komplementarne palce na obwodzie góry i dna. Zachowano wszystkie
otwory I/O oraz zwykłe i oba warianty Goteka.

Wszystkie ściany, łącznie z tylną, są przeznaczone na arkusz **3 mm**. Palce
mają około 16 mm szerokości, a generator dodaje 0,12 mm całkowitego luzu na
parę palec–wycięcie (`SIMPLE_FINGER_CLEARANCE`). Jest to wartość startowa:
przed cięciem kompletu wykonaj próbę na kilku palcach z tego samego arkusza i
dopasuj luz do rzeczywistego kerfu. Ostre narożniki są przeznaczone przede
wszystkim do lasera; przy frezowaniu trzeba dodać dog-bones w CAM.

Orientacja panelu tylnego jest podana względem użytkownika stojącego przed
Amigą: gniazdo zasilania znajduje się po lewej stronie (mała współrzędna X).

### Wariant Gotek Ami64 OLED + Rotary

Aktualny układ używa paneli `01`, `02_top`, `04_right_io_gotek_usb`, `06_front_gotek_oled_rotary` i nośnika `gotek_carrier`. Nośnik
Goteka znajduje się nad złączem floppy CN11 w prawym tylnym obszarze płyty.
Jest przykręcony na dłuższych nylonowych dystansach współosiowych z punktami
montażowymi motherboardu H1 i MT6; pokrywa i dno nie dostają osobnych otworów.
OLED 0,96 cala oraz enkoder są zamontowane w prawej części panelu przedniego.

Okno OLED ma 28 × 15 mm, a otwór tulei enkodera 7,5 mm. Panel `04_right_io_gotek_usb` ma na
prawym boku, między tyłem a gniazdami DE-9, otwór USB-A 16,5 × 8,5 mm i dwa
otwory 6,5 mm na przyciski. Nośnik 120 × 95 mm jest osobnym elementem wycinanym
laserowo dla **nagiej płytki Goteka, bez fabrycznej obudowy**, pokazanej na
[podanym zdjęciu produktu](https://www.simulant.uk/shop/image/cache/catalog/Product%20Images/RETRO/amiga/amiga1200-gotek-full-kit-750x750.jpg).
Płytkę należy zamontować elementami do góry na czterech nylonowych dystansach
M3, kierując USB i oba przyciski ku prawej ścianie. Cztery podłużne otwory
pozwalają korygować rozstaw w osi X, a dwa otwory nośnika pokrywają się z osiami
H1 i MT6 płyty głównej. Zdjęcie produktu nie ma skali, a producent nie publikuje
rysunku wykonawczego, dlatego przed CNC trzeba zmierzyć rzeczywisty rozstaw
otworów PCB, środki złączy, całkowitą wysokość oraz prześwit nad płytą. W razie
potrzeby należy zmienić parametry `GOTEK_*` w `scripts/generate_dxf.py`.

FlashFloppy obsługuje większość Goteków SFR z 34-pinowym złączem, ale istnieją
różne warianty PCB, obudów i mikrokontrolerów. Regulowany nośnik jest do nagiej
płytki, bez fabrycznej obudowy, i nie pasuje uniwersalnie do każdej rewizji.
Przed użyciem sprawdź model, rozstaw otworów, pozycję USB/przycisków i wysokość.
Przewodnik zaleca unikać UFA, DU26/TU26, FDD-UDD U144K i SFRA619; modele z
CH32F103 są nieobsługiwane. Zobacz
[przewodnik modeli Gotek FlashFloppy](https://github.com/keirf/FlashFloppy/wiki/Gotek-Models).

Płyty wystają po 8 mm poza każdą ścianę. Szczeliny ustawiają zespół ścian
329 × 206 mm centralnie, a cztery kolumny M3 znajdują się poza ścianami i
obrysem płyty głównej. Stosować łby walcowe lub soczewkowe i płaskie
podkładki; nie pogłębiać otworów ani nie dokręcać plexi na siłę. Przed montażem
końcowym złożyć całość na sucho i sprawdzić miejsce na wtyki D-sub.

## BOM mechaniczny

Lista dotyczy zalecanych płyt `*_m3_3mm.dxf`: góry i dna 345 × 222 mm, ścian
finger-joint, czterech zewnętrznych kolumn oraz płyty głównej 5 mm nad dnem.
Przy płytach `finger_only` należy pominąć elementy z sekcji połączenia góry z
dnem.

### Połączenie góry z dnem

| Liczba | Element | Wymagania / uwagi |
|---:|---|---|
| 4 | Dystans gwintowany żeński–żeński M3 × 66 mm | Aluminium lub mosiądz, korpus maks. 6 mm. Jest to wolna odległość między dwiema płytami 3 mm w obudowie o wysokości 72 mm. |
| 8 | Śruba M3 × 8 mm | Łeb walcowy albo soczewkowy; po jednej od góry i od spodu każdej kolumny. Bez łba stożkowego. |
| 8 | Podkładka płaska M3 | Tworzywo lub metal, średnica zewnętrzna 7–8 mm; zawsze pomiędzy łbem śruby a plexi. |
| 4 | Nóżka gumowa, wysokość co najmniej 4 mm | Zapewnia odstęp dla dolnych łbów śrub i ogranicza przenoszenie drgań. |

Alternatywa dla gotowych dystansów: cztery odcinki pręta gwintowanego M3,
cztery gładkie tuleje 66 mm o średnicy wewnętrznej co najmniej 3,2 mm, osiem
nakrętek kołpakowych M3 oraz osiem podkładek M3. Pręt należy dociąć po próbnym
złożeniu; nie może wystawać do wnętrza obudowy.

### Montaż płyty głównej

W punktach H1–H3, MT5 i MT6 użyj pięciu jednakowych mosiężnych tulei M3 WW. Dobierz do nich instrukcję i ściany 03–05.

| Tuleje PCB | Instrukcje montażu | Ściany 03–05 | Oś USB Goteka od spodu dna |
|---|---|---|---|
| M3 × 5 mm | [assembly_5mm](assembly_5mm/README.md) | [dxf/5mm](dxf/5mm/common/) | 43 mm |

Przymierz śruby z podkładkami. Bez podkładek w tuleję wchodzi 2 + 2,4 = 4,4 mm gwintu. Sprawdź długość trzpieni 07 i lut CN14 przy H3.

| Liczba | Element | Wymagania / uwagi |
|---:|---|---|
| 5 | Śruba M3 × 5 mm | Od spodu dna, przez podkładkę, do tulei. |
| 3 / 5 | Śruba M3 × 4 mm | Użyj trzech z nośnikiem 07, zastępując śruby w H1 i MT6 przedłużeniami. Bez nośnika użyj pięciu. |
| 10 | Podkładka nylonowa M3 | Pięć pod łbami śrub od spodu dna, pięć nad PCB pod łbami śrub lub przedłużeń. Izoluj MT5 i MT6. |

Przy nośniku 07 zastąp górne śruby H1 i MT6 przedłużeniami męsko-żeńskimi.

Nie kupować wkrętów samogwintujących do plexi ani śrub z łbem stożkowym.
Długość 66 mm mierzy się pomiędzy wewnętrznymi powierzchniami płyt; po dodaniu
dwóch płyt 3 mm całkowita wysokość wynosi 72 mm. Jeżeli dokładny dystans
żeński–żeński 66 mm nie jest dostępny, użyć pręta gwintowanego M3 w gładkiej
tulei 66 mm. Mocowania nośnika Goteka należy dobrać dopiero po pomiarze
rzeczywistej płytki i jej wysokości nad A600Reborn.

## OpenAmiga600RamExpansion · 1 MB Chip RAM

**Przymiarka na tulejach 5 mm z RAM na P9 powiodła się bez ścianek.** Otwory I/O obniżono o 1 mm względem poprzedniej wersji. Przymierz ścianki przed cięciem. Model OpenAmiga rev. 1 przy wsunięciu 7 mm przewiduje nakładanie się laminatu RAM na dno o 0,24 mm, pinów o 1,44 mm i C8 o 1,84 mm. Zmierz swój moduł i nie dociskaj go śrubami.

[01 · A3 1:1](samples/ram_5mm_a3.svg) · [Sordan 1 MB + RTC](https://sordan.ie/product/1660/amiga-600-1mb-memory-extra-chip-ram-extension--rtc-clock/) bazuje na OpenAmiga. Wymiary katalogowe 89 × 48 × 10 mm różnią się od obrysu laminatu KiCad 84,328 × 48,260 mm. Zmierz spód Sordan i Archi-TECH osobno.

![OpenAmiga · 5 mm](renders/5mm/chip_ram_fit.svg)

Nasuń rozszerzenie na P9 układami
RAM w stronę klawiatury. Nawiew w dnie leży pod płytką 84,328 × 48,260 mm.
Jego środek wypada 230,282 mm od lewej ściany (w wersji M3 dodaj 8 mm rantu).

## HDMI i FrameThrower

[Szablon tylnego panelu w skali 1:1](samples/rear_io_a3.svg) pokazuje wycięcia z DXF CrystalCase i szczegół montażu HDMI. Dolną krawędź otworu HDMI obniżono o 2 mm, zachowując górną krawędź i narożniki R6. W panelu 03 osie poziome pochodzą z KiCad. Dla mostków 3 mm zwężono Composite z Ø12,7 do szerokości 11,5 mm, RGB z 50 do 48,4 mm oraz audio z 25 do 24 mm. Dolne krawędzie wycięć RCA obniżono o 2 mm bez zmiany górnych krawędzi. Audio zachowuje R6, a Composite ma końce R5,75. Przy Parallel wszystkie naroża mają R3.

Model zakłada gniazdo HDMI 16 × 7,5 mm wycentrowane w poziomie. Adapter pasuje w oryginalnej obudowie A600. W modelu przyjęto spód gniazda 4,35 mm nad PCB, co daje 4,25 mm luzu pod gniazdem w osi otworu i około 1,94 mm przy najbliższym górnym narożniku. To wysokość szacunkowa. Sprawdź również obudowę wtyku.

Projekt zakłada zestaw Archi-TECH: pełne HDMI na PCB, taśma flex, mini-HDMI i
drukowany uchwyt mocowany w miejscu RF. Panel ma otwór 25 × 14 mm ze środkiem
w osi poziomej X2/RF projektu A600Reborn. Uchwyt pozostaje przykręcony do
płyty; cienki panel tylny pełni tylko rolę maskownicy. FrameThrower 600 zakłada
się na Denise i łączy z PiStorm przez CSI — nie wymaga osobnego otworu.

## Ważne przed frezowaniem

Obrys płyty i poziome położenie złączy pochodzą z `Amiga600.kicad_pcb`. Mechanika
konkretnego Goteka, uchwytu HDMI i wariantu rozszerzenia RAM nie jest
opublikowana jako rysunek wymiarowy. Dlatego najpierw wykonaj próbny tył z
kartonu/HDF 1 mm i sprawdź:

1. Sprawdź [wysokości otworów](#io) na szablonie A3.
2. Sprawdź otwór HDMI 25 × 14 mm i jego środek.
3. Zmierz odległość od spodu płyty głównej do najniższego punktu zamontowanego
   rozszerzenia RAM. Odejmij wynik od długości tulei (5 mm), aby obliczyć luz nad dnem.
4. Wytnij [próbkę RCA 45 × 25 mm](samples/rca_pair_3mm.dxf) z tego samego arkusza 3 mm przy docelowych ustawieniach maszyny. Przymierz oba wtyki we wspólnym oknie. Na próbce panelu 03 sprawdź wtyk Composite i śruby RGB. Najwęższy mostek między audio a Serial ma w DXF 3,072 mm. Bez kompensacji odejmij od tej wartości szerokość rzazu i zmierz wynik po cięciu.
5. Dla boku USB sprawdź pozycję gniazda i przycisków. Przy OLED zmierz średnicę tulei enkodera. Przy GTI sprawdź mocowania LCD i luz przewodu przy zamkniętej pokrywie.
6. Zmierz grubość arkusza suwmiarką i wytnij próbne połączenie palcowe.

Jeżeli pomiar różni się od założenia, zmień `PORT_LIMITS`, `SIMPLE_FINGER_CLEARANCE` albo parametry
danego otworu w `scripts/generate_dxf.py`. Uruchom `python -B scripts/generate_dxf.py`, a potem `python -B scripts/generate_guides.py`. Funkcja `port_window` oblicza położenie każdego otworu.

## Źródła wymiarów

- [A600Reborn](https://github.com/istedman/A600Reborn), plik KiCad i footprinty
  złączy: obrys 316,992 × 194,056 mm;
- H1 `(311,912; 22,352)`, H2 `(5,080; 188,976)`, H3
  `(282,956; 150,622)`, MT5 `(158,496; 187,960)`, MT6
  `(274,066; 96,393)` — współrzędne względem PCB;
- [PiStorm16 CM4](https://programatory.archi-tech.com.pl/pl/p/Pistorm16-RPi-CM4-Gotowy-do-pracy/359)
  — aktywne chłodzenie oraz HDMI na taśmie;
- [uchwyt HDMI zamiast RF](https://programatory.archi-tech.com.pl/pl/p/Mocowanie-portu-HDMI-w-miejscu-modulatora-Amiga-600/354);
- [FrameThrower 600](https://programatory.archi-tech.com.pl/pl/p/Framethrower-600-FT600-Pistorm/375)
  — montaż na Denise i połączenie CSI;
- [Gotek Ami64 OLED + Rotary](https://www.ami64.com/product-page/internal-amiga-a600-gotek-with-oled-rotary)
  — wewnętrzny emulator stacji oraz zewnętrzny OLED 0,96 cala z enkoderem.

## Uwagi produkcyjne

- frez powinien wejść od strony odpadu; DXF nie zawiera kompensacji narzędzia;
- dla plexi stosuj frez jednopiórowy do tworzyw i nie zdejmuj folii ochronnej;
- śruby przy PCB powinny być nylonowe albo mieć podkładki izolacyjne;
- nie podłączaj dodatkowego zasilacza do Raspberry Pi/PiStorm równolegle z
  zasilaniem Amigi.
