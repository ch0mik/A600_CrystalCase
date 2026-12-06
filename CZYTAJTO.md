# Obudowa plexi A600Reborn + PiStorm16 CM4

[English version](README.md)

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

## Zawartość repozytorium

```text
.
├── dxf/                 docelowe pliki CNC w skali 1:1
├── generate_dxf.py      parametryczny generator bez zależności zewnętrznych
├── visualize_assembly.py deterministyczny rzut 3D z DXF i KiCad
├── renders/             wygenerowane widoki SVG i PNG
├── .gitignore
├── README.md            dokumentacja angielska
└── CZYTAJTO.md          dokumentacja polska
```

Pliki w `dxf/` są celowo przechowywane w repozytorium, żeby można było wysłać
je do wykonawcy bez instalowania Pythona. Po zmianie parametrów wygeneruj je
ponownie poleceniem:

```powershell
python generate_dxf.py
```

Wizualizacje techniczne w `renders/` są generowane deterministycznie z DXF i
źródłowego PCB — nie przez generator obrazów. Aby odtworzyć oba widoki:

```powershell
python visualize_assembly.py --pcb C:\ścieżka\do\Amiga600.kicad_pcb
```

Polecenie odtwarza oba widoki obudowy finger-joint.

![Podgląd z przodu i prawej](renders/assembly_front-right.png)

![Podgląd z tyłu i lewej](renders/assembly_rear-left.png)

