# Obudowa plexi A600Reborn + PiStorm16 CM4

[English version](README.md)

<p align="center">
  <a href="https://www.youtube.com/watch?v=OgmVV87s8YA">
    <img src="https://i.ytimg.com/vi/OgmVV87s8YA/hqdefault.jpg" alt="Obejrzyj film na YouTube" width="480"><br>
    <strong>▶ Obejrzyj na YouTube</strong>
  </a>
</p>

**Bezpłatnie do użytku niekomercyjnego.** Możesz zlecić firmie odpłatne cięcie na własny użytek. Produkcja komercyjna i odsprzedaż wymagają uprzedniej pisemnej zgody. [Licencja po polsku](LICENSE_PL.md) · [Tekst angielski](LICENSE)

**[6 mm](assembly_6mm/README.md)** · **[Katalog z dystansami 12 mm](assembly_12mm/README.md)** · **[Katalog z dystansami 18 mm](assembly_18mm/README.md)** · 30 instrukcji i 6 porównań GTI na wariant.
Dla GTI i wewnętrznego Goteka wybierz bok DE-9 w katalogu dla wybranej wysokości dystansów.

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

> **Status: prototyp mechaniczny.** Geometria płyty i złączy pochodzi z KiCad,
> ale uchwyt HDMI, Gotek Ami64 i konkretne chłodzenie CM4 nie mają publicznych
> rysunków wykonawczych. Przed cięciem docelowej plexi wykonaj próbny panel I/O
> z HDF lub kartonu 1 mm i sprawdź wymiary opisane niżej.

## Licencja

[A600 CrystalCase Non-Commercial Hardware License v1.0](LICENSE_PL.md) obejmuje własny projekt obudowy, pliki DXF, skrypty ForemkaCAD i programy w Pythonie. Możesz je modyfikować i udostępniać niekomercyjnie. Podaj autorstwo, dołącz licencję i opisz zmiany wraz z datami. Modyfikacje udostępniaj na tych samych warunkach.

Jeśli zlecasz wykonanie obudowy na własny użytek, przekaż firmie wybrane DXF i kopię pliku [LICENSE](LICENSE). Punkt 4 pozwala wykonawcy pobrać opłatę za realizację Twojego zamówienia. W sprawie zgody komercyjnej skontaktuj się z autorem przez to repozytorium.

