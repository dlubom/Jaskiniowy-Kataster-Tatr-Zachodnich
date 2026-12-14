# Czarna - paczka źródłowa 04

- **Status materiału:** dostępny
- **Pochodzenie danych:** Załącznik Compass.zip przekazany przez dlubom w [zgłoszeniu #175](https://github.com/dlubom/Jaskiniowy-Kataster-Tatr-Zachodnich/issues/175).
- **Autorzy pomiarów:** Składy znanych zespołów podano poniżej. Część plików ma anonimowe nagłówki.
- **Daty pomiarów:** Udokumentowane sesje pochodzą z lat 1991–1992. Dwa ciągi przypisano do kampanii od maja 1990 do grudnia 1991. Grudniowe daty z 2008 r. w kopiach DAT określają czas opracowania.
- **Data pozyskania:** 2026-12-07
- **Dodał do _RAW:** Dariusz Lubomski
- **Licencja źródłowa:** nieznana
- **Kompletność:** Cały załącznik, 62 pliki w ZIP-ie. Zawiera warianty pomiarów, eksporty, program Compass i jego przykłady.

## Zawartość

- `Compass.zip` – oryginalny załącznik. SHA-256 `70a746f79d1f26f97e0ef76e4c25fb13f6f9dae5174283a61137ba11e6cd39c8`.

## Ślepy Zaułek 2

Blok `Ślepy_Zaułek_2` zawiera identyczne 18 odczytów, skład zespołu i wpis
`1 1 1991` w `Compass/jaskinia_czarna_ok.DAT` i `Compass/czarna.DAT`.
[Inwentarz PIG](https://jaskiniepolski.pgi.gov.pl/Details/Information/1445)
potwierdza pomiary zespołu Michała Gradzińskiego w Ślepym Zaułku w 1991 r.
W `SURVEY_DATE` zapisano rok. Dzień z nagłówka DAT przyjęto roboczo w `#date`
do wyliczenia deklinacji. W zbiorczym DAT wpisano deklinację 2,68°.
W SRV zachowano odczytane azymuty i użyto deklinacji wyliczanej z daty.

Blok `Sala_Bernarda` identyfikuje stację `70B` jako punkt 70 Borowca.
`CZ_B_G.SRV` przypisuje ten punkt do `Czarna:KujatGlowny:74`. W `CZ_SZ2.SRV`
użyto tego adresu w odcinku od `sz11`. Długości zachowano w stopach dziesiętnych
zgodnie z [formatem Compass DAT](https://fountainware.com/compass/HTML_Help/Compass_Editor/surveyfileformat.htm).
Wszystkie pola LRUD w bloku mają wartość 0.

## Pomiary w modelu

Z pliku `Compass/jaskinia_czarna_ok.DAT` włączono 376 odcinków o sumie odczytów 1 737,15 m. Survex wlicza 347 z nich (1 513,60 m) do długości poligonu. Pozostałe 29 oznaczono `#S L` jako powtórne pomiary lub dojścia do odnóg. W dwóch miejscach źródłowy wektor zerowy ustanawia wspólną stację (`27.7=ml_0` i `KB_10=X`). Zachowano 16 niezerowych przekrojów LRUD przy stacji FROM zgodnie z PLT, a źródłowe `C` zapisano jako wariancję `(0)`.

| SRV | Odcinki | Data i podstawa |
| --- | ---: | --- |
| `CZ_SZ2` | 18 | Ślepy Zaułek 2 (439–456), rok 1991. Artur Amirowicz, Michał Gradziński, Sławomir Zagórski. |
| `CZ_SZS` | 55 | Ślepy Zaułek S. Krzysztof Bisek, Michał Gradziński, Piotr Ginter. Notatka w `lepy_zauek_S.BAK` wskazuje 10 i 11/12 sierpnia 1991, zbiorczy DAT podaje 10 sierpnia 1992. Do deklinacji przyjęto 11 sierpnia 1991. Wiersze 48–49 BAK potwierdzają również dwa odczyty Ku Błocku (DAT 476–477), które mogły zostać przepisane ze starszego pomiaru. |
| `CZ_MK` | 45 | Obejście Strażackiego przez Mleczny Kominek. PIG datuje kartowanie tych partii przez zespół Michała Gradzińskiego na maj 1990 – grudzień 1991. DAT 783–810 to nazwana oś, a 811–827 to odnogi w tym samym bloku. Dla całej grupy przyjęto roboczo 1 marca 1991. |
| `CZ_HULA` | 9 | Połączenie Hula-Hula z głównym ciągiem w rejonie Mostu Trwogi. Identyfikację wspierają nazwy w DAT 477–478 i punkt 54B w wierszu 486. Na podstawie okresu kartowania tego połączenia w PIG przyjęto roboczo 1 marca 1991. |
| `CZ_GABKA` | 32 | Gąbka, 23 października 1992. Michał Gradziński, Radosław Urbanik, Sławomir Zagórski. |
| `CZ_ML` | 45 | Mleczarnia, 9 listopada 1992. Krzysztof Bisek, Michał Gradziński, Radosław Urbanik. |
| `CZ_COMP` | 172 | Pozostałe odnogi i ciągi. Zachowano źródłowe `DECL=0.00`. Dotyczy to również dojścia KTS (od 771) i odnogi od granicznego punktu `!12` (DAT 828–835). |

W modelu 204 odcinków ma `#date`. Dla 77 z nich podano dzień pomiaru w nagłówkach Gąbki i Mleczarni. Dla pozostałych 127 wybrano datę roboczą do obliczenia deklinacji. Taki dzień jest widoczny również w modelu 3D i przy kolorowaniu według daty. Dokładność datowania i jego podstawę opisują `SURVEY_DATE` i `PROCESSING` w SRV. Grudniowe daty z 2008 r. pominięto, bo np. dwie kopie Colorado mają te same odczyty i różne daty opracowania. [Historia dokumentacji Jaskini Czarnej w PIG, T.E-09.12](https://jaskiniepolski.pgi.gov.pl/Details/Information/1445)

## Dowiązania do punktów Borowca

PIG (T.E-09.12, historia dokumentacji) opisuje stabilizację punktów przez geodetów AGH w latach 1972–1973 i wykorzystanie ich przez kolejnych kartujących. W modelu przyjęto cztery dowiązania na podstawie oznaczeń w źródłach.

| Compass | Stacja w Czarnej | Podstawa |
| --- | --- | --- |
| `29.3` | `BorowiecGorna:54` | DAT 486 i `czarna.DAT` 377 kończą serię 8–14 zapisem `54B=14`. Ta sama stacja występuje w DAT 677–678. |
| `61B` | `BorowiecGorna:61` | DAT 694 opisuje początek Okularów jako punkt 61 Borowca. Stąd wychodzi także pomiar do 62B w `czarna.DAT` 595. |
| `KB_6` | `BorowiecGorna:62` | DAT 472, 702 i dosłowne `62B=KB_6` w `czarna.DAT` 595. Sprzeczną uwagę przy O2 omówiono poniżej. |
| `70B` | `KujatGlowny:74` | DAT 126, koniec ciągu w `CZ_B_G` i list Kujata z 3 marca 1981 w paczce 02. |

Osiem wektorów B54–B62 w `CZ_B_G` zachowuje kształt osnowy geodezyjnej przy wyrównaniu pętli przez Hula-Hula. Bez ograniczenia `(0)` pomiary kompasowe przesuwały B54 o ponad 2 m. To wybór sposobu wyrównania. Survex 1.4.24 rozkłada poprawkę 2,51 m na 26,90 m od B62 do KB_10 i 5,20 m na 68,56 m od KB_10 do B54. Warto sprawdzić tę pętlę na szkicach. W szczególności upad na odcinku B61–B62 wynosi −1,889° w pomiarze geodezyjnym i −24° w DAT 702. Zachowano pomiar geodezyjny, a drugi zapis w komentarzu.

### Rozbieżne nazwy

Pięć odczytów ma w obu plikach te same odległości i kąty, ale różne oznaczenia jednego końca. Przyjęto rozdzielone nazwy z `czarna.DAT` do czasu weryfikacji na szkicach. Gwiazdka lub apostrof mogą oznaczać roboczo otwartą pętlę.

| `czarna.DAT` | Zbiorczy DAT | Co pozostało osobno |
| --- | --- | --- |
| 703 | 810 | Koniec Obejścia `61B*` i punkt B61 w Okularach |
| 358 | 467 | Początek Ku Błocku `KB_0` i `29.5` przy odejściu w stronę Żurka |
| 33 | 33 | `12'` w Gąbce i `12` na dojściu do Sali Bernarda. Gąbka ma dowiązanie przez `!4`. |
| 416 | 525 | `29.2*` za `35.7` w Partiach Narzeczonych i `29.2` na trawersie |
| 599 | 706 | `O2'` w Prawym Okularze i `O2` |

## Powtórne pomiary i boczne odnogi

- **Korytarz Trzech Studni.** W modelu pozostała rozgałęziona oś z końcowej redakcji Compass (DAT 772–782 i 828–835, 19 odcinków, 102,00 m). Umożliwia dowiązanie Gąbki i Obejścia Strażackiego. Ślepy ciąg Kujata 12–1213 (13 odcinków, 108,77 m) zachowano w komentarzu w `CZ_K_S` i w paczce 02. List Kujata z 3 marca 1981 r. identyfikuje korytarz. Data pomiaru osi Compass pozostaje nieznana.
- **Otwór III i Sala Bernarda.** Zachowano główny ciąg Kujata od otworu odniesionego do GPS. Z Compass zachowano dojście od 70B przez 14 i 12 do 10 (DAT 125–126, 123–124 i 20–21 z `L`) oraz pomiary boczne 10–10.1 i 14–14.0.1. Funkcja odcinka 10–10.1 pozostaje nieustalona. DAT 128–129 powtarzają odwrócone odczyty wcześniejszej osi w `Notwr-SalaBerna.DAT` (24–25).
- **Colorado.** Oś Kujata dochodzi do końca korytarza. Cztery odcinki z DAT 140–143 (33,20 m) zachowano w komentarzu. Nie mają przyłączonych odnóg ani ustalonej daty terenowej, która uzasadniałaby zastąpienie pomiaru Kujata.
- **Mamutowy i Studnia Imieninowa.** Wybrano pomiar główny Kujata. Dwa odcinki Compass z DAT 167–168 podtrzymują odnogi od 30 i 31. Pomiary 674–676 zachowują dojście do Żyrafowego. W drugim pomiarze Kujata odcinki 74–21 (8 odcinków, 135,61 m) są potrzebne dla ciągu do zawaliska i odnogi od 25. Przypisano je do segmentu `L`.
- **Żyrafowy.** PIG prowadzi z dna Studni Imieninowej na SW do zawaliska. List Kujata opisuje ciąg do zawaliska z odnogą od 25. Roboczo przyjęto jeden korytarz. Do długości wchodzi bardziej szczegółowa oś Compass 27–27.14 (DAT 242–255, 96,41 m) z dowiązaniem Mleczarni z 1992 r. w 27.7. Data samej osi jest nieznana. U Kujata 21–26 (77,64 m) ma `L`, a boczne 25–2507 (37,40 m) nadal wchodzi do długości. Granice wspólnego przebiegu wymagają sprawdzenia.
- **Górna droga.** PIG rozróżnia trasę przez obniżenie z wodą i Korytarz Triumfalny od trasy przez Żurko. Roboczo do długości przyjęto geodezyjną oś Borowca. Z `L` zachowano DAT 678–680 od B54, 467–472 do B62 i 473–474, 492–497 od B62 do Brązowego Progu (łącznie 119,20 m). Ostatnie osiem odczytów występuje też w bloku Korytarza Triumfalnego 224–231. Granice powtórzenia są przybliżone. Nie zrównano końców przy progu. Żurko, Cichy Komin, dojście do Syfonu Kłosowskiej i odnogi przy 29.4 są liczone.
- **Okulary.** Adnotacja przy DAT 695 sugeruje B62, lecz dla tego punktu istnieje jawne oznaczenie `KB_6`. Stację `O2` pozostawiono osobno. DAT 696 od `O2` do `KB_9` powtarza odczyt 475 od `KB_8`. Po dowiązaniu Okularów do B61 i Ku Błocku do B62 można zachować obie gałęzie bez tego wątpliwego domknięcia. DAT 696 pozostaje w komentarzu. Nie przyjęto `O2=KB_8`.
- **Początek KTS.** Wiersz 771 ma wspólny punkt `70B` z 450 oraz tę samą długość, przeciwny azymut i upad o przeciwnym znaku. Przyjęto `L`. Wspólna sesja jest hipotezą. Dla 771 zachowano deklinację 0,00° z KTS-OS bez daty terenowej i bez zrównania `!1` z `sz11`.
- **Ślepy Zaułek S.** Dla DAT 576 przyjęto upad −40° z wcześniejszych kopii. Dla 583–585 przyjęto kierunki z `lepy_zauek_S.BAK` (60–62). DAT 580 pozostaje wyłączony. Notatka terenowa podaje warianty 108° lub 288°, a wcześniejszy `czarna.DAT` (473) podaje 190°.

Po tych wyborach przyrost długości poligonu względem wersji sprzed importu Compass wynosi **1 191,58 m**. Obejmuje także wyłączenie starszych odcinków Kujata z długości. Survex pomija `#S L` w statystyce automatycznie. W Walls równoważne zestawienie wymaga odłączenia segmentów `L` na karcie **Segments**. Pomiary te nadal uczestniczą w wyrównaniu.

## Ciągi dostępne osobno w Walls

W drzewie projektu 10 odłączonych plików SRV udostępnia 178 odcinków o dodatniej długości (852,34 m odczytów) oraz jedno zrównanie. Można je oglądać i kompilować osobno. Status 10 w `KATASTER.wpj` wyłącza je ze wspólnego modelu. Pliki nie mają własnych współrzędnych wejściowych. Ich długości nie zwiększają długości Jaskini Czarnej.

| SRV | Plik i wiersze w Compass.zip | Odcinki | Przebieg i podstawa wyboru |
| --- | --- | ---: | --- |
| `CZ_MPA` | `jaskinia_czarna_ok.DAT` 276–309 | 33 + 1 zero | Mały po Agacie, 129,10 m. Zachowano różne stacje `d` i `D` oraz zerowy `E→F`. Kopia w `zurko.DAT` 83–116 jest osadzona na pomocniczej bazie, bez pomiarowego nawiązania do wspólnego modelu. |
| `CZ_GBF` | `jaskinia_czarna_ok.DAT` 65–80 | 16 | Wariant Gąbki od `12*` do `0'` o długości 102,10 m, w tym cztery boczne odcinki o łącznej długości 25,10 m. W `czarna.DAT` 65–80 ten sam ciąg biegł od `12` do `0`; w nowszym DAT wszystkie odczyty mają `X`. Data 23.10.1992 i zespół pochodzą ze wspólnego nagłówka Gąbki. Osobna kopia tych odczytów w `zurko.DAT` 143–158 ma anonimowy nagłówek. |
| `CZ_KBALT` | `czarna.DAT` 496–505 | 10 | Dwie gałęzie od `KB_10`, po 4 i 6 odcinków. Zachowano stacje zaczynające się od cudzysłowu i pionowej kreski. Wszystkie odczyty mają `X`. Blok nosi nazwę Ślepy Zaułek S, a część jego odczytów i oznaczenie stacji `KB_10=X` łączą go z pomiarami z sierpnia 1991 r. w `lepy_zauek_S.BAK`. Tych dziesięciu odcinków w BAK brak. Przyjęto rok orientacyjny 1991 i 1 lipca do IGRF. Autorzy obu gałęzi pozostają nieznani. |
| `CZ_SZQA`, `CZ_SZQB` | `jaskinia_czarna_ok.DAT` 717–737, 738–744 | 21 + 7 | Ślepy Zaułek ze znakiem zapytania w nagłówku. Jeden ciąg dochodzi do `sz6.1`, drugi zaczyna się w `70B`. Oba mają flagę `X` i zespół Amirowicz, Gradziński, Ptaszyński. Na podstawie nazwy partii, nazwisk i odnotowanego przez PIG kartowania Ślepego Zaułka w 1991 r. przyjęto rok orientacyjny. Dzień 1.07.1991 w modelu jest umowny. [Inwentarz PIG](https://jaskiniepolski.pgi.gov.pl/Details/Information/1445) |
| `CZ_MAL1` | `jaskinia_czarna_ok.DAT` 348–372 | 25 | Wariant `mały1` ma źródłowe końce `KB_8.4` i `Ż7` oraz flagę `X`. Starszy układ z `zurko.DAT` 223–247 zawiera inne końce i kierunki części wektorów. |
| `CZ_NZN1` | `jaskinia_czarna_ok.DAT` 861–888 | 28 | `nieznane1`, dwie wartości wariantowe podane przy odcinkach. Odpowiada gałęzi `g` w `zurko.DAT` 159–186. Najnowszy DAT oznacza odczyty jako `X`. Nazwa `B` występuje także w Małym po Agacie; starsza kopia umieszcza obie grupy w różnych miejscach roboczej bazy. |
| `CZ_KTSW` | `jaskinia_czarna_ok.DAT` 836–849 | 14 | Niepewny fragment Korytarza Trzech Studni od `!12.8*`. Zachowano `X` przez odłączenie i notatkę o konieczności sprawdzenia punktu na planie. Wersja `3studnie.DAT` 29018–29031 (także `3studnie.BAK` 10–23) powtarza pierwsze 10 wektorów; w ostatnich czterech ma te same długości i nachylenia, lecz azymuty inne o 180°. Cztery odczyty alternatywne podano w komentarzach. |
| `CZ_ZURQ` | `zurko.DAT` 10–27 | 18 | `Żurko?`, ciąg z odgałęzieniem, od lokalnego `a`. W zbiorczym DAT blok `Ż` ma inne odczyty i inne stacje. |
| `CZ_MAMM` | `zurko.DAT` 127–132 | 6 | `mamutowy_mały`, od lokalnego `e`, z bocznym odcinkiem od `e1`. |

## Bilans importu

Numery wierszy DAT w komentarzach SRV liczone są od 1, z nagłówkami i pustymi wierszami. W `jaskinia_czarna_ok.DAT` jest **640 rekordów**.

| Liczba | Wykorzystanie | Wiersze lub odsyłacz |
| ---: | --- | --- |
| 376 | Odcinki w modelu, w tym 29 z `L` | Siedem plików w tabeli „Pomiary w modelu” |
| 145 | Ciągi odłączone, w tym jeden wektor zerowy | 65–80, 276–309, 348–372, 717–744, 836–849, 861–888 |
| 2 | Wspólne stacje | 383 i 558 |
| 38 | Odcinki pozostawione w komentarzach `CZ_COMP` | 10–19, 128–129, 140–143, 154–166, 169–175, 696, 702 |
| 27 | Inne zapisy tych samych przebiegów, bez flagi `X` | 99, 224–231, 320–337 |
| 51 | Wyłączone przez `X`, bez osobnego SRV | 81, 92–98, 100–112, 186–213, 850, 889 |
| 1 | Nierozstrzygnięty azymut w Ślepym Zaułku S | 580 |

Do 144 odłączonych odcinków z głównego DAT dochodzi 10 z `czarna.DAT` i 24 z `zurko.DAT`. Stąd 178 odcinków o dodatniej długości. Spośród 162 rekordów z `X` w głównym DAT 111 zachowano w odłączonych plikach.

### Warianty bez flagi `X`

- **99** ma tę samą długość co 126 z Sali Bernarda, a kierunek przeciwny. W bloku KTS sąsiaduje z odcinkami wyłączonymi przez `X` i nie łączy się z czynnym poligonem. W modelu pozostaje 126 z `L`. Nie utożsamiano stacji na podstawie tych odczytów.
- **224–231** z flagami `PLC` w Korytarzu Triumfalnym powtarzają D/A/V z 473–474 i 492–497. Wybrano ciąg Ku Błocku z przyłączonymi odnogami i przekrojami LRUD.
- **320–337** z anonimowego bloku `?` to wariant 559–576. W 322 wpisano 21,00 ft, w 561, `lepy_zauek_S.BAK` 12 i `czarna.DAT` 454 jest 20,01 ft. Przyjęto 20,01 ft. Wiersz 337 zawiera upad −40°, zgodny z BAK 27 i `czarna.DAT` 469. Pozostałe 16 odczytów D/A/V w obu blokach jest zgodnych.

### Warianty z flagą `X` i pozostałe pliki

Dwadzieścia rekordów (92–98 i 100–112) opisuje drugi zapis Korytarza Trzech Studni, a 28 (186–213) drugi zapis Obejścia przez Mleczny Kominek. Wybrano czynny blok KTS-OS. W 805 przyjęto z niego 4,59 ft, podczas gdy wyłączony wiersz 208 zawiera 37,40 ft. Trzy przesunięcia robocze (81, 850 i 889) wynoszą 10, 20 i 100 m.

W `zurko.DAT` nie włączono siedmiu przęseł `base` po 50 m. Bloki `?` i `dp1` tego pliku oraz wczesne wersje w `Notwr-SalaBerna.DAT` przedstawiają przebiegi znane z aktywnych pomiarów. W `dp1` wiersz 207 ma azymut 140° wobec 185° w wierszu 635 zbiorczego DAT. Dane powierzchniowe, eksporty PLT/PLF i amerykański przykład Fulford pozostają w archiwum.