> **Informacja o AI:** Poniższy koncepcyjny obraz fotorealistyczny został
> wygenerowany przez AI na podstawie dostarczonego zdjęcia złożonej A600.
> Oznaczenie jest widoczne bezpośrednio na obrazie, zgodnie z zasadą
> przejrzystości opisaną w
> [ramach regulacyjnych AI Komisji Europejskiej](https://digital-strategy.ec.europa.eu/pl/policies/regulatory-framework-ai).

![Wygenerowany przez AI fotorealistyczny podgląd obudowy](renders/assembly_realistic.png)

Obraz wygenerowany przez AI jest wyłącznie ilustracją. Pokazuje zamówioną nagą
płytkę Goteka na nośniku, USB i przyciski na prawym boku oraz OLED 0,96 cala z
enkoderem na froncie. Przy wymiarowaniu i produkcji należy korzystać z
niegenerowanych przez AI widoków SVG oraz plików DXF.

Skrypt pokazuje wyłącznie geometrię potwierdzoną w DXF/KiCad. Obrys PCB
`Edge.Cuts`, średnice otworów montażowych i płaskie granice footprintów są
odczytywane bezpośrednio z pliku KiCad. Nie są nadawane umowne wysokości
elementów. PiStorm16/CM4 i elektronika Goteka są świadomie pominięte, ponieważ
nie ma ich publicznych rysunków mechanicznych; nie są zastępowane wymyślonymi
modelami.

## Pliki do produkcji

Wybierz górę i dno z jednego katalogu montażowego. Cztery ściany oraz
opcjonalny nośnik Goteka dobierz z katalogu wspólnego.

| Katalog | Zawartość | Pliki |
|---|---|---:|
| [`dxf/finger_only/`](dxf/finger_only/) | Dno i góra 329 × 206 mm na połączenia palcowe | 6 |
| [`dxf/m3/`](dxf/m3/) | Dno i góra 345 × 222 mm ze szczelinami na wypusty i otworami na kolumny M3 | 6 |
| [`dxf/common/`](dxf/common/) | Warianty czterech ścian i osobny nośnik Goteka | 9 |

![Widok rozstrzelony obudowy z prefiksami paneli 01 do 06](renders/panel-prefixes.svg)

**01** Dno | **02** Góra | **03** Tył | **04** Prawy bok | **05** Lewy bok | **06** Front

Numery na schemacie odpowiadają prefiksom `01`–`06`. Lewy i prawy bok
są określone z perspektywy osoby stojącej przed frontem.

Dostępne elementy:

- `01_bottom_*_3mm.dxf` — dno, pięć punktów montażowych PCB i nawiew pod RAM;
- `01_bottom_gotek_*_3mm.dxf` — zgodne dno wariantu Gotek; nośnik korzysta z
  osi dystansów płyty H1/MT6, więc nie wymaga dodatkowych otworów w dnie;
- `02_top_*_3mm.dxf` — góra, nawiew PiStorm16 i wylot po przeciwnej stronie;
- `02_top_gotek_oled_rotary_*_3mm.dxf` — góra z OLED-em 0,96 cala,
  enkoderem i diodą aktywności;
- `02_top_gotek_external_box_*_3mm.dxf` — góra z dwoma przepustami taśm,
  zgodna z zewnętrznym pudełkiem dostarczanym przez Ami64;
- `02_top_gotek_carrier_above_cn11_*_3mm.dxf` — pełna góra dla Goteka
  zamontowanego nad CN11 na dystansach płyty;
- `03_rear_io_3mm.dxf` — zasilanie, HDMI, composite, RGB, audio, serial,
  parallel i external floppy; każdy tylny D-sub ma jeden wspólny kontur
  gniazda i uszu śrub;
- `04_right_io_3mm.dxf` — dwa porty joystick/mouse DE-9; każdy ma jeden
  wspólny kontur gniazda i uszu śrub, bez kruchych mostków plexi;
- `04_right_io_floppy_3mm.dxf` — alternatywa z ogólnym otworem napędu;
- `04_right_io_gotek_usb_3mm.dxf` — panel Goteka z USB-A w tylnej strefie
  oraz dwoma otworami 6,5 mm na przyciski sterujące;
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

- gabaryt góry/dna M3: 345 × 222 mm, w tym zewnętrzny rant 8 mm;
- gabaryt góry/dna bez dystansów: 329 × 206 mm;
- obrys ścian: 329 × 206 mm, ustalany wypustami w szczelinach góry i dna;
- wysokość paneli pionowych: 72 mm;
- góra, dół i boki: plexi 3 mm;
- wszystkie sześć paneli obudowy: plexi 3 mm;
- spód PCB: 18 mm nad dnem, dystanse nylonowe M3;
- góra/dół: cztery zewnętrzne kolumny M3 o długości dystansowej 66 mm,
  poza ścianami i obrysem płyty głównej;
- otwory w H1–H3: śruba M3 bez naprężania PCB;
- otwory MT5–MT6: śruba M3 z podkładką izolacyjną.

Nie użyto MT1–MT4: na PCB są to szczeliny 3,75 × 1,50 mm, a nie otwory pod
M3. MT7 nie ma przewiercenia. Pięć zastosowanych punktów daje stabilne podparcie
bez przerabiania płyty.

Dostępne są wersje zwykła, aktualna z OLED-em/enkoderem we froncie oraz starsze
warianty prowadzenia przewodów przez pokrywę. Nośnik Goteka znajduje się w
`dxf/common/gotek_carrier_3mm.dxf`.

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

Aktualny układ używa paneli `01`, `02_top_gotek_carrier_above_cn11`, `04_right_io_gotek_usb`, `06_front_gotek_oled_rotary` i nośnika `gotek_carrier`. Nośnik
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
potrzeby należy zmienić parametry `GOTEK_*` w `generate_dxf.py`.

Płyty wystają po 8 mm poza każdą ścianę. Szczeliny ustawiają zespół ścian
329 × 206 mm centralnie, a cztery kolumny M3 znajdują się poza ścianami i
obrysem płyty głównej. Stosować łby walcowe lub soczewkowe i płaskie
podkładki; nie pogłębiać otworów ani nie dokręcać plexi na siłę. Przed montażem
końcowym złożyć całość na sucho i sprawdzić miejsce na wtyki D-sub.

## BOM mechaniczny

Lista dotyczy zalecanych płyt `*_m3_3mm.dxf`: góry i dna 345 × 222 mm, ścian
finger-joint, czterech zewnętrznych kolumn oraz płyty głównej 18 mm nad dnem.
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

| Liczba | Element | Wymagania / uwagi |
|---:|---|---|
| 5 | Dystans żeński–żeński M3 × 18 mm | Zalecany nylon; punkty H1–H3 i MT5–MT6. |
| 10 | Śruba M3 × 6 mm | Po jednej od spodu i od góry każdego dystansu. |
| 10 | Podkładka izolacyjna M3 | Nylon lub włókno; obowiązkowo przy MT5 i MT6, zalecana we wszystkich punktach. |

Nie kupować wkrętów samogwintujących do plexi ani śrub z łbem stożkowym.
Długość 66 mm mierzy się pomiędzy wewnętrznymi powierzchniami płyt; po dodaniu
dwóch płyt 3 mm całkowita wysokość wynosi 72 mm. Jeżeli dokładny dystans
żeński–żeński 66 mm nie jest dostępny, użyć pręta gwintowanego M3 w gładkiej
tulei 66 mm. Mocowania nośnika Goteka należy dobrać dopiero po pomiarze
rzeczywistej płytki i jej wysokości nad A600Reborn.

## HDMI i FrameThrower

Projekt zakłada zestaw Archi-TECH: pełne HDMI na PCB, taśma flex, mini-HDMI i
drukowany uchwyt mocowany w miejscu RF. Panel ma otwór 16,0 × 7,5 mm ze środkiem
zgodnym z położeniem X2/RF projektu A600Reborn. Uchwyt pozostaje przykręcony do
płyty; cienki panel tylny pełni tylko rolę maskownicy. FrameThrower 600 zakłada
się na Denise i łączy z PiStorm przez CSI — nie wymaga osobnego otworu.

## Ważne przed frezowaniem

Geometria płyty i portów pochodzi ze źródłowego `Amiga600.kicad_pcb`. Mechanika
konkretnego napędu dyskietek, uchwytu HDMI i wariantu rozszerzenia RAM nie jest
opublikowana jako rysunek wymiarowy. Dlatego najpierw wykonaj próbny tył z
kartonu/HDF 1 mm i sprawdź:

1. wysokość osi złączy — projekt: 26,6 mm od dolnej krawędzi panelu;
2. otwór HDMI 16,0 × 7,5 mm i jego środek;
3. czy RAM ma co najmniej 15 mm luzu pod PCB;
4. położenie szczeliny napędu przed użyciem wariantu `04_right_io_floppy`.
5. położenie USB i średnicę gwintowanej tulei enkodera przed użyciem `02_top_gotek_oled_rotary` / `04_right_io_gotek_usb`.

Jeżeli pomiar różni się od założenia, zmień `PCB_Z`, `IO_Z` albo parametry
danego otworu w `generate_dxf.py` i uruchom `python generate_dxf.py`.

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
- panel tylny 1 mm lepiej wykonać z PETG lub poliwęglanu niż kruchego PMMA;
- śruby przy PCB powinny być nylonowe albo mieć podkładki izolacyjne;
- nie podłączaj dodatkowego zasilacza do Raspberry Pi/PiStorm równolegle z
  zasilaniem Amigi.
