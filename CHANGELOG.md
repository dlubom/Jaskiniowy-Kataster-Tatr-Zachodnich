# Changelog

Wszystkie istotne zmiany w projekcie "Jaskiniowy Kataster Tatr" są udokumentowane w tym pliku.

Format oparty jest o [Keep a Changelog](https://keepachangelog.com/), a wersjonowanie stosuje [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [v3.0.0] - 2026-12-18

### Zmiana formatu identyfikatorów

- Odwołania do otworów w `OBJECT_REF`, `gps_fix` i konfiguracji eksportu używają
  stałych identyfikatorów `O-…` z [KOT v3.0.0](https://github.com/dlubom/gps-kataster-obiektow-tatr/releases/tag/v3.0.0).
  Importery korzystające z dawnych ID sektorowych wymagają aktualizacji.
  Do powiązania starszych danych służy [tabela zmiany ID](https://github.com/dlubom/gps-kataster-obiektow-tatr/blob/v3.0.0/config/object-id-migration.csv).
  Numery jaskiń, nazwy stacji i współrzędne otworów pozostały bez zmian.

### Dodane

- Osobne archiwum `JKTZ-sektory-v3.0.0.zip` zawiera 74 zestawy SHP
  w 13 sektorach oraz listy `files.json` dla GIS i Potree. Sektor pochodzi
  z pomiaru Best. Główne archiwum zachowuje dotychczasowy układ eksportów.

### Zmienione

- Walidacja używa sprawdzonej kopii lokalnej migawki GPS. Eksport sektorów
  sprawdza zgodność pomiarów Best w CSV i GeoPackage oraz wycofuje własny
  katalog `exports/` po błędzie zapisu paczki sektorowej.
- Przy sprzecznych nazwach sektora walidator wskazuje plik, kod sektora,
  oba obiekty i obie nazwy. Rozróżnia też nieznany i powtórzony identyfikator obiektu.

## [v2.0.10] - 2026-12-13

### Dodane

- Do poligonu Jaskini Czarnej włączono 376 odcinków z archiwum Compass
  i dowiązano je do punktów 54, 61, 62 i 70 Borowca. Po wyłączeniu powtórzeń
  długość poligonu przed wyrównaniem wzrosła o 1 191,58 m do 4 876,01 m.
- W Walls można osobno obejrzeć 10 odłączonych ciągów Czarnej.
  Obejmują 178 odcinków o łącznej długości 852,34 m.

### Zmienione

- Po ukryciu powtórnych pomiarów w widoku 3D nadal widać dojścia do odnóg,
  m.in. do Korytarza Żyrafowego i Mleczarni w Czarnej. Te odcinki nie
  zwiększają długości poligonu. Ich kolor zmienia się wraz z zaznaczeniem.

## [v2.0.9] - 2026-12-07

### Dodane

- Dodano częściowe pomiary Jaskini pod Wantą (T.E-12.03) z Doliny Litworowej. Poligon zawiera 74 odcinki i 200 splajów. Deklinację wyliczono osobno dla każdej sesji na podstawie niepotwierdzonych dat zapisanych w PocketTopo. Pełne archiwum przekazane przez TP jest dostępne w repozytorium.

## [v2.0.8] - 2026-11-20

### Zmienione

- Widok 3D pokazuje domyślnie białe, przerywane odcinki powierzchniowe
  oraz małe, poziome podpisy otworów. Podziemia zachowują kolorowanie
  według wysokości.
- Bliskie otwory są grupowane według rozstawu na ekranie. Obłazkowa ma
  podpis, a dwa otwory o tych samych współrzędnych zachowują obie nazwy.

## [v2.0.7] - 2026-11-20

### Dodane

- Zarchiwizowano projekt On Station Małołączniaka i dane Kartow3. Uzupełniono 88 odcinków Wielkiej Śnieżnej i końcowy odcinek w Sieni Jaskini przy Przechodzie, łącznie 459,83 m pomiarów. [Weryfikacja źródeł](doc/malolaczniak/README.md)
- W Wielkiej Śnieżnej uzupełniono komentarze o nazwy dziewięciu ciągów ze słownika Kartow3. Przy dwóch seriach Przemkowych Partii opisano rozbieżne upady.

### Poprawione

- W Novej Kresanicy przywrócono kolejność góra, dół, lewo, prawo z On Station. Zmiana dotyczy 141 przekrojów w siedmiu plikach pomiarowych. [Przykłady na planach i przekrojach](doc/malolaczniak/PLANY.md)

## [v2.0.6] - 2026-11-20

### Naprawione

- Na telefonie stuknięcie w model 3D zamyka okno informacyjne.

## [v2.0.5] - 2026-11-19

### Dodane

- Zarchiwizowano paczkę Walls od Marka Lorczyka dla Małej w Mułowej,
  Lejbusiowej i Ptasiej Studni oraz opisano pochodzenie pomiarów
  powierzchniowych między otworami (#28).

## [v2.0.4] - 2026-11-19

### Dodano

- W Miętusiej przywrócono ze źródłowych SVX 22 przekroje LRUD w Rurze
  i 23 w Sali Matki Boskiej.
- Do archiwum Novej Kresanicy dodano model z 2009 r. Zawiera odpowiedniki
  155 odcinków katastrowych. Datę pomiaru w siedmiu plikach SRV oznaczono
  jako nieustaloną. Historyczna data do obliczeń deklinacji pozostała w plikach.

## [v2.0.3] - 2026-11-19

### Naprawione

- Dolny otwór Mnichowej Studni Wyżniej (`MnichStudniaWyz:11`) jest widoczny
  w eksporcie otworów. Jego współrzędne nadal wynikają z domiaru. Walidacja
  sprawdza teraz oznaczenie każdego otworu wskazanego przez `OBJECT_REF`.
- Skorygowano pochodzenie ciągów Kujata i Partii Wawelskich w Czarnej oraz
  opisy dat pomiarów Czarnej, Mnichowej Studni Wyżniej i Ptasiej Studni.
- Walidacja kompiluje model raz i z tej samej kopii tworzy eksporty.
  Sprawdza geometrię i pola atrybutów w warstwach SHP oraz deklarowany układ
  EPSG:32634.
  Walidator Walls zamyka wskazówkę startową także podczas rekompilacji
  i odnajduje wynik, gdy nazwa pliku WPJ różni się od nazwy jego głównej księgi.
- Renderer wykrywa powtórzone kolumny GPS. Polecenie `jktz-gps-snapshot`
  sprawdza katalog i nagłówki współrzędnych przed zapisem snapshotu.
  Narzędzia SRV zachowują końce wierszy i zagnieżdżone komentarze Walls.
  Walidator rozpoznaje skrócone dyrektywy jednostek, odróżnia definicję makra
  od jego użycia i poprawnie odczytuje samodzielne przekroje LRUD.
- Błąd odczytu materiału zatrzymuje tworzenie ZIP i zachowuje poprzednią
  paczkę. ZIP pomija katalogi robocze trwającej lub przerwanej walidacji.
  Przygotowanie wersji można ponowić po błędzie zapisu notatek.
  Git rozpoznaje pliki wyjściowe kompilatorów niezależnie od wielkości liter
  w rozszerzeniu i pozwala dołączyć oryginały w tych formatach do `_RAW`,
  zachowując lokalne wykluczenia dla pozostałych plików.
- Widok 3D korzysta z wbudowanej definicji EPSG:32634. Teren wczytuje się
  także przy niedostępności epsg.io. Poprawiono instrukcję podglądu lokalnego.
- Lokalny eksport SHP sprawdza puste warstwy, zgodność liczby odcinków
  z plikiem zbiorczym i zasięg współrzędnych, tak jak podczas pakowania wydania.
  Sprawdza pliki z wybranego katalogu także wtedy, gdy ścieżka zawiera `!`.
  Przy rozbieżności liczby odcinków komunikat wskazuje, gdzie szukać braków
  lub powielonych odcinków.

## [v2.0.2] - 2026-11-17

### Zmienione

- Zastąpiono Cesium World Terrain statycznymi kaflami NMT GUGiK 2012 i DMR 5.0
  w PL-EVRF2007-NH dla pełnego widoku 3D, bez dopasowania do otworów.

## [v2.0.1] - 2026-11-16

### Naprawione

- Zaktualizowano 11 punktów dowiązania na podstawie
  [GPS v2.1.3](https://github.com/dlubom/gps-kataster-obiektow-tatr/releases/tag/v2.1.3):
  dolny otwór Bańdziocha Kominiarskiego, oba otwory Koziej, Lejbusiową,
  Małą w Mułowej, Marmurową, Miętusią Wyżnią, Lodową Litworową, Jaskinię
  nad Dachem, Wielką Litworową i kotwicę systemu Wysoka–Za Siedmiu
  Progami–Pośrednia.
- Kotwicę `W7-0` przesunięto o 8,19 m w poziomie. Położenie czterech
  otworów przeliczonych w GPS z tej kotwicy nadal wynika z poligonu JKTZ.
  Zachowano ich powiązania `OBJECT_REF` i surowe odczyty pomiarowe.

## [v2.0.0] - 2026-11-12

### Zmienione

- Zmieniono kontrakt metadanych wszystkich 210 SRV: wymagane `SURVEY_KIND`
  rozróżnia pomiary podziemne i powierzchniowe. Podziemne `CAVE_ID` wskazuje
  jaskinię lub końcowy system GPS (`C-…`); numery PIG i identyfikatory `WPJ:*`
  nie są już akceptowane. Domiary nie mają pól `CAVE_ID` ani `CAVE_NAME`.
  Importery metadanych i wywołania CLI wymagają dostosowania do tego kontraktu.
- `OBJECT_REF` jawnie wiąże rozpoznane otwory ze stacjami, także bez fixa.
  Walidacja odrzuca nieznane ID, sprzeczne przypisania i referencje do stacji
  nieobecnych w kompilacji.
- Wydzielono domiary Lodowej Małołąckiej, Mnichowej Studni Wyżniej i
  Koprowej–Świstaczej; `POW_ORM` i `11A` Ptasiej sklasyfikowano jako
  powierzchniowe. Zachowano odczyty, geometrię i archiwa RAW; 26 odcinków
  przestało być zaliczanych do długości podziemnej.
- Fix górnego otworu Mnichowej wskazuje `MLW-0054` z katalogu GPS v2.1.2.
  Współrzędne OTWORY pozostały niezmienione; dolny otwór zachowuje pozycję
  z poligonu, bez dodatkowego fixa.
- Nierozpoznaną, wykomentowaną transkrypcję Dziury X przeniesiono do
  `doc/robocze/DZX_ROB.SRV.txt`, zachowując jej bajty i materiały źródłowe.
- Pełna walidacja, joby CI i pakowanie korzystają z jednego wydania GPS:
  Best CSV, katalogu GPKG i manifestu z sumami SHA-256. `--gps-snapshot`
  pozwala odtworzyć sprawdzenie offline; `--csv` służy do podglądu renderu.
  Zapis OTWORY sprawdza kandydata w tymczasowym projekcie przed podmianą.

### Naprawione

- Lodowa w Ciemniaku: usunięto nadpisywane deklaracje deklinacji;
  pozostawiono wyliczanie z daty, bez zmian pomiarów i geometrii.
  Uzupełniono metadane paczki pomiarowej i bibliografię.
- Czarna i Bańdzioch Kominiarski: poprawiono pięć odwołań `SOURCE_REF`
  na podstawie archiwów i historii importu, bez zmian pomiarów.
- Walidacja i eksporty chronią istniejące pliki; eksport i Pages odrzucają
  ostrzeżenia kompilatora. Paczka PR sprawdza zatwierdzony snapshot GPS.
- Renderer GPS zapisuje atomowo, odrzuca błędne wyrażenia szablonu
  i ogranicza przekazywanie tokena do API GitHub.
- Walidatory prawidłowo rozpoznają komentarze, dyrektywy i długości
  z jednostkami. Kontrole archiwów zachowują oryginalne README i poddrzewa.
- Pakowanie pomija plik `.git` worktree i nie przegląda wykluczonych
  katalogów. Ręczne wdrożenie Pages pokazuje SHA, jeśli commit nie ma taga.
- Przygotowanie wydania odrzuca katalog jako cel release notes przed
  zmianą wersji w `INFO.txt`.

## [v1.4.16] - 2026-11-10

### Dodane

- Studnia w Kazalnicy: odzyskano wektoryzację poligonu, przekroje i
  historyczne modele z korespondencji.
- Goryczkowa: zachowano wariant opracowania Therion z 2016 r.

### Naprawione

- Studnia w Kazalnicy: uzupełniono numer inwentarzowy, skład zespołu i
  doprecyzowano datowanie sesji. Oddzielono autorstwo pomiarów od wektoryzacji.
- Goryczkowa: uzgodniono metadane zespołów G2 i G3 ze źródłem.

## [v1.4.15] - 2026-11-10

### Dodane

- Odzyskano źródła Lodowej Małołąckiej, Dziury i Mroźnej oraz
  zarchiwizowano niewłączone pomiary dwóch schronów w Skale Kmietowicza
  i materiał lokalizacyjny Pomarańczarni.

### Naprawione

- Lodowa Małołącka: przeliczono trzy kąty zenitalne w Janosikowych
  Partiach, skorygowano datę odcinka 29–59 i dowiązano stację 0 do
  dolnego otworu (MLW-0011). Górny otwór oznaczono na stacji 31.
  Cztery odcinki między otworami oznaczono jako powierzchniowe.
- Dziura i Mroźna: uzupełniono daty sesji z korespondencji w metadanych
  bez przypisywania ich poszczególnym odcinkom.
- Smocza Jama: dowiązano punkt GPS dolnego otworu (`KSW-0065`) do stacji
  `1.0` i dołączono oryginalny `SMOCZAJA.SRV` Filipa Filara do `_RAW/01`.

## [v1.4.14] - 2026-11-09

### Dodane

- Trzy całkowicie wykomentowane SRV z Rzędów Tomanowych (12 odcinków):
  roboczo Dziura pod Zawaliskiem, Dziura nad Zawaliskiem i nierozpoznana
  Dziura X. Zachowano literalne odczyty oraz opis hipotez identyfikacji,
  niezgodności obliczeń, numeracji otworów i ograniczeń GPS.
- Odzyskane oryginały SVX, PDF, XLS, DOC, SVG i zdjęcia z korespondencji
  dotyczącej pomiarów Z. Tabaczyńskiego; uzupełniono paczki _RAW oraz
  rozdzielono role autorów pomiarów i osób przekazujących materiały.
- Dokumentacja i zestawienia współrzędnych są przechowywane w _RAW
  właściwych jaskiń, z pełnymi kopiami źródeł wieloobiektowych.
  Materiały trzech obiektów Rzędów Tomanowych zachowano także przy nazwach
  roboczych, bez włączania pomiarów do projektu.
- Uzupełniono wcześniejszy CSP Białej oraz lokalne kopie dokumentacji
  Dziury przy Piargu, Szczeliny w Kopie, Łamanej Dziury, Dziury nad
  Zawaliskiem, Dziury pod Zawaliskiem i Lodowej Małołąckiej. Metadane
  wskazują źródłowe daty, zespoły, numery PIG i obiekty katalogu GPS.

### Naprawione

- Meander w Małołąckim Siodle: przywrócono źródłową kalibrację kompasu
  INCA=-2.37 bez zmiany odczytów DAV; znak potwierdzono izolowaną próbą
  w natywnym Walls. Zapisano sumy SHA-256 trzech odzyskanych oryginałów.
- Koszowa, Wyżnia Koszowa Dziura i Szczelina nad Lejem: oddzielono
  autorstwo i datę dokumentacji od nieustalonych autorów i dat pomiarów.
  Zachowano roboczą datę deklinacji i wszystkie odczyty.
- Dziurka w Trawce: przywrócono źródłowe stacje 5a i 12b zamiast
  nieudokumentowanych utożsamień z 5 i 12.
- Zośka: zastąpiono zerowe dowiązanie podstawy kominów przesunięciem
  wyliczonym z nazwanych pozycji w źródłowym XLS; oznaczono je jako
  dowiązanie obliczeniowe w segmencie L.
- Uzupełniono potwierdzone metadane i opisy źródeł, w tym zakres partii
  Białej, zmiany wariantu Pod Progiem i historyczny zapis Wielkiej Turni.
- Zweryfikowano metadane z PIG; zastąpiono 10 zastępczych identyfikatorów `WPJ:*`
  numerami inwentarzowymi i skrócono zapis pochodzenia pliku Zwolińskiego.
- Wyjaśniono pominięcie 2,30 m w formule podsumowania źródłowego XLS
  Zośki; odcinek jest zachowany w SRV, a oryginalny arkusz pozostaje bez zmian.

## [v1.4.13] - 2026-11-04

### Dodano

- Otwór II Jaskini Koziej (`Kozia:k9619`, `MTW-0076`), rozpoznany
  na planie Stanisława Kotarby przy wylocie ciągu nad pięciometrową kaskadą.
  Przed wyrównaniem różnica między poligonem a pomiarem otworów wynosi
  15,46 m w 3D, w tym 15,45 m w pionie.
  [Inwentarz PIG T.E-11.11](https://jaskiniepolski.pgi.gov.pl/Details/Information/1478)

### Zmienione

- Zaktualizowano współrzędne kotwic z pomiarów Marka Jędrzejczaka
  opublikowanych w [GPS v1.3.3](https://github.com/dlubom/gps-kataster-obiektow-tatr/releases/tag/v1.3.3).

## [v1.4.12] - 2026-10-28

### Naprawione

- Kamienne Mleko: przeniesiono fix i oznaczenia otworu ze stacji `0` na `0'`
  po porównaniu z planem i pomiarami J. Nowaka; odczyty i orientacja bez zmian.

## [v1.4.11] - 2026-10-27

### Zmienione

- Usunięto wtórny import Miętusiej Wyżniej i powtórzony pień Marmurowej;
  POW_ORM uśredniono z 66 do 11 DAV. Rozdzielono numerację Pośredniej
  jako rekonstrukcję wspartą planem, bez pierwotnego protokołu.
- Oznaczono trzy otwory Pośredniej flagą `ENTRANCE` i nazwami, bez
  dodawania `#fix`; położenie pozostaje wyliczane z poligonu.
  Dolny otwór ma alias `W7-PD = W7-505/1` dla zgodności flag z Survex.
- Segmentem L wyłączono w Survex ponowne liczenie długości ośmiu pomiarów
  Miętusiej Wyżniej/Goryczkowej oraz odcinka Rury; zachowano odczyty.
  Dalsze 11 rekordów w Wysokiej, Bańdziochu, Koziej i Litworowej ma
  tymczasowe L na decyzję koordynatora, z konkretnymi TODO przy danych.
- CI blokuje duplikaty par stacji w natywnym Walls oraz pary geometryczne
  Survex przy progu 5%, z pominięciem SPLAY i DUPLICATE; zachowuje raport CSV.

## [v1.4.10] - 2026-10-25

### Zmienione

- Kotwicę Raptawickiej zaktualizowano z opublikowanego GPS v1.3.2
  (H1140,8 m PL-KRON86-NH). Pozostałe siedem otworów jest wynikiem sieci.
  Dokładność kotwicy i sieci pozostaje nieznana.

### Naprawione

- System Pawlikowskiego: przywrócono źródłowe wyłączenie Mylnej `638–639`
  (4,60 m), doprecyzowano daty i instrumenty. Trzynaście pomiarów połączeń
  z czerwca 2015 wydzielono bez zmiany odczytów i bez wymyślonego dnia.
- Przywrócono 66 odczytów powierzchniowych Obłazkowa–Raptawicka.
  Jedynym fixem systemu jest Raptawicka z GPS Katastra; oznaczono osiem
  otworów, pozostałe współrzędne wynikają z wyrównania sieci.
  `DECL=4.83` odpowiada czerwcu 2015; dla powierzchni jest założeniem,
  ponieważ data pomiaru pozostaje nieznana. Dokładność wyników jest nieznana.

## [v1.4.9] - 2026-10-24

### Zmienione

- Zaktualizowano współrzędne i wysokości sześciu otworów według
  [wydania GPS v1.3.1](https://github.com/dlubom/gps-kataster-obiektow-tatr/releases/tag/v1.3.1):
  Koprowej Studni, Małej w Mułowej, Marmurowej, Świstaczej,
  Szarej Studni i Zaspałkowej Szczeliny. Przesunięcia poziome wynoszą
  od 0,60 do 2,21 m, a zmiany wysokości od -1,74 do +3,35 m.
- Przyjęto nowszy stan tych samych rekordów TPN. Wysokości pochodzą
  z NMT TPN i opisują grunt w położeniu punktu; nie potwierdzają
  wysokości progu otworu. Datum pionowe i dokładność pozostają nieznane.

## [v1.4.8] - 2026-10-16

### Naprawione

- Kalacka: przywrócono dwa brakujące splaje, potwierdzone
  w źródłach SRV, TOP i Therion.

### Dodano

- Oryginalne źródła Przemkowych Partii Wielkiej Śnieżnej
  oraz metadane autorstwa i pomiarów.
- Archiwalny przekrój i zrzut Walls Hardej; uzupełniono
  identyfikator jaskini, autorstwo sesji i pochodzenie danych.

### Zmienione

- Kompilacja i eksporty korzystają z Survexa 1.4.24,
  uwzględniającego poprawki wag pionów i zbieżności siatki.
- W 48 plikach SRV zastąpiono historyczne `DECL=0.819D`
  tymczasowym `DECL=0` dla bloków bez daty. Daty pomiarów
  nadal wymagają potwierdzenia u autorów.
- Osierocone notatki stacji w Bandziochu Kominiarskim
  i Litworowej zachowano jako komentarze.
- Dodano obowiązkową natywną walidację projektu w Walls
  na Windows w CI.
- Usprawniono audyty źródeł oraz odczyt i eksport TOP
  przez PocketTopo Exporter 1.0.1. Lokalne dowody audytów
  są pomijane w paczkach wydania.

## [v1.4.7] - 2026-09-25

### Zmienione

- Czarna: przyjęto ciąg Kujata jako główny, zachowując górną drogę Borowca i ciągi boczne, w tym osobny pomiar Szymona Kostki. Uzyskano znacznie mniejszy błąd niedomknięcia między otworami I i III. Pełny ciąg Borowca zachowano jako historyczny, wyłączony z kompilacji.
- Psia: zweryfikowano datowanie, autorstwo i źródła pomiarów oraz opisano niepewne odczyty, bez zmiany wartości pomiarowych.
- Usprawniono walidację danych i przygotowanie wydań oraz zaktualizowano dokumentację i narzędzia projektu.

## [v1.4.6] - 2026-06-21

Wprowadzono spojny kontrakt metadanych dla aktywnych pomiarow SRV i materialow zrodlowych.

### Dodano
- Kanoniczne bloki metadanych SRV z informacjami o jaskini, pomiarze, licencji i odnosnikach `SOURCE_REF`
- Metadane oraz inwentarze paczek materialow zrodlowych w plikach `_RAW/NN/README.md`
- Narzedzie `jktz-srv-metadata` do tworzenia i aktualizacji metadanych SRV i RAW
- Walidacje metadanych, dat pomiarow i jawnej deklinacji w `uv run jktz-validate`

### Zmienione
- Aktywne pliki SRV zostaly uzupelnione o metadane, a materialy zrodlowe uporzadkowane w numerowanych paczkach `_RAW/NN` bez zmiany ich zawartosci
- Walidatory i repozytoryjne skille korzystaja ze wspolnej definicji aktywnych plikow oraz kanonicznych komend metadanych
- Walidacja Windows uruchamia pelny zestaw testow przed kompilacja projektu

## [v1.4.5] - 2026-05-27

Dodano Jaskinie Psia w rejonie Zaru.

### Dodano
- Pliki pomiarowe Jaskini Psiej na podstawie materialow z issue #111
- Surowe archiwa SVX i skany pomiarow w `_RAW`
- Wpis Jaskini Psiej w `KATASTER.wpj`, `LISTA_JASKIN.md` i szablonie `OTWORY.SRV.j2`

## [v1.4.4] - 2026-05-24

Wymuszono bezwarningowa kompilacje Cavern oraz poprawiono dane pomiarowe blokujace ten warunek.

### Dodano
- Walidacje warningow Cavern w `uv run jktz-validate`
- Testy walidatora wykrywajace linie `warning:` oraz niezerowe podsumowanie warningow

### Naprawione
- Pionowe strzaly z inklinacja `+/-90` uzywaja braku azymutu (`--`) zamiast sztucznego odczytu kompasu
- Pliki bez wiarygodnej daty maja jawny `#Units DECL=0.819D`, zgodny z konwergencja siatki projektu, zamiast ukrytego domyslu Cavern

### Zmienione
- Pelna walidacja PR i pre-push blokuje teraz kazdy warning kompilacji Cavern
- Datowane bloki, w tym czesc Bandziocha Kominiarskiego, pozostaja liczone z istniejacych `#date`, co daje jawna zmiane geometrii wzgledem wczesniejszej kompilacji bez dat

## [v1.4.3] - 2026-05-22

Dodano brakujace pomiary partii za 3 dnem w Bandziochu Kominiarskim.

### Dodano
- Ciag Nowego 3 Dna oraz ciag Surferow do Bandziocha Kominiarskiego
- Surowa paczke Walls+Survex od Witolda Hoffmanna w `_RAW`
- Raport porownania paczki Witolda z obecnymi plikami Bandziocha

### Zmienione
- `KATASTER.wpj` wlacza nowe ciagi Bandziocha pod `Ciag 3 Dna`

## [v1.4.2] - 2026-05-21

Rozszerono walidacje projektu (migracja do Pythona) oraz poprawiono elementy, ktore ta walidacja wylapala.

### Dodano
- Sprawdzenie poprawności nazw plików i folderów
- Sprawdzenie separatorów wartości pomiarowych
- Walidacja obszaru występowania koordynat oraz obiektów exportu
- Skrypt wstępnie konfigurujący środowisko developerskie oraz sprawdzający potrzebne narzędzia/biblioteki
- Pre-commit, pre-push hooks

### Naprawione
- Nazwy plików dla jaskini Nova Kresanica
- Wystepujące znaki spoza obszaru ASCII w plikach .SRV

### Zmienione
- Struktura skryptow używanych github / docker
- Github actions: zunifikowana walidacja Windows oraz Linux - korzystają z tego samego skryptu walidacji

## [v1.4.1] - 2026-05-17

### Dodano
- Release korzysta z wersjonowanego `Poligony/OTWORY.SRV`, ktory jest
  renderowany z szablonu `Poligony/OTWORY.SRV.j2` na podstawie najnowszych
  najlepszych pomiarow otworow z projektu `dlubom/gps-kataster-obiektow-tatr`.
- Dodano lokalna walidacje narzedzi release przez `uv`, `ruff` i `pytest`.
- CI sprawdza, czy wersjonowany `Poligony/OTWORY.SRV` jest aktualnym renderem
  szablonu z najnowszego release GPS.
- PR-ki buduja tymczasowa paczke testowa ZIP jako GitHub Actions artifact,
  linkowana automatycznie w komentarzu PR bez tworzenia publicznego release.

### Zmienione
- `Poligony/OTWORY.SRV` jest wersjonowanym snapshotem do review/diffow, ale
  jego zrodlem pozostaje szablon `Poligony/OTWORY.SRV.j2`.
- Zrodlem szczegolow pomiarow GPS i wyboru najlepszych wspolrzednych jest teraz
  repozytorium `dlubom/gps-kataster-obiektow-tatr`.

## [v1.4.0] - 2026-05-13

Poprawiono koordynaty oraz blednie dodany ciag powierzchniowyc Jaskini Mietusiej Wyzniej

### Naprawione

Koordynaty otworu jaskini Mietusiej Wyzniej oraz zbedny ciag powierzchniowy

## [v1.3.9] - 2026-05-10

Poprawiono dane Bandziocha Kominiarskiego oraz ciag glowny Borowca w Jaskini Czarnej.

### Dodano
- Arkusze robocze/digitalizacje pomiarow Bandziocha Kominiarskiego w `_RAW`
- Raport dotyczacy deklinacji i konwersji ciagu Borowca z `RECT` do `DAV`

### Naprawione
- Deklinacja ciagu Borowca w Jaskini Czarnej przez wlaczenie wersji `CZ_B_DAV.SRV`
- Polaczenie siodmego dna Bandziocha Kominiarskiego
- Nazwy stacji w Jaskini Czarnej przekraczajace limit Walls

### Zmienione
- Dodano daty pomiarow do wielu ciagow Bandziocha Kominiarskiego
- Poprawiono zagniezdzenie Ciagu 3 Dna w `KATASTER.wpj`
- Usunieto lokalny `REF` oraz zbedne flagi/komentarze z danych Bandziocha Kominiarskiego

## [v1.3.8] - 2026-05-09

Poprawione prefixy jaskiń Marmurowa oraz Obcasná Vyvieračka. Dołączono brakujące pomiary jaskini Czarnej oraz zaktualizowano współrzędne otworów.

### Dodano
- Walidacja aktualnej konwencji prefixów
- Dodatkowe pomiary brakujących ciągów jaskini Czarnej

### Naprawione
- Struktura prefixów i plików jaskini Marmurowej
- Prefix jaskini Obcasná Vyvieračka

### Zmienione
- Aktualizacja współrzędnych otworów jaskini Czarnej
- Informacje odnośnie struktury plików, konwencji prefixów oraz pliku zbiorczego koordynatów otworów

## [v1.3.7] - 2026-05-09

Przeniesienie koordynatów otworów jaskiń do zbiorczego pliku oraz poprawienie blędów CaveView dla naszego projektu

### Dodano
-Zbiorczy plik otworów jaskiń

### Naprawione
- Błędy CaveView dla dużego modelu 3D

## [v1.3.6] - 2026-05-05

Poprawiono prefixy systemów: Jaskiń Pawlikowskiego oraz Wielkiej Śnieżnej. Zapewnia to poprawny export tych systemów.

### Naprawione
- Prefixy systemów Jaskiń Pawlikowskiego oraz Wielkiej Śnieżnej

## [v1.3.5] - 2026-05-03

Poprawiono strukturę Releasu na GitHub'ie. Zmiany dotyczące prefixów dla jaskiń Czarna oraz Goryczkowa

### Dodano
-Pliki Dockerfile dla budowania obrazu Survex z wersji z Releasu

### Naprawione
- Prefixy dla jaskini Czarnej - poprawny export jaskini Czarnej
- Struktura plików oraz prefixy dla jaskini Goryczkowej - poprawny export jaskini Goryczkowej

## [v1.3.4] - 2026-04-30

Poprawiono koordynaty pliku eksportu wszystkich jaskiń

### Naprawione
- Koordynaty pliku eksportu wszystkich jaskiń

## [v1.3.3] - 2026-04-29

Dodano walidacje exportu plików oraz użyto skryptu walidacji w GitHub Actions (jedno miejsce określające sposób walidacji)

### Dodane
- Krok walidacji plików exportu

### Zmienione
- Walidacja GitHub korzysta z skryptu validate.sh
- Poprawiono komendy eksportu Shapefiles odnośnie pojawiającego się ostrzeżenia o skracaniu nazwy atrybutu

## [v1.3.2] - 2026-04-29

Poprawiono stukturę plików jaskini Smocza Jama

### Naprawione
- Struktura plików jaskini Smocza Jama - osobny plik eksportu dla tej jaskini posiada poprawne dane. Dostosowano strukturę plików do panującej konwencji. Ujednolicono prefix jaskini.
- Zunifikowano kolejność dyrektyw Walls dla Claude add-cave

## [v1.3.1] - 2026-04-29

Dodano Partie Wawelskie Jaskini Czarnej oraz poprawka eksportu per-cave SHP

### Dodane
- Partie Wawelskie Jaskini Czarnej (CZ_W_S.SRV)

### Naprawione
- Eksport per-cave SHP — dodano flage --full-coordinates do survexport, bez ktorej wspolrzedne byly w ukladzie lokalnym (0,0) zamiast UTM34

## [v1.3.0] - 2026-04-26

Zmieniono umiejscowienie listy jaskin zawartych w projekcie do osobnego pliku .md

### Dodane
- Osobna lista jaskin dla wszsystkich plikow README.md

### Zmienione
- Poszczegolne pliki .md przekierowuja do osobnego pliku .md z lista jaskin 

## [v1.2.9] - 2026-04-26

Dodano Jaskinię Lodową w Ciemniaku (T.F-10.01) oraz drobne poprawki Jaskini Kasprowej Niżniej

### Dodane
- Jaskinia Lodowa w Ciemniaku (T.F-10.01, D_Koscieliska/Kamienne_Zad)
- Pomiary z 2021-09-11 (WKTJ): ciąg główny, partie górne, Meander Geografów, Nowy Korytarz

### Zmienione
- Użyto pełnej nazwy Jaskinia Kasprowa Niżnia dla plików pomiarowych tej jaskini

## [v1.2.8] - 2026-04-16

Poprawki prefixu jaskini Kasprowa Niżnia

### Zmienione
- Prefix jaskini Kasprowa Niżnia
- Usczegółowiono informacje na temat konwencji prefixów w plikach pomiarowych

## [v1.2.7] - 2026-04-16

Poprawki współrzędnych wejść i wyłączenie modelu terenu w CaveView

### Zmienione
- Poprawiono współrzędne wejścia Jaskini Wysokiej (W7-0) — WGS84 zamiast UTM
- Poprawiono współrzędne wejścia Bandziocha Kominiarskiego (000 Dolny) — WGS84 zamiast UTM
- Tymczasowo wyłączono model terenu Cesium w CaveView (błąd renderowania)

## [v1.2.6] - 2026-04-15

Dodano fragment Jaskini Kasprowa Niżnia (T.D-16.03)

### Dodane
- Jaskinia Kasprowa Niżnia (fragment)

### Zmienione
- Usunięto mylącą linijkę w szablonie plików pomiarowych w CLAUDE.md

## [v1.2.5b] - 2026-04-15

Rozbudowanie Releasu w Github o eksport plików (DXF, Shapefile). Dodanie plików używanych przez Docker'a dla uzyskania tego samego procesu lokalnie.

### Dodane
- Skrypty i pliki Docker imitujące proces releasu, walidacji oraz eksportu dla Github

### Zmienione
- Budowanie Survex z najnowszego commita zawierającego poprawki błędów
- Pliki konfiguracyjne .yml dla Github: depl
- Wykomentowano niepodłączone domiary jaskini Hardej

## [v1.2.5] - 2026-04-01

Poprawki jaskiń Miętusia i Miętusia Wyżnia

### Dodane
- Pliki źródłowe pomiarów GPS jaskiń Miętusich

### Zmienione
- Usunięto komendy #units DECL nadpisujące deklinację z plików pomiarowych jaskiń Miętusich

## [v1.2.4] - 2026-03-20

Drobne poprawki danych i metadanych

### Zmienione
- Obcasna Vyvieracka (OVA2.SRV): korekta dystansu syfonu 19.0→20.0 z 1.5 na 2.5 m — oryginalny pomiar mniejszy niz zmiana glebokosci, potwierdzone z autorem (Fixes #8)
- Jaskinia Czarna (CZ_Z_S.SRV): subprefix SzKostka dla pomiarow Kostki, unikniecie kolizji nazw stacji
- Jaskinia Czarna (CZ_B_S.SRV): metadane i komentarze dla pomiarow Borowca (NKG AGH 1972-73), TODO dot. deklinacji magnetycznej

## [v1.2.3] - 2026-03-19

Dodano fragment Jaskini Miętusiej (T.D-11.01)

### Dodane
- Jaskinia Miętusia (fragment) (T.D-11.01): dane pomiarowe z 2022-2024, Speleoklub Warszawski
  - Rura
  - Sala Matki Boskiej
- Nowa grupa Wantule w D_Mietusia w KATASTER.wpj

## [v1.2.2] - 2026-03-18

Poprawa niepołączonych sekcji jaskini Miętusia Wyżnia

### Dodane
- Claude skills:
  - konwersja .svx -> .SRV
  - kompilacja cavern

### Zmienione
- Podłączenie pominiętych sekcji w jaskini Miętusia Wyżnia

## [v1.2.1] - 2026-03-18

Poprawki i rozbudowa modelu 3D online (CaveView na GitHub Pages).

### Dodane
- Teren 3D Cesium World Terrain w viewerze CaveView (token Cesium ION)
- Polskie tlumaczenie interfejsu CaveView (lang-pl.json)
- Rozbudowany popup informacyjny: opis techniczny, uklad wspolrzednych, koordynatorzy
- Popup widoczny domyslnie po zaladowaniu strony

### Zmienione
- Viewer: displayCRS ustawiony na ORIGINAL (zachowanie oryginalnych wspolrzednych UTM)
- Viewer: domyslne pochylenie kamery -35°, teren i datum shift wlaczone
- Patch CaveView 2.9.0: case-insensitive regex CRS (EPSG uppercase z Survex), fix webMeshWorker (Cesium terrain crash)
- Token Cesium ION przechowywany w GitHub Secrets zamiast hardcoded

## [v1.2.0] - 2026-03-13

### Dodane
- Flaga `#flag STATION /ENTRANCE` dla wszystkich otworow jaskiniowych (79 stacji) + 9 dodatkowych otworow
- Jaskinia Czarna (T.E-08.01) — eksperymentalne, wymaga dalszej pracy:
    - Konwersja na format dwuplikowy (_M.SRV + _S.SRV) z _RAW
    - Ciag glowny (dane Borowca) i pomiary Kujata (partie koncowe)
- Walidacja CI: wykrywanie niepodlaczonych stacji pomiarowych, cache Survex (actions/cache)
- README: sekcja o pokrewnym projekcie RadostW/jaskinie

### Zmienione
- Ptasia Studnia (T.E-11): przeniesienie z Ratusz_Mulowy/ do wlasnego katalogu Ptasia_Studnia/, pelne nazwy otworow wg PIG, wykomentowanie niepodlaczonego ciagu 10A
- Prefixy stacji: pelne nazwy jaskin CamelCase zamiast skrotow
- Zamiana spacji na podkreslniki w nazwach plikow SRV (Mala w Mulowej, Syst. Pawlikowskiego, Ptasia Studnia)
- Naprawa literowek w nazwach stacji (I.SRV, KROKODYL.SRV, SLEPE.SRV)
- Walidacja CI: obsluga roznych wersji komunikatu cavern, shell bash (fix Windows)

## [v1.1.6] - 2026-03-11

### Dodane
- Jaskinia Miętusia Wyżnia (T.D-10.01) — nowa jaskinia w Dolinie Miętusiej
    - Zrodlo: projekt Survex Speleoklub Warszawski (https://github.com/RadostW/jaskinie)
    - Pomiary z 2024-02 instrumentem DistoX2
    - 17 plików pomiarowych SRV (16 ciagow: otwor, suche dno, mylna rura i inne)
    - Pliki źródłowe w _RAW/ (18 plikow .svx + GPS)
    - Współrzędne otworu: E19.894900 N49.245399, ok. 1377 m n.p.m. (średnia z 5 GPS)

## [v1.1.5] - 2026-03-11

### Dodane
- Dane wysokosciowe Viewfinder Panoramas 1 arc-second (N49E019_VF1.hgt) do wizualizacji terenu w Survex

### Zmienione
- Licencja projektu CC BY-SA 2.0 → 4.0 — zaktualizowano LICENCE, INFO.txt, README i wszystkie pliki SRV
- Poprawki danych SRV: przecinki dziesietne → kropki (Bandzioch Kominiarski, Wysoka-7 Progow, System Wielkiej Snieznej, Mala w Mulowej, Ratusz Mulowy)
- Usuniecie artefaktow kodowania (non-ASCII → ASCII) w komentarzach plikow SRV (Bandzioch, Mylna, Wysoka-7 Progow, Mala w Mulowej, Ratusz Mulowy)

## [v1.1.4] - 2026-03-07

### Dodane
- Dane surowe (xlsx) Jakuba Nowaka dla 18 jaskin — katalogi _RAW/ z README
- .gitignore: pliki wyjsciowe Survex (*.3d, *.err)

### Zmienione
- 18 jaskin J. Nowaka: konwersja z formatu jednoplikowego na dwuplikowy (_M.SRV + _S.SRV) z pelnym blokiem metadanych
  - D. Chocholowska: Dmuchawa, Kamienne Mleko, Zbojecka Dziura
  - D. Koscieliska / Wawoz Krakowski: Gawra, Lustrzany Korytarz, Rura przy Oknie, J. nad Beczka, J. nad Percia
  - D. Koscieliska / Zar: Ciepla, Pod Zamkiem, Poszukiwaczy Skarbow, Zbojnicka Piwnica, Ziobrowa, w Zbojnickiej Turni
  - D. Tomanowa: Dziura w Stole, Szczelina nad Tomanowa I/II, J. Zawaliskowa Tomanowa
- Korekta wspolrzednych i wysokosci wg PIG (m.in. Zbojecka Dziura 1230→1143 m n.p.m.)
- Uzupelnienie brakujacych odcinkow pomiarowych (Kamienne Mleko, J. Zawaliskowa Tomanowa)
- Usuniecie artefaktow kodowania (non-ASCII → ASCII) w plikach z rejonu Zaru

## [v1.1.3] - 2026-03-06

### Zmienione
- Zoska-Zagonna Studnia: konwersja z formatu jednoplikowego (1.SRV) na nowy format dwuplikowy (ZOSKA_M.SRV + ZOSKA_S.SRV) z pelnym blokiem metadanych, datami pomiarow (poprawne obliczanie deklinacji magnetycznej) i segmentami

## [v1.1.2] - 2026-03-05

Wprowadzono wsparcie dla kompilacji Survex (cavern) na Linux i Windows.

### Dodane
- CI: walidacja cavern (Survex 1.4.20) na Linux i Windows — blokuje merge przy bledach kompilacji

### Zmienione
- Normalizacja nazw plikow SRV (24 pliki) — UPPERCASE basename + .SRV dla kompatybilnosci z Linux (case-sensitive FS)
- Usuniecie niepoprawnej dyrektywy `#<L,R,U,D>` z SWIST.SRV i KOPRSTUD.SRV
- Powierzchnia/Teren: STATUS 9 → 10 (detach, pomijane przez cavern)

## [v1.1.1] - 2026-03-02

### Dodane
- Zoska-Zagonna Studnia — archiwalne pliki źródłowe _RAW (szkice CDR, pomiary XLS)
- Harda — archiwalne pliki źródłowe _RAW (Harda_old.zip)
- Link do CHANGELOG.md w README

### Zmienione
- INFO.txt — automatyczna wersja z taga (placeholder __VERSION__ podmieniany przez GitHub Actions)
- Aktualizacja bazy jaskin PIG (jaskinie_polski_pig_dump.jsonl)

## [v1.1.0] - 2026-02-27

### Dodane
- Jaskinia Mroźna
- Claude skills:
  - add-cave - dodawanie jaskini
  - average-shots - uśrednianie wielokrotnych strzałów

## [v1.0.0] - 2026-02-26

Przejscie na wersjonowanie semantyczne (semver). Utworzenie CHANGELOG.md, automatyzacja wydan przez GitHub Actions.

### Dodane
- Zawalony Schron, Jaskinia Koszowa, Szczelina nad Lejem, Wyznia Koszowa Dziura (4 nowe jaskinie, Dolina Panszczyca / Mala Koszysta)
- Jaskinia Dziura - przeformatowanie do nowego formatu (oddzielne pliki meta i pomiary), nowa sekcja Dolina ku Dziurze w projekcie
- Pliki meta (_M.SRV) dla jaskin Systemu Jaskin Pawlikowskiego (Mylna, Oblazkowa, Raptawicka), uzupelnienie dat i metadanych pomiarow SJP
- Pliki zrodlowe _RAW dla jaskin: Kalacka, Goryczkowa, Ptasia Studnia, Marmurowa, Szczelina Mietusia, Lodowa Mietusia, Spiacych Rycerzy, Harda, Zwolinskiego, System Jaskin Pawlikowskiego, Obcasna Vyvieracka, Zimna, pod Progiem, Czerwona Studzienka, Dziurka w Trawce, w Wielkiej Turni, Mnichowa Studnia Wyznia, Studnia na Szlaku, Szara Studnia
- Plik LICENCE (Creative Commons BY-SA 2.0)
- CHANGELOG.md (ten plik) z pelna historia wersji
- GitHub Actions workflow do automatycznego tworzenia wydan (ZIP + release notes)
- CLAUDE.md z instrukcjami projektu dla Claude Code
- Dokumentacja referencyjna w doc/ (manual Walls w MD/PDF, baza jaskin PIG w JSONL)

### Zmienione
- Ujednolicono pliki WPJ/SRV do ASCII (usunieto polskie znaki)
- Skrocono sciezki katalogow (spacje -> podkreslniki, krotsze nazwy)
- Oczyszczono dyrektywy .PATH w KATASTER.wpj (usunieto zbedne sciezki powielajace rodzica)
- Ustandaryzowano dokumentacje _RAW (README.md zamiast TXT)
- Zaktualizowano SJP powierzchnia
- Przejscie na semver, uproszczenie INFO.txt, aktualizacja README.md (badge wydania, link do releases)
- .gitignore: dodano katalog logs/

## [v0.28] - 2024-05-08

- Przebudowa README.md (nowy opis projektu, ostrzezenie o dlugich sciezkach Windows)
- Dodano zrzuty ekranow: walls_2d_screen.png, walls_3d_screen.png, sketchfab_3d.png

## [v0.27] - 2020-06-20

- Wykomentowano duplikaty pomiarow w wielu jaskiniach (Wielka Sniezna, Wielka Litworowa, Wysoka Za 7 Progami, Mala w Mulowej, Przy Przechodzie, Bandzioch Kominiarski, Zaspalkowa Szczelina, Zwolinskiego)
- Dodano brakujace prefixy, note i flag dla Oblazkowej i Raptawickiej
- Poprawiono polaczenie jaskin w Systemie Jaskin Pawlikowskiego

## [v0.26] - 2020-06-08

- Dodano jaskinie Raptawicka oraz Oblazkowa, utworzono System Jaskin Pawlikowskiego (Mylna + Oblazkowa + Raptawicka)
- Usunieto polskie znaki z nazw katalogow w calym projekcie (rename ~150 plikow)
- Przebudowano drzewko KATASTER.wpj (nowa struktura regionow, poprawiono statusy podkatalogow)

## [v0.25] - 2015-07-26

- Dodano jaskinie Smocza Jama
- Rozpoczeto prace nad jaskinia Dziura (plik KUDZIURA.SRV)
- Poprawki plikow Obcasna Vyvieracka

## [v0.24] - 2015-05-30

- Dodano jaskinie Obcasna Vyvieracka, wprowadzono nowe formatowanie plikow (Obcasna Vyvieracka, Kalacka)
- Dodano note i flag dla Nova Kresanica

## [v0.23] - 2015-01-17

- Dodano ciagi w Przemkowych Partiach
- Dodano wsp. otworu jaskini Nova Kresanica

## [v0.22] - 2014-12-30

- Dodano jaskinie Nova Kresanica (brak wsp. otworu)
- Dodano fragment jaskini Czarnej z ciagiem po pow. do otworu Zimnej

## [v0.21] - 2014-10-21

- Aktualizacja dla jaskini Hardej. Nowe pomiary (Balkon, Kwadrat, Stary)

## [v0.20] - 2014-06-26

- Poprawka wsp. otworow Malej w Mulowej, Lodowej Mietusiej, Marmurowej i Studni w Kazalinicy
- Odczytal K. D. z http://mapy.geoportal.gov.pl/imap

## [v0.19] - 2014-06-16

- Dodano Jaskinie Marmurowa
- Poprawiono duplikaty pomiarow w Litworowej i Jasnym Awenie
- Dodano note i flag dla Studni przy Przechodzie
- Drobne poprawki kosmetyczne

## [v0.18] - 2014-06-09

- Dodano nowe pomiary Jaskini Lodowa Malolacka
- Aktualizacja wspolrzednych otworu Jaskini Sniezna Studnia, Jaskinia Wielka Sniezna, Lodowa Malolacka

## [v0.17] - 2014-05-21

- Dodano Meander w Malolackim Siodle, Jaskinia Mala w Mulowej oraz Jaskinia Lejbusiowa
- Dodano Ptasia Studnia (uwaga: wersja robocza)
- Drobne aktualizacje wspolrzednych i wysokosci

## [v0.16] - 2014-05-11

- Dodano Jaskinia pod Progiem, Michowa Studnia Wyznia, Studnia na Szlaku

## [v0.15] - 2014-04-21

- Dodano Jaskinie Biala, Szara Studnia, Jaskinia w Wielkiej Turni, Czerwona Studzienka, Dziurka w Trawce
- Drobne aktualizacje wspolrzednych i wysokosci

## [v0.14] - 2014-04-04

- Z http://geoportal.pgi.gov.pl dodano wspolrzedne dla jaskin: Dmuchawa, Jaskinia nad Beczka, Jaskinia nad Percia, Lustrzany Korytarz, Rura przy Oknie, Jaskinia Ciepla, Jaskinia w Zbojnickiej Turni, Zbojnicka Piwnica, Dziura w Stole, Jaskinia Zawaliskowa Tomanowa, Szczelina nad Tomanowa I, Szczelina nad Tomanowa II
- Poprawka wspolrzednych Koprowej Studni, korekta dat w Studni w Kazalnicy

## [v0.13] - 2013-12-08

- Dodano jaskinie: Spiacych Rycerzy (fragment), Jaskinia Lodowa Mietusia, Szczelina Mietusia, Zbojecka Dziura, Szczelina nad Tomanowa II (brak wsp GPS), Szczelina nad Tomanowa I (brak wsp GPS), Dziura w Stole (brak wsp GPS), Jaskinia Zawaliskowa Tomanowa (brak wsp GPS), Jaskinia Poszukiwaczy Skarbow (fragment), Jaskinia Pod Zamkiem (fragment), Jaskinia w Zbojnickiej Turni (brak wsp GPS), Zbojnicka Piwnica (brak wsp GPS), Jaskinia Ziobrowa i Jaskinia pod Niznia Zbojnicka Turnia, Jaskinia Ciepla (brak wsp GPS), Gawra, Rura przy Oknie (brak wsp GPS), Lustrzany Korytarz (brak wsp GPS), Jaskinia nad Percia (brak wsp GPS), Jaskinia nad Beczka (brak wsp GPS)
- Dodano ciag powierzchniowy od Koprowej Studni do Jaskini Swistaczej
- Nowe regiony w WPJ: Wawoz Krakow, Dolina Tomanowa, Zar
- Poprawki w Koprowej Studni i Swistaczej

## [v0.12] - 2013-12-02

- Dodano jaskinie Harda (ciag glowny), jaskinie Kamienne Mleko, jaskinie Dmuchawa (brak wsp GPS)
- Zrobiono porzadek w nazwiskach

## [v0.11] - 2013-11-27

- Coordinates UTM/UPS grid-relative; Declinations Derive from #DATE

## [v0.10] - 2013-11-24

- Dodano system Zoska - Zagonna Studnia

## [v0.09] - 2013-11-20

- Dodano jaskinie Zwolinskiego, dodano jaskinie Swistacza (brak wsp GPS), nowe pomiary Koprowej Studni

## [v0.08] - 2013-11-13

- Dodano jaskinie Kalacka, dodano jaskinie Studnia w Kazalnicy, poprawka w Koziej

## [v0.07] - 2013-11-04

- Dodano jaskinie Goryczkowa

## [v0.06] - 2013-10-18

- Przejecie koordynacji - Dariusz Lubomski
- Dodano ciag pomiarowy w Snieznej - 20130713 - autorzy pomiarow Karol Makowski, Marcin Slowik

## [v0.05] - 2012-05-14

- Dodano jaskinie Mylna

## [v0.04] - 2012-05-04

- Dodano model terenu oparty o poziomice

## [v0.03] - 2012-04-26

- Zmieniono uklad drzewka plikow; dodano powierzchnie calosci

## [v0.02] - 2012-04-25

- Ujednolicono sposob wpisania danych, usunieto polskie znaki z plikow

## [v0.01] - 2012-04-24

- Zmieniono drzewko projektu, dodano Wysoka, Bandziocha

## [v0.00] - 2010

- Projekt wstepny, brak koordynatora, dane chaotyczne