Własna dokumentacja i ilustracje są dostępne na licencji [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pl). Cudze materiały zachowują własne warunki. Dotyczy to m.in. [projektu OpenAmiga600RamExpansion autorstwa SukkoPery](https://github.com/SukkoPera/OpenAmiga600RamExpansion#license) na licencji CERN OHL v1.2.

## Zawartość repozytorium

```text
.
├── dxf/                 pliki DXF do cięcia w skali 1:1
│   ├── 6mm/common/     ściany I/O dla dystansów 6 mm
│   ├── 12mm/common/     ściany I/O dla dystansów 12 mm
│   ├── 18mm/common/     ściany I/O dla dystansów 18 mm
│   ├── common/          wspólne fronty i nośnik Goteka
│   ├── finger_only/     dna i pokrywy z połączeniami palcowymi
│   └── m3/              dna i pokrywy z otworami na kolumny M3
├── assembly_6mm/       instrukcje dla dystansów 6 mm
├── assembly_12mm/       instrukcje dla dystansów 12 mm
├── assembly_18mm/       instrukcje dla dystansów 18 mm
├── samples/             szablon GTI i próbka RCA
├── scripts/
│   ├── generate_guides.py   generator kart i szablonu GTI
│   ├── generate_dxf.py      parametryczny generator bez zależności zewnętrznych
│   └── visualize_assembly.py deterministyczny rzut 3D z DXF i KiCad
├── renders/             wspólny schemat paneli
│   ├── 6mm/            widoki dla dystansów 6 mm
│   ├── 12mm/            widoki dla dystansów 12 mm
│   └── 18mm/            widoki dla dystansów 18 mm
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

Widoki z ForemkaCAD pokazują sześć paneli bez elektroniki. Oba porty DE-9 korzystają ze wspólnego okna w prawym boku. Przy dystansach 18 mm otwory I/O są o 6 mm wyżej. Na widoku od tyłu zasilanie wypada po prawej.

Aby odtworzyć złożenie, uruchom skrypt wybranego wariantu w pustym projekcie.

#### Dystanse 6 mm

[Skrypt ForemkaCAD](renders/6mm/finger_only_gti.foremka) · [Rysunek złożenia](assembly_6mm/views/finger_only-6mm-plain-de9-gti.svg) · [Szablon I/O A3](samples/io_6mm_a3.svg)

![Sześć widoków obudowy · GTI · 6 mm](renders/6mm/finger_only_gti_views.png)

<details>
<summary>Front GTI, prawy bok i tylny panel I/O</summary>

![Front GTI i wspólne okno DE-9 · 6 mm](renders/6mm/finger_only_gti_front.jpg)

![Panel I/O od tyłu · 6 mm](renders/6mm/finger_only_gti_rear.jpg)

</details>

#### Dystanse 12 mm

[Skrypt ForemkaCAD](renders/12mm/finger_only_gti.foremka) · [Rysunek złożenia](assembly_12mm/views/finger_only-12mm-plain-de9-gti.svg) · [Szablon I/O A3](samples/io_12mm_a3.svg)

![Sześć widoków obudowy · GTI · 12 mm](renders/12mm/finger_only_gti_views.png)

<details>
<summary>Front GTI, prawy bok i tylny panel I/O</summary>

![Front GTI i wspólne okno DE-9 · 12 mm](renders/12mm/finger_only_gti_front.jpg)

![Panel I/O od tyłu · 12 mm](renders/12mm/finger_only_gti_rear.jpg)

</details>

#### Dystanse 18 mm

[Skrypt ForemkaCAD](renders/18mm/finger_only_gti.foremka) · [Rysunek złożenia](assembly_18mm/views/finger_only-18mm-plain-de9-gti.svg) · [Szablon I/O A3](samples/io_18mm_a3.svg)

![Sześć widoków obudowy · GTI · 18 mm](renders/18mm/finger_only_gti_views.png)

<details>
<summary>Front GTI, prawy bok i tylny panel I/O</summary>

![Front GTI i wspólne okno DE-9 · 18 mm](renders/18mm/finger_only_gti_front.jpg)

![Panel I/O od tyłu · 18 mm](renders/18mm/finger_only_gti_rear.jpg)

</details>

### Wariant M3 z płytą główną

Oba widoki wariantu M3 można odtworzyć z DXF i KiCada poleceniem:

```powershell
python -B scripts/visualize_assembly.py --pcb C:\ścieżka\do\Amiga600.kicad_pcb --standoff 6
python -B scripts/visualize_assembly.py --pcb C:\ścieżka\do\Amiga600.kicad_pcb --standoff 12
python -B scripts/visualize_assembly.py --pcb C:\ścieżka\do\Amiga600.kicad_pcb --standoff 18
```

[6 mm · M3 ↘](renders/6mm/assembly_front-right.svg) · [6 mm · M3 ↖](renders/6mm/assembly_rear-left.svg)

![Podgląd 12 mm z przodu i prawej](renders/12mm/assembly_front-right.svg)

![Podgląd 12 mm z tyłu i lewej](renders/12mm/assembly_rear-left.svg)

Wersja 18 mm podnosi płytę o 6 mm i ma osobne wysokości otworów ścian:
[przód i prawy bok](renders/18mm/assembly_front-right.svg) ·
[tył i lewy bok](renders/18mm/assembly_rear-left.svg).

Widoki M3 pokazują front GTI i standardowy bok DE-9. Obrys płyty, otwory
montażowe i obrysy elementów pochodzą z KiCada. Wysokość nośnika 07 jest
poglądowa. Przed cięciem sprawdź, czy pod pokrywą zmieszczą się Gotek,
chłodzenie PiStorm i przewody.

Dla **frontu OLED z enkoderem i bocznym USB** zobacz rysunki z DXF oraz
instrukcje montażu dla dystansów [6 mm](assembly_6mm/m3/plain-usb-oled.md), [12 mm](assembly_12mm/m3/plain-usb-oled.md)
lub [18 mm](assembly_18mm/m3/plain-usb-oled.md).

## Pliki do produkcji

Wybierz dno i pokrywę z jednego katalogu montażowego. Dobierz ściany 03–05 do wysokości dystansów. Wszystkie trzy wysokości korzystają z tych samych paneli 01, 02, 06 i nośnika 07. GTI wymaga 07. Przy boku USB wytnij 07 tylko do montażu płytki Goteka nad CN11. Zobacz [pomiary mocowań PCB](#mocowanie-pcb).

| Katalog | Zawartość | Pliki |
|---|---|---:|
| [`dxf/finger_only/`](dxf/finger_only/) | Dno i góra 329 × 206 mm na połączenia palcowe | 4 |
| [`dxf/m3/`](dxf/m3/) | Dno i góra 345 × 222 mm ze szczelinami na wypusty i otworami na kolumny M3 | 4 |
| [`dxf/common/`](dxf/common/) | Wspólne fronty i nośnik Goteka | 4 |
| [`dxf/6mm/common/`](dxf/6mm/common/) | Ściany 03–05 dla 6 mm | 4 |
| [`dxf/12mm/common/`](dxf/12mm/common/) | Ściany 03–05 dla 12 mm | 4 |
| [`dxf/18mm/common/`](dxf/18mm/common/) | Ściany 03–05 dla 18 mm | 4 |

![Widok rozstrzelony obudowy z prefiksami paneli 01 do 06](renders/panel-prefixes.svg)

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
- `04_right_io_3mm.dxf` — wspólne okno 64 × 11 mm (6 mm → 64 × 12 mm) dla myszy i joysticka DE-9.
- `04_right_io_gotek_usb_3mm.dxf` — panel Goteka z USB-A w tylnej strefie
  oraz dwoma otworami 6,5 mm na przyciski sterujące;
  ich środki wypadają 44 mm przy tulejach 6 mm, 50 mm nad dolną krawędzią przy tulejach 12 mm i 56 mm
  przy 18 mm; pozycje w osi boku są szacunkowe i zależą od modelu;
- `05_left_pcmcia_3mm.dxf` — PCMCIA;
- `06_front_3mm.dxf` — front z wentylacją i dwiema diodami 3 mm;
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

| Otwór | Szerokość × wysokość (mm) | Oś przy 6 mm | Oś przy 12 mm | Oś przy 18 mm |
|---|---:| ---: |---:|---:|
| Zasilanie | 19 × 19,5 | 22,45 | 28,45 | 34,45 |
| HDMI w miejscu RF | 30 × 12 | 18,70 | 24,70 | 30,70 |
| Composite | Ø12,7 | 19,55 | 25,55 | 31,55 |
| RGB i zewnętrzna stacja DB23 | 50 × 16,2 | 17,80 | 23,80 | 29,80 |
| Wspólne okno audio RCA | 25 × 12 | 19,90 | 25,90 | 31,90 |
| Serial i parallel DB25 | 53 × 16,2 | 17,80 | 23,80 | 29,80 |
| Wspólne okno DE-9 | 64 × 11 (6 mm → 64 × 12) | 18,20 | 23,70 | 29,70 |
| PCMCIA | 60 × 5,8 (6 mm → 60 × 6,8) | 15,10 | 20,60 | 26,60 |

Tylko w zestawie 6 mm górne krawędzie PCMCIA i wspólnego okna DE-9 podniesiono o 1 mm. Dolne krawędzie pozostały na 11,7 i 12,2 mm.

Osie podano w mm od dolnej krawędzi panelu. Wysokości i pionowe położenie otworów pochodzą z repliki `A-600_Bot.STL`. Przyjęto spód PCB na słupkach MT5 i MT6 (Y = 5,3 mm). Przy tulejach 6 / 12 / 18 mm spód PCB wypada na 9 / 15 / 21 mm, a nad płytą zostaje 58,4 / 52,4 / 46,4 mm. Sprawdź to założenie na swojej płycie.

**Szablony A3** dla [6 mm](samples/io_6mm_a3.svg), [12 mm](samples/io_12mm_a3.svg) i [18 mm](samples/io_18mm_a3.svg) obejmują panele 03, 04 bez USB i 05. Drukuj w skali 100% i zmierz odcinek 100 mm. Przymierz też oba wtyki DE-9 jednocześnie oraz sprawdź głębokość wsunięcia wtyków przez plexi 3 mm.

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
finger-joint, czterech zewnętrznych kolumn oraz płyty głównej 12 lub 18 mm nad dnem.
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
| M3 × 6 mm | [assembly_6mm](assembly_6mm/README.md) | [dxf/6mm](dxf/6mm/common/) | 44 mm |
| M3 × 12 mm (DMM3WW12) | [assembly_12mm](assembly_12mm/README.md) | [dxf/12mm](dxf/12mm/common/) | 50 mm |
| M3 × 18 mm | [assembly_18mm](assembly_18mm/README.md) | [dxf/18mm](dxf/18mm/common/) | 56 mm |

Dla 6 mm przymierz pięć śrub M3 × 6 od dołu i trzy lub pięć M3 × 4 od góry z dziesięcioma podkładkami nylonowymi. Bez podkładek gwinty zajmują 3 + 2,4 = 5,4 mm. Sprawdź głębokość obu gwintów oraz trzpienie 07. Przy H3 sprawdź lut CN14. Dla końca Ø6 pozostaje nominalnie 0,365 mm do pada. Poniższa tabela dotyczy 12 i 18 mm.

| Liczba | Element | Wymagania / uwagi |
|---:|---|---|
| 5 | Śruba M3 × 8 mm | Od spodu dna, przez podkładkę, do tulei. |
| 3 / 5 | Śruba M3 × 6 mm | Użyj trzech z nośnikiem 07, zastępując śruby w H1 i MT6 przedłużeniami. Bez nośnika użyj pięciu. |
| 10 | Podkładka nylonowa M3 | Pięć pod łbami śrub od spodu dna, pięć nad PCB pod łbami śrub lub przedłużeń. Izoluj MT5 i MT6. |

Przy nośniku 07 zastąp górne śruby H1 i MT6 przedłużeniami męsko-żeńskimi. Przy tym samym Goteku zachowaj ich długość nad płytą. Zmiana tulei z 12 na 18 mm podnosi płytę i nośnik o 6 mm. Dla boku z USB sprawdź wysokość osi gniazda według tabeli. Wysokość nośnika na rzucie M3 jest poglądowa.

Nie kupować wkrętów samogwintujących do plexi ani śrub z łbem stożkowym.
Długość 66 mm mierzy się pomiędzy wewnętrznymi powierzchniami płyt; po dodaniu
dwóch płyt 3 mm całkowita wysokość wynosi 72 mm. Jeżeli dokładny dystans
żeński–żeński 66 mm nie jest dostępny, użyć pręta gwintowanego M3 w gładkiej
tulei 66 mm. Mocowania nośnika Goteka należy dobrać dopiero po pomiarze
rzeczywistej płytki i jej wysokości nad A600Reborn.

## OpenAmiga600RamExpansion · 1 MB Chip RAM

**Tuleje 6 mm wymagają przymiarki.** Wspólne dno 01 ma siedem szczelin. Przy wsunięciu 7 mm część pinów wchodzi w plexi o 0,44 mm, a modelowany C8 o 0,84 mm. Przymierz pięć równych podkładek po 1 mm pod tulejami. Zostaje teoretycznie 0,16 mm pod C8. Sprawdź luty, płaskość i długość śrub. Porty znajdą się 1 mm wyżej względem ścian 6 mm. Sprawdź zwłaszcza PCMCIA i oba DE-9. Nie dociskaj RAM śrubami.

[01 · A3 1:1](samples/ram_6mm_a3.svg) · [Sordan 1 MB + RTC](https://sordan.ie/product/1660/amiga-600-1mb-memory-extra-chip-ram-extension--rtc-clock/) bazuje na OpenAmiga. Wymiary katalogowe 89 × 48 × 10 mm różnią się od obrysu laminatu KiCad 84,328 × 48,260 mm. Zmierz spód Sordan i Archi-TECH osobno.

![OpenAmiga · 6 mm](renders/6mm/chip_ram_fit.svg)

![Moduł RAM nad siedmioma szczelinami dna i szacowany luz 3,76 mm przy dystansach 12 mm](renders/12mm/chip_ram_fit.svg)

![Szacowany prześwit modułu RAM przy dystansach 18 mm](renders/18mm/chip_ram_fit.svg)

Nasuń rozszerzenie na P9 układami
RAM w stronę klawiatury. Nawiew w dnie leży pod płytką 84,328 × 48,260 mm.
Jego środek wypada 230,282 mm od lewej ściany (w wersji M3 dodaj 8 mm rantu).

Dla [złącza 4UCON 10156](https://github.com/SukkoPera/OpenAmiga600RamExpansion/blob/master/doc/10156.pdf)
przyjęto szczelinę pośrodku korpusu 8,88 mm i dwa laminaty po 1,6 mm.
Od spodu laminatu RAM do wewnętrznej powierzchni dna pozostaje około
6,76 mm (12 + 0,8 − 4,44 − 1,6). Po uwzględnieniu zakładanych 3 mm na
luty i elementy od spodu szacowany luz wynosi 3,76 mm. Przy innym
złączu lub wyższych elementach sprawdź wymiar po montażu.

Przy dystansach 18 mm ten sam stos wymiarów daje szacunkowo 9,76 mm luzu po
odjęciu 3 mm na luty i elementy od spodu. Szacunek opiera się na geometrii
OpenAmiga 4UCON — zmierz zamontowany moduł Archi-TECH. Tuleje 18 mm zmniejszają
jednocześnie prześwit nad płytą A600 o 6 mm.

## HDMI i FrameThrower

Projekt zakłada zestaw Archi-TECH: pełne HDMI na PCB, taśma flex, mini-HDMI i
drukowany uchwyt mocowany w miejscu RF. Panel ma otwór 30 × 12 mm ze środkiem
w osi poziomej X2/RF projektu A600Reborn. Uchwyt pozostaje przykręcony do
płyty; cienki panel tylny pełni tylko rolę maskownicy. FrameThrower 600 zakłada
się na Denise i łączy z PiStorm przez CSI — nie wymaga osobnego otworu.

## Ważne przed frezowaniem

Obrys płyty i poziome położenie złączy pochodzą z `Amiga600.kicad_pcb`. Mechanika
konkretnego Goteka, uchwytu HDMI i wariantu rozszerzenia RAM nie jest
opublikowana jako rysunek wymiarowy. Dlatego najpierw wykonaj próbny tył z
kartonu/HDF 1 mm i sprawdź:

1. Sprawdź [wysokości otworów](#io) na szablonie A3.
2. Sprawdź otwór HDMI 30 × 12 mm i jego środek.
3. Zmierz odległość od spodu płyty głównej do najniższego punktu zamontowanego
   rozszerzenia RAM. Odejmij wynik od długości tulei (12 lub 18 mm), aby obliczyć luz nad dnem.
4. Wytnij [próbkę RCA 45 × 25 mm](samples/rca_pair_3mm.dxf) z tego samego arkusza 3 mm przy docelowych ustawieniach maszyny. Przymierz oba wtyki we wspólnym oknie. Sprawdź na próbce panelu 03 wąskie mostki przy RGB (minimum 1,735 mm przed cięciem).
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
