# A600 CrystalCase — plan montażu na pięciu tulejach 6 mm

Dokument dla agenta wykonawczego (Luna6 xhigh). Stan początkowy z 13.12.2026. Zadania poniżej są do wykonania. Wyniki wcześniejszych prób dotyczą wyłącznie opisanej geometrii testowej.

## Aktualizacja po decyzji właściciela

Wspólne dna 01 z siedmioma szczelinami pozostają dla wszystkich wysokości. Opis wycięć i kieszeni w §5 oraz oddzielnych den w §7–8 jest archiwalny. Obowiązują 24 DXF, w tym cztery ściany dla 6 mm. Dla tej wysokości górna krawędź PCMCIA i obu wersji okna DE-9 jest o 1 mm wyżej. Pozostałe otwory zachowują nominalne wymiary.

[Instrukcje 6 mm](assembly_6mm/README.md) · [Przekrój](renders/6mm/chip_ram_fit.svg) · [Szablon dna](samples/ram_6mm_a3.svg). Walidator wymaga Shapely 2. Przy wsunięciu 6,35 / 7 / 7,62 mm w szczelinach mieści się odpowiednio 20 / 40 / 20 z 80 obwiedni pinów o przyjętym promieniu 0,4 mm. Nominalne 6 mm koliduje z modelem OpenAmiga. Regulacja wszystkimi pięcioma tulejami o +1 mm daje szacunkowo 0,16 mm pod C8. Sprawdź spoiny i tylne porty na egzemplarzu. Nie potwierdzono potrzeby drukowania własnych tulei.

## 1. Cel i granice zmian

Dodaj montaż A600 na pięciu tulejach M3 o wysokości **6 mm od wewnętrznej powierzchni dna do spodu laminatu płyty głównej**. Dno 01 ma nadal 3 mm. Zachowaj obsługę 1 MB Chip RAM na P9, obu rodzin `finger_only` i `m3`, wszystkich obecnych pokryw i frontów.

| Identyfikator | Podparcie pod A600 | Katalog instrukcji | Katalog rysunków |
|---|---|---|---|
| `6mm` | 5 tulei M3 o długości korpusu 6 mm | `assembly_6mm/` | `renders/6mm/` |
| `12mm` | obecne tuleje 12 mm | `assembly_12mm/` | `renders/12mm/` |
| `18mm` | obecne tuleje 18 mm | `assembly_18mm/` | `renders/18mm/` |

- Właściciel wykonuje **wszystkie operacje Git samodzielnie**. Nie uruchamiaj żadnego polecenia Git, również do odczytu. Nie publikuj ani nie wysyłaj plików. Nie kasuj istniejących projektów, zdjęć, DXF ani tego planu.
- Nie zmieniaj geometrii obecnych zestawów 12/18 mm. Zachowaj ich ścieżki, domyślne 12 mm, wysokość obudowy 72 mm i reguły łączenia. Nie przywracaj wariantów bocznych FDD. Zachowaj tylny port zewnętrznej stacji DB23.
- GTI ma Goteka wewnątrz, front GTI, bok 04 bez USB i nośnik 07. Na prawym boku zawsze jedno wspólne okno dla dwóch DE-9. Kombinacja USB + GTI pozostaje wyłącznie kartą porównawczą.
- Preferencja materiałowa to arkusz 3 mm i cięcie laserem. Dopuszczalny wariant awaryjny dna z kieszenią CNC opisano w §5. Nie wymagaj frezowania, jeśli da się zweryfikować rozwiązanie przelotowe.
- Nie projektuj dodatkowej płyty ani ramy pod A600. Zapewnij równą wysokość pięciu tulei. Nie obciążaj pinów, lutów ani elementów SMD.
- Zmiany dotyczą podstawy, paneli I/O, dokumentacji, kontroli i wizualizacji. Zachowaj licencje i oznaczenie prototypu. W razie niewiadomej rozstrzygającej o rzeczywistym montażu zapytaj właściciela o konkretny wymiar, równolegle wykonaj pozostałe prace.

## 1a. Weryfikacja pliku właściciela i decyzja przed wdrożeniem

**Najpierw wykonaj próbę z pięcioma standardowymi tulejami 6 mm oraz zmodyfikowanym dnem pod RAM.** Podparcie głównej PCB i podparcie wolnego końca RAM to dwa odrębne zadania. Zmiana tulei na płytę albo wydruk o tej samej wysokości nie zwiększa luzu pod RAM.

Najpierw zweryfikuj §5 i §6. Druk 3D rozważ tylko jako rezerwę dla problematycznego dystansu lub małej podpórki RAM. Nie twórz osobnego katalogu dla wydruków.

### Co sprawdzono 13.12.2026

Plik `C:\Users\pawel\Documents\Foremka\a600-with-chipramext.fmk` ma SHA-256 `99BAD69EA433AF373EB6FDBDE2EF8A83764E2DD4CC71A68EA633CD41AB5D2A0D`. W tej sesji bez aktywnego narzędzia ForemkaCAD MCP odczytano archiwum FMK bezpośrednio i sprawdzono geometrię przez FreeCAD/Part. Wyniki dotyczą zapisanego pliku. To kontrola przekrojów i styków, bez symulacji ugięcia, obciążenia gniazd i naprężeń po skręceniu.

1. Otwórz kopię archiwum przez `zipfile.ZipFile`, odczytaj `manifest.json → document → state`. W badanej wersji są 529 wpisów `bodies`, 104 operacje i 531 profili. Operacja `feat-101` ma trzy profile i jeden wpis bryły. Wartości ze starszego skryptu w §4 dotyczą innych plików.
2. Iteruj po `features` raz na operację. Dla każdego `params.regionBreps` odczytaj `blobs/{__blob__}.brep` przez `Part.Shape().importBrepFromString` na zachowanym obiekcie Shape. Powiąż etykiety przez `featureId`. Nie powtarzaj wszystkich profili dla każdej bryły zbiorczej. Sprawdź typ operacji, normalną i kierunek przed wyciągnięciem. Tu wszystkie operacje są typu `new / oneSide`, normalna +Y Foremki. Wysokość złożenia to Y Foremki + 3,76. Głębokość PCB to Z Foremki.
3. Dla porównania powierzchni skopiuj dolny profil podpory, przesuń na poziom badanego przekroju i policz pole `common` z profilem laminatu lub dna. Osobno sprawdź wysokości powierzchni. Odstępy w rzucie mierz po sprowadzeniu profili na wspólną płaszczyznę. Weryfikuj brakujące spoiny i wyprowadzenia w KiCad oraz na egzemplarzu.
4. W pliku są `Base_upper`, `RAM_support` i `Rest_1` do `Rest_5`. Brakuje dolnej warstwy dna Z 0–1,5. Model pokazuje górną warstwę z otworem 106 × 35 mm. Spodziewane luzy do dna kieszeni są obliczone po dodaniu brakującej warstwy według §5.2. Do powtórnej próby odtwórz ją z otworami i wentylacją. Brak kolizji z pustą przestrzenią w FMK nie potwierdza wykonalności gotowego dna.

### Wyniki dla podpór z FMK

Wysokość każdej podpory wynosi 6 mm. Każdy pierścień styka się całą powierzchnią z A600 i z `Base_upper`. Tabela podaje pole na jednym końcu oraz nominalną odległość od zewnętrznego promienia 3,2 mm do najbliższej obwiedni elementu `Under_*` w rzucie XY. Wartości nie obejmują spoin, padów THT, przesunięcia śruby ani nakrętki.

| Model | Oś | Pole styku mm² | Odstęp do SMD mm |
|---|---|---:|---:|
| Rest_1 | H1 | 23,09 | 1,66 |
| Rest_2 | H2 | 23,09 | 20,42 |
| Rest_3 | H3 | 23,09 | 2,84 |
| Rest_4 | MT5 | 20,83 | 43,13 |
| Rest_5 | MT6 | 20,83 | 3,64 |

**H3 wymaga osobnego sprawdzenia.** Po przejrzeniu 424 padów przelotowych w A600Reborn i odjęciu pięciu mocowań znaleziono przy H3 prostokątny pad 1 CN14, 1,4 × 1,4 mm, środek (287,020, 151,384). Od osi H3 do najbliższego narożnika pada jest ok. 3,365 mm. Pomiar profilu Rest_3 do prostokąta pada daje **0,165 mm**. FMK nie modeluje tam spoiny. Dla okrągłego końca Ø6,0 nominalnie zostaje ok. 0,365 mm, dla Ø5,5 ok. 0,615 mm. Dla sześciokąta 5,5 mm pod klucz średnica po narożach wynosi ok. 6,35 mm. Sprawdź najgorszy obrót, podkładkę i łeb po drugiej stronie. Nie utożsamiaj szerokości pod klucz ze średnicą.

### RAM w zapisanym złożeniu

Przy wsunięciu 7 mm w obrębie proponowanej kieszeni mieszczą się wszystkie 80 modelowanych końcówek CONN1 oraz cztery elementy schodzące poniżej górnej powierzchni pełnego dna. Na płaskim dnie kolizje wyniosłyby 0,44 mm dla pinów, 0,24 dla C7 i L1, 0,34 dla D1 i 0,84 dla C8. Sprawdź także pozostałe wyprowadzenia, których model nie odtwarza w całości. Sama wymiana tulei nie rozwiązuje tej kolizji.

Modelowa podpórka RAM 45 × 3,4 × 2,26 mm styka się z laminatem na 153 mm². Najbliższym modelowanym elementem spodnim jest L1 w odległości 4,665 mm w rzucie. Podpórka kończy się 0,5 mm przed krawędzią kieszeni, a między kieszenią i szczeliną przy Y 170 pozostaje 0,5 mm górnej warstwy. Nie traktuj takiego paska jako samodzielnego mostka w wersji przelotowej. Podpórka w FMK wymaga oparcia na odtworzonym dnie kieszeni. Przy oknie przelotowym trzeba zachować pod nią pas dna lub zmienić jej mocowanie.

### Opcjonalne dystanse drukowane 3D i warunki wygenerowania STL

1. Zacznij od przymiarki standardowej tulei z rzeczywistymi okuciami. Dla H3 odejmij od 3,365 mm promień końca, możliwe przesunięcie osi w otworach, nadlew lutu poza pad, odchyłkę wykonania i wymagany luz. Przy wyniku niedodatnim wybierz węższy koniec lub profil asymetryczny z ustaleniem obrotu. Jeśli problemem jest tylko suma długości wkręcanych gwintów, rozważ gładką tuleję i pojedynczą śrubę przelotową. Sprawdź również stronę górną.
2. Gdy gotowe tuleje nie przejdą przymiarki, wykonaj parametryczny dystans izolacyjny. Pierwszy test to wysokość końcowa 6,00 mm, otwór przelotowy pod M3 nominalnie Ø3,4, wąska powierzchnia górna Ø5,5 i szersza stopa dopasowana do wolnego obszaru dna. To geometria próbna. Sprawdź grubość ścianki, odkształcenie i pole oparcia po przesunięciu śruby, zwłaszcza dla większych otworów MT5/MT6. Unikaj gwintu bezpośrednio w cienkiej ściance wydruku. Dla H1/MT6 sprawdź połączenie z 07. Przy profilu D zabezpiecz orientację podczas skręcania.
3. Jeżeli potrzebna jest tylko podpora RAM, pozostaw tuleje pod A600. Zaprojektuj osobny detal oparty na istniejącym materiale dna. Wysokość końcowa razem z klejem i ewentualną warstwą elastyczną ma odpowiadać zmierzonej szczelinie pod wolnym laminatem bez unoszenia modułu. 2,26 mm dotyczy tylko kieszeni 1,5 mm i nominalnego zestawu. Dla 0,76 mm rozważ cienką podkładkę zamiast wydruku, jeśli proces nie utrzyma wymaganej wysokości.
4. Jeśli wybrano druk, dodaj źródło parametryczne `scripts/generate_supports.py` i wygeneruj w `stl/6mm/` wyłącznie potrzebne modele, np. `pcb_spacer_6mm.stl`, `pcb_spacer_h3_6mm.stl` i `ram_rest_pocket.stl`. Podaj w BOM liczbę sztuk, przypisanie do osi, orientację oraz śruby. Dodaj linki PL/EN tylko w odpowiednich kartach.
5. Zweryfikuj zamknięcie siatki, zgodne normalne, dodatnią objętość, jedną spójną bryłę na detal, brak samoprzecięć oraz jednostki mm po ponownym imporcie STL. Ustaw podstawę na Z 0. Zmierz wysokość i średnice w zaimportowanym modelu. Powtórz kontrolę kolizji z §9 z tymi detalami, także dla przesuniętej osi. Zrób wydruk próbny otworu i pięciu podpór, sprawdź wysokości po wydruku, płaskość oraz zachowanie po dokręceniu i nagrzaniu. Uwzględnij rozszerzenie pierwszej warstwy i trwałe odkształcenie pod naciskiem. Nie kwalifikuj materiału na podstawie samego renderu.
6. W raporcie rozdziel wynik dla standardowych tulei, wydruków i podparcia RAM. Zapisz konkretną przyczynę zastosowania lub pominięcia STL. Gdy brakuje pomiarów, poproś o zdjęcie spodu REV 1.5 przy H3/CN14 z miarką, średnicę lub rozmiar tulei pod klucz, wysokość spoiny i pomiar H z §10.

## 2. Inwentaryzacja i punkt odniesienia

Pracuj w `C:\Users\pawel\GITHUB\A600_CrystalCase`. Zacznij od [CZYTAJTO.md](CZYTAJTO.md), [README.md](README.md) i trzech skryptów w [scripts](scripts/). Sprawdź bieżący stan przed edycją. Dotychczas w `dxf/` było 20 DXF, a w każdym z dwóch katalogów instrukcji 30 kart montażowych, 6 porównań i indeks. Plików próbek nie wliczaj do DXF produkcyjnych.

### Źródła lokalne

Docelowy moduł właściciela najprawdopodobniej odpowiada [Archi-TECH PiggyBackNot v2, produkt 207](https://programatory.archi-tech.com.pl/pl/p/Chip-RAM-1MB-Amiga-600-PiggyBackNot-v2/207). Porównaj zieloną wersję z galerii z fotografią zamontowanego modułu. Pięć zdjęć przedstawia stronę ze złączem. Brakuje widoku spodu i wymiaru od spodu A600 do najniższego punktu rozszerzenia. Nie kopiuj wycięć C7, C8, D1 i L1 z OpenAmiga do projektu dla PiggyBackNot v2 bez sprawdzenia. Przed ustaleniem profilu dna zmierz H według §10 oraz położenie wystających lutów i elementów względem krawędzi modułu.

| Dane | Ścieżka |
|---|---|
| A600Reborn | `C:\tmp\A600Reborn\A600_Svideo_Working\KiCAD\Amiga600.kicad_pcb` |
| OpenAmiga 1 MB | `C:\tmp\OpenAmiga600RamExpansion\OpenAmiga600RamExpansion.kicad_pcb` |
| Rysunek złącza | `C:\tmp\OpenAmiga600RamExpansion\doc\10156.pdf`, sekcja **80 Pin** |
| Replika i klapka | `C:\Users\pawel\Downloads\a600_case_stl\uploads_files_3116956_A-600_Bot.STL` oraz `uploads_files_3116956_A-600_Cap.STL` |
| Modele robocze Foremki | `%TEMP%\A600-RAM-CAD-6mm\A600Reborn_1MB.foremka`, `A600Reborn_1MB_6mm.foremka` |
| Zdjęcia właściciela | `C:\Users\pawel\Pictures\20261212_235937.jpg`, `20261213_150852.jpg`, `20261213_150858.jpg` |

Oryginalna płyta ze zdjęć to Commodore A600 REV 1.5 z modułem Archi-TECH. A600Reborn i OpenAmiga są odniesieniami projektowymi. Nie przenoś automatycznie wyników na Archi-TECH, AmigaKit ani inną rewizję. Nie kopiuj prywatnych zdjęć ani całych repozytoriów źródłowych do publikacji.

### Przygotowanie w PowerShell

```powershell
$py = 'C:\Program Files\FreeCAD 26.3\bin\python.exe'
$pcb = 'C:\tmp\A600Reborn\A600_Svideo_Working\KiCAD\Amiga600.kicad_pcb'
$ram = 'C:\tmp\OpenAmiga600RamExpansion\OpenAmiga600RamExpansion.kicad_pcb'
$cad = Join-Path $env:TEMP 'A600-RAM-CAD-6mm'
& $py -B -V
& $py -B -c "import FreeCAD, Part; print(FreeCAD.Version()[:3])"
Test-Path -LiteralPath $pcb
Test-Path -LiteralPath $ram
Get-ChildItem -LiteralPath $cad -ErrorAction SilentlyContinue
$baseline = Join-Path $env:TEMP ("CrystalCase-before-" + [guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $baseline | Out-Null
Get-ChildItem -LiteralPath dxf -Recurse -File -Filter *.dxf |
    Get-FileHash -Algorithm SHA256 |
    Export-Csv -NoTypeInformation -Path (Join-Path $baseline 'dxf.csv')
```

W tej instalacji alias `python.exe` z WindowsApps wcześniej nie działał. Użyj wskazanego Pythona FreeCAD albo wykryj lokalną instalację. Dla kontroli regresji skopiuj do unikalnego katalogu tymczasowego istniejące skrypty i wyjścia, które planujesz generować. Porównuj pliki na dysku. Nie nadpisuj zmian właściciela niezwiązanych z zadaniem.

Modele z TEMP mogą zniknąć. Jeśli ich nie ma, odbuduj je z KiCad według §3–4. Docelowe generatory nie mogą wymagać tego katalogu, konkretnego konta Windows ani połączenia z Foremką do zwykłego odtworzenia DXF i instrukcji.

## 3. Współrzędne i wartości kontrolne

Wszystkie liczby w mm. Przyjmij X od lewej, Y od tyłu ku przodowi, Z od zewnętrznego spodu dna. Początek XY płyty KiCad jest w jej lewym tylnym narożniku. Przesunięcia dodawaj dokładnie raz.

| Wielkość | finger_only | m3 |
|---|---:|---:|
| Obrys zewnętrzny 01 i 02 | 329 × 206 | 345 × 222 |
| Przesunięcie ścian względem dna | 0 | 8 w obu osiach |
| Z KiCad do współrzędnych dna | (+6, +6) | (+14, +14) |
| Z dna | 0–3 | 0–3 |
| Z tulei | 3–9 | 3–9 |
| Z laminatu A600 | 9–10,6 | 9–10,6 |
| Z pokrywy | 69–72 | 69–72 |
| Prześwit nad laminatem | 58,4 | 58,4 |

Zachowaj osie pięciu mocowań. Wymiary otworów dna są średnicami. Nie zmieniaj ich na podstawie mniejszych otworów słupków repliki.

| Punkt | X, Y KiCad | X, Y dna finger_only | X, Y dna m3 | Ø dna |
|---|---|---|---|---:|
| H1 | 311.912, 22.352 | 317.912, 28.352 | 325.912, 36.352 | 3.4 |
| H2 | 5.080, 188.976 | 11.080, 194.976 | 19.080, 202.976 | 3.4 |
| H3 | 282.956, 150.622 | 288.956, 156.622 | 296.956, 164.622 | 3.4 |
| MT5 | 158.496, 187.960 | 164.496, 193.960 | 172.496, 201.960 | 3.8 |
| MT6 | 274.066, 96.393 | 280.066, 102.393 | 288.066, 110.393 | 3.8 |

MT1–MT4 to szczeliny, MT7 nie jest przelotowy. H1 i MT6 współdzielą mocowania z 07. Kolumny narożne obudowy M3 o długości 66 mm pozostają oddzielnym układem.

**Uwaga na model tymczasowy.** W nim początek wysokości to spód PCB RAM. Aby przejść do układu powyżej, dodaj 3,76 mm do wysokości modelu. Foremka raportuje `[X, wysokość, głębokość]`. W użytych skryptach szkic na `plane.xy` ma punkty `[X,-Y]`, wyciąganie idzie do góry. Sprawdź orientację po MT5, MT6 i P9. Nie dodawaj rantu 8 mm do współrzędnych samych ścian.

## 4. Połączenie A600 z RAM i krytyczne założenia

1. Wczytaj oba pliki KiCad. Czytaj całe bloki modułów, ich obrót, stronę i lokalne położenia padów. Przy starej składni KiCad dla kąta θ zastosuj `x = x0 + u cos θ + v sin θ`, `y = y0 − u sin θ + v cos θ`. Sprawdź transformację na padach o znanym położeniu. Pracuj we wspólnym widoku z góry, bez podwójnego odbijania B.Cu.
2. Odtwórz Edge.Cuts A600 (316,992 × 194,056), łuki i oba ścięcia P9. P9 ma boki X 184,658 i 236,728, koniec Y 129,540. Początek P9 w KiCad to (185,928, 125,857). Nie używaj prostokąta zastępującego całą płytę.
3. Obrys RAM w pliku modułu ma X 114,300–198,628 i Y 53,340–101,600, R1,27. Grubości obu laminatów wynoszą 1,6. CONN1 zaczyna się w (118,110, 67,818). Po wyrównaniu pinów X lewego brzegu RAM w układzie A600 wynosi 182,118. Sprawdź wszystkie 80 numerów i zgodność ich osi X. To test mechaniczny, nie test połączeń elektrycznych.
4. Nominalne wsunięcie w symulacji wynosi 7,00. Wtedy początek Y RAM wynosi `129,54 − 7 = 122,54`, a koniec 170,80. Traktuj to jako założenie. Dla próby wrażliwości przelicz też 6,35 i 7,62 mm. Są to scenariusze geometryczne, nie gwarantowany zakres pracy. Zweryfikuj obecny schemat `chip_ram_fit.svg`, który używał innego przybliżenia pozycji Y.
5. Złącze 4UCON 10156 ma korpus 8,88, szczelinę 1,90 oraz końcówkę lutowniczą 2,80 ± 0,38 od powierzchni montażowej. Przyjmując oś w połowie korpusu, różnica poziomów spodów laminatów to `8,88 / 2 + 1,60 − 0,80 = 5,24`. Spód RAM w złożeniu ma Z 3,76. Do płaskiego dna zostaje 0,76. Pin wystaje 1,20 nominalnie, do 1,58 przed uwzględnieniem lutu. Nad pełnym dnem nominalna kolizja wynosi 0,44. Nie odejmuj ponownie 3 mm grubości dna.
6. W modelu było 104 otworów THT na RAM, w tym 80 na CONN1. Uwzględnij także RTC, baterię, J1 i opcjonalny C9. Na spodzie uwzględnij C7, C8, R1–R6, D1 i L1. Jedenasty footprint B.Cu to logo. C8 modelowano jako element wysoki na 1,6 mm. To przybliżenie. Pozostałe wyprowadzenia i spoiny bez wymiarów opisz jako niezweryfikowane.
7. W replice `Bot.STL` górne powierzchnie słupków są na Y 5,30. W `Cap.STL` wnętrze klapki ma Y 1,80, lokalne występy 3,70. Różnica 3,50 przy zlicowaniu spodu nie wyjaśnia modelowego obniżenia 5,24. Nie koryguj na tej podstawie złącza ani nie deklaruj zgodności fizycznej. Kształt i wysokości otworów I/O przenieś według §7.

### Liczby z wcześniejszej próby ForemkaCAD

- Odstęp powierzchni obu laminatów przy P9 wynosił 3,64. W uproszczonej szczelinie było 0,15 nad i pod językiem. Modelowy luz boczny 0,01 wynika z założonej szerokości otworu. Nie używaj go jako tolerancji produkcyjnej.
- Model bez dna miał 522 bryły, z dnem próbnym 530. To wskazówki diagnostyczne dla dawnych skryptów. Przy zmianie sposobu grupowania lub dodaniu warstw liczba brył może być inna.
- W starszej próbie powielono bryły spodnie. Generując seriami po 30, przekazuj wyłącznie bieżący wycinek listy. Kontroluj liczbę i unikalność pozycji. W badanym pliku A600 było 230 footprintów 1206 i 29 footprintów 1210 od spodu.

## 5. Dno 01 z plexi 3 mm dla tulei 6 mm

**Najpierw rozwiąż kolizje pod RAM, potem generuj katalogi.** Punktem wyjścia jest `bottom()` w [generate_dxf.py](scripts/generate_dxf.py). Nie podmieniaj wspólnego starego dna. Przygotuj nowy profil dna 3 mm dla każdej rodziny. Zmień miejscowo układ szczelin pod RAM. Pozostaw pięć osi montażowych z §3. Przed wycięciem całego dna wykonaj próbkę obszaru RAM w skali 1:1 i sprawdź ją z osadzonym modułem.

### 5.1. Preferowana próba laserowa

1. Obecne dno ma 7 szczelin 104 × 3, R1,5. W układzie **PCB** ich środek X wynosi 224,282, a Y kolejno 122, 130, 138, 146, 154, 162, 170. W układzie dna finger_only X wynosi 230,282. Nie pomyl tych układów.
2. Przy wsunięciu 7 mm cztery rzędy pinów CONN1 mają Y 137,018 / 138,918 / 140,818 / 142,718 w układzie PCB. Tylko 40 z 80 pinów mieściło się w szczelinach. Przy skrajnych próbach z §4 było to 20 z 80. Nie pozostawiaj starego wzoru bez ponownej analizy.
3. Zbuduj obrysy spodnich elementów i końcówek z zapasem na rzeczywiste spoiny, niepewność osadzenia i błąd cięcia. Dla każdej pozycji RAM wyznacz części schodzące do Z ≤ 3 mm plus przyjęty luz. Zapisz jawnie wartości założeń. Nie sprawdzaj wyłącznie środków pinów.
4. Zastąp kolidujące szczeliny jednym podłużnym oknem przelotowym pod czterema rzędami CONN1 oraz lokalnymi wycięciami pod C7, C8, D1 i L1. Sprawdź również RTC, baterię i J1. To punkty startowe dla OpenAmiga. Dla Archi-TECH najpierw ustal rozmieszczenie elementów od spodu. Scal przecinające się kontury. Zachowaj wentylację, pola pod śruby i pas pod wolnym końcem RAM. Nie wycinaj całego prostokąta kieszeni CNC na wylot.
5. Sprawdź najwęższe mostki między wycięciami i przy obrzeżu. Podaj wartość i położenie, także po kompensacji procesu. Nowe mostki poniżej 3 mm potraktuj jako sygnał do przeglądu, nie jako uniwersalną regułę technologiczną. Sprawdź, czy przez otwór od spodu nie można nacisnąć płytki lub pinów i czy podparcie nie zamyka wentylacji.
6. Przy płaskim dnie masz tylko 0,76 mm pod czystym laminatem. Do podparcia potrzebna jest odpowiednio dobrana cienka warstwa izolacyjna albo inny zweryfikowany detal. Nie wkładaj pod RAM pełnego odcinka plexi 3 mm. Sprawdź możliwość montażu bez wymuszania ugięcia P9. Jeśli wariant wymaga dodatkowego materiału, ujawnij go w BOM.

### 5.2. Rezerwa CNC, jeśli rozwiązanie laserowe nie przejdzie testu

W dotychczasowym modelu frezowanie od wewnątrz odwzorowano dwiema bryłami po 1,5 mm. W produkcji jest to jedno dno 3 mm z kieszenią. Parametry próby podano w układzie PCB.

| Element | Parametry próby |
|---|---|
| Kieszeń | X 171–277, Y 133–168, głębokość 1,5 od góry |
| Dno kieszeni | Z 1,5, pod laminatem RAM 2,26 |
| Podpora RAM w kieszeni | X 190–235, Y 164,1–167,5, wysokość 2,26 od dna kieszeni |
| Luz pod pinem 4UCON | 1,06 nominalnie, 0,68 przy maksymalnej długości samego pinu |
| Luz pod modelowanym C8 | 0,66 |

Model zachowywał szczeliny przelotowe. Sprawdź resztkową grubość, naroża pod frez, sztywność i możliwość wykonania podpory. Jej wysokość jest nominalna i wymaga przymiarki. Zweryfikuj, czy podpora mieści się między szczelinami dla wszystkich rozpatrywanych przesunięć.

Jeżeli wybierzesz CNC, rozdziel operacje przelotowe i kieszeń. Najprościej przygotować oddzielny plik kieszeni w tych samych osiach, z opisem strony i głębokości. Nie eksportuj kieszeni jako przelotowej warstwy CUT. W kartach i BOM odróżnij plik operacji od osobnej części. Nie publikuj dwóch wzajemnie sprzecznych den pod jedną nazwą.

## 6. Podparcie PCB i mocowanie

### Tuleje 6 mm

- Zamodeluj 5 tulei o wysokości korpusu 6 mm z rzeczywistą szerokością, gwintem i podkładkami. Sprawdź kolizje przy H1, H3, MT6, szczególnie EC597 i CN14. Nie zaliczaj wystającego trzpienia do wysokości korpusu.
- **Nie kopiuj długości śrub z wariantu 12 mm.** Dla tulei przelotowej żeńsko-żeńskiej policz osobno wejście śruby od dołu i od góry. Odejmij rzeczywistą grubość materiału oraz podkładek od długości pod łbem. Oba wejścia muszą zmieścić się w dostępnym gwincie z rezerwą. Przy dwóch śrubach 6 mm przez dno 3 mm i PCB 1,6 mm bez podkładek suma wejść wynosi 7,4 mm. Ten układ nie mieści się w 6 mm.
- Dla 07 sprawdź trzpienie przedłużeń H1 i MT6. W BOM podaj zweryfikowane elementy lub zakresy i wymagany pomiar. Nie wymyślaj długości gwintu bez rysunku tulei.

## 7. Docelowe DXF i kontrola I/O

Dodaj tylko dwa dna i cztery wspólne panele I/O w poniższych ścieżkach względem `dxf/`.

```text
6mm/
  common/
    03_rear_io_3mm.dxf
    04_right_io_3mm.dxf
    04_right_io_gotek_usb_3mm.dxf
    05_left_pcmcia_3mm.dxf
  finger_only/01_bottom_finger_only_3mm.dxf
  m3/01_bottom_m3_3mm.dxf
```

Oczekuj 26 DXF łącznie z 20 istniejącymi, przed ewentualnymi osobnymi plikami obróbki CNC. Pokrywy 02 pobieraj nadal z `dxf/{family}/`, fronty 06 i `gotek_carrier_3mm.dxf` z `dxf/common/`.

### Tabela kontrolna dla 6 mm

Wartości w mm w lokalnym układzie płaskiego panelu. Pierwsza współrzędna jest pozioma w DXF, druga odpowiada Z w złożeniu. Sprawdź środki obwiedni konturów i wymiary przed kompensacją rzazu.

| Panel i port | Poziomo | Z środka | Szerokość × wysokość lub średnica |
|---|---:|---:|---|
| 03 zasilanie | 17,510 | 22,45 | 19 × 19,5 |
| 03 HDMI w miejscu RF | 45,878 | 18,70 | 30 × 12 |
| 03 composite | 69,694 | 19,55 | Ø12,7 |
| 03 RGB | 102,779 | 17,80 | 50 × 16,2 |
| 03 audio L/R razem | 142,084 | 19,90 | 25 × 12 |
| 03 serial | 183,656 | 17,80 | 53 × 16,2 |
| 03 parallel | 240,586 | 17,80 | 53 × 16,2 |
| 03 zewnętrzny DB23 | 295,809 | 17,80 | 50 × 16,2 |
| 04 oba DE-9 razem | 128,476 | 18,20 | 64 × 12 |
| 04 tylko USB Goteka | 62 | 44 | 16,5 × 8,5 |
| 04 tylko przyciski Goteka | 86 i 98 | 44 | Ø6,5 każdy |
| 05 PCMCIA | 129,825 | 15,10 | 60 × 6,8 |

1. Użyj `port_window(port, standoff)`. Kontroluj wzór `Z = 3 + standoff + (low + high)/2 - 5.3`. Otwory portów mocowanych do PCB są 6 mm niżej niż w 12 mm i 12 mm niżej niż w 18 mm. Boczne USB i przyciski Goteka również obniż zgodnie z osobnym wzorem `GOTEK_FACE_Z = 38 + standoff`. Nie przesuwaj frontu GTI, zębów ani obrysu.
2. Policz zamknięte kontury razem z obrysem. Dla 03, 04 DE-9, 04 USB i 05 powinno wyjść kolejno 9, 2, 5 i 2. Porównaj obrysy z 12 mm, łącznie z kierunkiem montażu i położeniem każdego zęba.
3. Zmierz najmniejszy mostek między otworami oraz od okien do krawędzi i wycięć. Sprawdź szczególnie okolice RGB, gdzie spodziewana wartość kontrolna wynosi ok. 1,735 mm. Zapisz miejsca minimum i ustal wykonalność dla rzeczywistego rzazu i PMMA. Jeśli wynik odbiega od przewidywań, pokaż pomiar. Nie rozciągaj okien w pionie, by ukryć błąd ustawienia PCB.

## 8. Kolejność zmian w kodzie

### 8.1. Model danych i generator DXF

1. Dodaj wysokość 6 do obsługiwanych wartości 12 i 18 mm. Pozostaw 12 mm jako domyślną wysokość.
2. W [generate_dxf.py](scripts/generate_dxf.py) sprawdź `main`, `generate_variant`, `parts`, `bottom` i `m3_joinery_plate`. Obecny filtr pomija części inne niż I/O poza 12 mm. Rozdziel generowanie części wspólnych, trzech wysokości ścian i dwóch nowych den. Przekazuj wariant jawnie. Zachowaj istniejące wartości domyślne i kolejność zapisu oryginalnych plików.
3. Rozszerz `bottom(m3_columns)` o wybór geometrii §5. Generuj ją w układzie właściwym dla tej funkcji. Dla m3 uwzględnij przejście z +6 na +14 dokładnie raz. Sprawdź, czy operacje scalania wycięć usuwają przecinające się odcinki i pozostałości starych szczelin.
4. Uzależnij wynik generatora tylko od danych dostępnych w projekcie. Jeśli potrzebujesz KiCad do wyznaczenia profili, oddziel ekstrakcję od generowania. Zachowaj lokalnie minimalny zestaw parametrów z jednostkami, źródłem i opisem tolerancji. Unikaj zależności publicznego generatora od prywatnych katalogów i działającego MCP.
5. Najpierw wygeneruj DXF w roboczej kopii. Sprawdź §7 i §10 przed generowaniem kart. W razie kolizji zmień parametr lub funkcję źródłową i powtórz kontrolę.

### 8.2. Karty montażowe i szablony

W [generate_guides.py](scripts/generate_guides.py) wykonaj kolejno poniższe zmiany.

1. Generuj instrukcje dla wysokości 6, 12 i 18 mm. Sprawdź `STANDOFFS`, `OUT`, `main` i `generate_catalog`. Twórz katalogi z §1, zachowując istniejący schemat nazw plików i indeksów.
2. W `kit` oraz lokalnym `plate` rozróżnij 01 i 02. Tylko dno 6 mm otrzymuje nowy prefiks rodziny. Ściany 03–05 obu rodzin dla 6 mm mają ten sam prefiks `6mm/common`. Obsłuż `carrier_mode` niezależnie od podparcia. 07 jest obowiązkowy dla GTI, opcjonalny dla boku USB bez GTI, a w pozostałych konfiguracjach pomijany.
3. Sprawdź, czy wykaz i rysunek zestawu pokazują właściwe dno 01, panele 03–05 i status nośnika 07. Uwzględnij pięć tulei 6 mm w wykazie okuć.
4. W `instructions`, `guide`, `comparison` i indeksach dodaj opisy PL i EN, wykaz okuć, linki do wszystkich potrzebnych DXF, kolejność montażu, orientację podstawy i kontrolę P9. Oddziel okucia obudowy m3 i mocowanie 07 od tulei PCB. Opisz przymiarkę bez dokręcania, kontrolę płaskości i dopiero potem zamknięcie obudowy.
5. Dla każdej rodziny i pokrywy `plain/oled/box` sprawdź iloczyn boków `de9/usb` i frontów `vent/oled/gti`. Pięć zestawów montażowych oraz jedno porównanie na pokrywę daje 30 + 6 kart na konfigurację. Porównanie USB + GTI odsyła do GTI + DE-9 w tej samej rodzinie, pokrywie i konfiguracji podparcia. Wyklucz listę cięcia z karty porównawczej.
6. Wywołuj `io_template` raz dla każdej wysokości. Dodaj `samples/io_6mm_a3.svg` z kontrolką 100 mm i skalą wydruku 1:1. Zachowaj szablon GTI A4 i próbkę RCA. Uzupełnij README i CZYTAJTO o wybór trzech konfiguracji, linki, widoki i ograniczenia. Zachowaj wideo, licencję i dotychczasowe odsyłacze.


### 8.3. Wizualizacje

1. W [visualize_assembly.py](scripts/visualize_assembly.py) rozszerz `main`, `add_enclosure` i `build_scene` o `--standoff 6`. Wybierz właściwe dno 01 i katalog `renders/6mm/`. Zachowaj domyślne 12 mm i pierwszeństwo jawnego `--out-dir`.
2. Pobieraj kontury z finalnych DXF. Przedstaw otwory, wybrania, elementy mocujące, A600 i RAM. Pokaż pięć tulei na Z 3–9. Sprawdź zgodność układu m3 z §3. Dla nośnika 07 zweryfikuj założenie `pcb_z + 32 = 41 mm` względem pozycji gniazda, przycisków i okuć. Dla GTI sprawdź niezależnie LCD, enkoder, mocowania i trasę przewodów.
3. W `renders/6mm/` przygotuj `assembly_front-right.svg`, `assembly_rear-left.svg`, `chip_ram_fit.svg`. Na przekroju podpisz wymiary, P9, najniższe piny, kieszeń lub okno, podporę RAM i najmniejszy luz.
4. Odwzoruj zestaw `finger_only_gti.foremka`, `finger_only_gti_front.jpg`, `finger_only_gti_rear.jpg`, `finger_only_gti_views.png` z katalogu 12 mm dla 6 mm. Użyj nowych złożeń. Nie kopiuj starych obrazów pod nową nazwą. Zapisuj tylko materiały, których używa dokumentacja. Otwórz gotowe widoki i sprawdź widoczność RAM, czytelność etykiet i poprawne strony portów.

## 9. Kontrola geometryczna przez ForemkaCAD i niezależnie

1. Wyszukaj narzędzia ForemkaCAD w MCP, sprawdź listę, schematy, status i otwarte karty. Nie modyfikuj otwartych dokumentów właściciela. Utwórz nową kartę lub okno przez dostępne polecenie UI `app.newWindow`, odczekaj do gotowości i podawaj jawny identyfikator karty w kolejnych wywołaniach, jeśli narzędzie go przyjmuje. Nie odrzucaj niezapisanych zmian.
2. Jeżeli integracja nie jest widoczna, sprawdź lokalną sekcję `[mcp_servers.ForemkaCAD]` w `$HOME\.codex\config.toml` bez wypisywania pliku ani sekretów. Jeżeli serwer działa i środowisko pozwala na lokalne MCP, użyj skonfigurowanego adresu pętli zwrotnej (wcześniej `http://127.0.0.1:47616/api/mcp`). Pobierz autoryzację ze wskazanej zmiennej środowiska, zwykle `FOREMKA_AUTH`. Prefiks Bearer stosuj dokładnie raz. Nie zapisuj tokenu w pliku ani w logach.
3. Przy połączeniu bezpośrednim użyj JSON-RPC, POST z `Content-Type: application/json` i `Accept: application/json, text/event-stream`. Wykonaj `initialize` z wersją 2025-03-26, `capabilities` i `clientInfo`, potem `notifications/initialized`, `tools/list` i `tools/call`. Uwzględnij wynegocjowaną wersję protokołu, otrzymany nagłówek sesji oraz dane SSE. Gdy brak dostępu, odnotuj to w raporcie i kontynuuj kontrole lokalne. Nie deklaruj sprawdzenia w MCP bez faktycznego wyniku.
4. Sprawdź referencję języka Foremka. Do `run_script` przekaż treść przez `[IO.File]::ReadAllText($path)` z absolutną ścieżką. Unikaj serializacji metadanych obiektu PowerShell. Jeśli wynik zawiera `stillRunning`, sprawdź status i `finishedLate` przed ponownym uruchomieniem, by nie powielić brył.
5. Zacznij od jednego złożenia `finger_only / plain / de9 / gti / 6mm`. Nadaj unikalne nazwy bryłom. Zmierz dno, PCB, P9, RAM i poziom 07 narzędziami `inspect_body` oraz `measure` według aktualnego schematu. Zestawiaj rzeczywiste bryły, a nie same obwiednie. Przy `interference` dziel sprawdzenia na partie do 12 jednoznacznych obiektów. Uwzględnij pary z różnych partii. Powtarzające się nazwy mogą wybrać więcej brył niż przewidziano.
6. Zapisz wyniki osobno dla par RAM–dno, RAM–tuleje, piny–podpora, PCB od spodu–tuleje, komponenty–okucia, 07–PCB, porty–ściany i LCD–obudowa. Oddziel prawidłowy styk od przenikania i zamierzonych połączeń gwintowych. Dla każdej kolizji podaj nazwy, położenie, zakres i sposób usunięcia. Brak przenikania nie dowodzi podparcia. Zmierz również szczeliny pod powierzchniami podparcia.
7. Powtórz dla rodziny `m3` z GTI. Sprawdź także bok USB z nośnikiem i bez niego oraz pokrywy z dodatkowymi wycięciami. Zapisz widoki z viewportu. W FreeCAD/Part niezależnie odtwórz przekroje z wynikowych DXF i sprawdź odległości oraz objętości wspólne. Dla wszystkich 30 nowych zestawów wykonaj kontrolę programową z uwzględnieniem wspólnych podzespołów. Rozróżnij w raporcie zestawy otwarte w MCP od sprawdzonych wyłącznie automatycznie.

## 10. Testy odbioru i przekazanie

### Uruchomienie

Dodaj `scripts/validate_6mm.py` lub równoważne testy. Poniższe polecenia są docelowym interfejsem po wykonaniu zmian. Wykonuj je z katalogu głównego w przygotowanej kopii, potem po sprawdzeniu wyników w projekcie. Ustaw zmienne z §2. Przerwij serię przy pierwszym błędzie procesu.

```powershell
& $py -B scripts/generate_dxf.py
if ($LASTEXITCODE) { throw 'DXF' }
& $py -B scripts/generate_guides.py
if ($LASTEXITCODE) { throw 'Guides' }
& $py -B scripts/visualize_assembly.py --pcb $pcb --standoff 6
if ($LASTEXITCODE) { throw 'SVG' }
& $py -B scripts/validate_6mm.py
if ($LASTEXITCODE) { throw 'Validation' }
```

Po wygenerowaniu w oryginalnym katalogu zweryfikuj zapisany punkt odniesienia. W kopii roboczej przelicz ścieżki z CSV na ścieżki tej kopii przed porównaniem.

```powershell
foreach ($item in (Import-Csv -LiteralPath (Join-Path $baseline 'dxf.csv'))) {
    if (!(Test-Path -LiteralPath $item.Path)) { throw $item.Path }
    if ((Get-FileHash -LiteralPath $item.Path -Algorithm SHA256).Hash -ne $item.Hash) {
        throw "Regresja DXF $($item.Path)"
    }
}
```

### Lista odbiorowa

- [ ] Ponowna generacja z tymi samymi danymi daje identyczne DXF, MD i SVG. Stare 20 DXF zachowuje SHA-256. Warianty 12/18 zachowują dotychczasowe zestawy i działające odsyłacze.
- [ ] Walidator odczytuje zapisane pliki niezależnie od funkcji generujących. Sprawdza mm, zamknięcie, brak duplikatów, przecięć, zerowych odcinków i luźnych wysp. Kontroluje pasowanie zębów, pięć osi z §3 i tabelę §7. Dla współrzędnych nominalnych przyjmij próg testu numerycznego 0,01 mm. Tolerancję wykonania ustal oddzielnie.
- [ ] Wszystkie 3 indeksy prowadzą łącznie do 90 kart montażowych i 18 porównań. Każda karta ma PL/EN. Sprawdź lokalne linki MD, obrazy, wielkość liter, poprawność XML SVG, wariant 01 i ścian, wysokość tulei oraz status 07. Brak linków do katalogów prywatnych.
- [ ] Testy ujemne wykrywają dobór dna lub ścian 12 mm do 6 mm, GTI z USB jako zestaw do cięcia i brak 07 dla GTI. Wykonuj je na danych tymczasowych.
- [ ] Zapisano zestawienie prześwitów dla wszystkich badanych głębokości wsunięcia, wynik kontroli okuć, punktów podparcia i portów oraz listę brakujących modeli. Podaj wymiary przyjęte z dokumentacji i oszacowane osobno.
- [ ] Przed cięciem docelowym wydrukuj szablony 1:1, zmierz odcinek 100 mm i przymierz PCB, porty oraz moduł. Zmierz na spiętym zestawie H od spodu A600 do najniższego punktu RAM. Dla płaskiego dna luz wynosi `6 − H`, dla kieszeni 1,5 mm wynosi `7,5 − H` wyłącznie w jej obrębie. Przy oknie przelotowym sprawdź krawędzie, dolną płaszczyznę obudowy i blat. Wysokość podpory dobierz do wolnego fragmentu laminatu RAM po pełnym osadzeniu.
- [ ] W prototypie sprawdź, czy po dokręceniu PCB pozostaje płaska, RAM nie podnosi P9, a wtyki, karta PCMCIA, USB, przyciski i GTI działają bez nacisku na obudowę. Uwzględnij rzeczywistą grubość dna oraz wysokość tulei i ewentualnej podpórki RAM. Jeśli agent nie ma sprzętu, oznacz te próby jako oczekujące i przekaż właścicielowi instrukcję pomiaru.

### Raport końcowy agenta

Podaj ścieżki do indeksu 6 mm, nowych DXF i przekrojów, liczbę sprawdzonych zestawów, wyniki poleceń, minimalne prześwity i nierozstrzygnięte kwestie. Dla każdej rodziny osobno oznacz etap osiągnięty w CAD oraz stan próby fizycznej. Przy kolizji albo nieznanym krytycznym wymiarze wstrzymaj rekomendację cięcia danego wariantu. Nie ogłaszaj zgodności ze wszystkimi rozszerzeniami 1 MB na podstawie jednego modelu.

