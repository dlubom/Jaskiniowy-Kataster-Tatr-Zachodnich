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
do wyliczenia deklinacji. Nowszy wariant DAT podaje osobną poprawkę 2,68°.
W SRV zachowano odczytane azymuty i użyto deklinacji wyliczanej z daty.

Blok `Sala_Bernarda` identyfikuje stację `70B` jako punkt 70 Borowca.
`CZ_B_G.SRV` przypisuje ten punkt do `Czarna:KujatGlowny:74`. W `CZ_SZ2.SRV`
użyto tego adresu w odcinku od `sz11`. Długości zachowano w stopach dziesiętnych
zgodnie z [formatem Compass DAT](https://fountainware.com/compass/HTML_Help/Compass_Editor/surveyfileformat.htm).
Wszystkie pola LRUD w bloku mają wartość 0.

## Pomiary w modelu

Z pliku `Compass/jaskinia_czarna_ok.DAT` włączono 375 odcinków. Łączna długość ich odczytów wynosi 1 721,85 m, z czego 1 632,80 m wchodzi do długości poligonu Survexa. Jedenaście odcinków z `#S L` zachowuje dojścia do odnóg lub zapis drugiego dowiązania. W dwóch miejscach źródłowy wektor zerowy ustanawia wspólną stację (`27.7=ml_0` i `KB_10=X`). Zachowano 16 niezerowych przekrojów LRUD przy stacji FROM zgodnie z PLT, a źródłowe `C` zapisano jako wariancję `(0)`.

| SRV | Odcinki | Data i podstawa |
| --- | ---: | --- |
| `CZ_SZ2` | 19 | Ślepy Zaułek 2, rok 1991. Artur Amirowicz, Michał Gradziński, Sławomir Zagórski. Datę z nagłówka przyjęto też dla odwrotnej kopii odczytu 450 w wierszu 771. |
| `CZ_SZS` | 55 | Ślepy Zaułek S. Krzysztof Bisek, Michał Gradziński, Piotr Ginter. Notatka w `lepy_zauek_S.BAK` wskazuje 10 i 11/12 sierpnia 1991, zbiorczy DAT podaje 10 sierpnia 1992. Do deklinacji przyjęto 11 sierpnia 1991. Wiersze 48–49 BAK potwierdzają również dwa odczyty Ku Błocku (DAT 476–477), które mogły zostać przepisane ze starszego pomiaru. |
| `CZ_MK` | 45 | Obejście Strażackiego przez Mleczny Kominek. PIG datuje kartowanie tych partii przez zespół Michała Gradzińskiego na maj 1990 – grudzień 1991. DAT 783–810 to nazwana oś, a 811–827 to odnogi w tym samym bloku. Dla całej grupy przyjęto roboczo 1 marca 1991. |
| `CZ_HULA` | 9 | Połączenie Hula-Hula z głównym ciągiem w rejonie Mostu Trwogi. Identyfikację wspierają nazwy w DAT 477–478 i punkt 54B w wierszu 486. Na podstawie okresu kartowania tego połączenia w PIG przyjęto roboczo 1 marca 1991. |
| `CZ_GABKA` | 32 | Gąbka, 23 października 1992. Michał Gradziński, Radosław Urbanik, Sławomir Zagórski. |
| `CZ_ML` | 45 | Mleczarnia, 9 listopada 1992. Krzysztof Bisek, Michał Gradziński, Radosław Urbanik. |
| `CZ_COMP` | 170 | Pozostałe odnogi i ciągi. Zachowano źródłowe `DECL=0.00`. Dotyczy to również dojścia KTS i odnogi od granicznego punktu `!12` (DAT 828–835). |

Datę lub przybliżony okres można przypisać do 205 czynnych odcinków. Daty robocze w `#date` służą wyliczeniu deklinacji. Datowanie kilkudziesięciu różnych odcinków wspólnym dniem z roku opracowania DAT dawałoby fałszywą chronologię. Na przykład dwie kopie Colorado mają te same odczyty i różne daty w grudniu 2008 r. [Historia dokumentacji Jaskini Czarnej w PIG, T.E-09.12](https://jaskiniepolski.pgi.gov.pl/Details/Information/1445)

## Powtórne pomiary i boczne odnogi

- **Korytarz Trzech Studni.** W modelu pozostała rozgałęziona oś z końcowej redakcji Compass (DAT 772–782 i 828–835, 19 odcinków, 102,00 m). Umożliwia dowiązanie Gąbki i Obejścia Strażackiego. Ślepy ciąg Kujata 12–1213 (13 odcinków, 108,77 m) zachowano w komentarzu w `CZ_K_S` i w paczce 02. List Kujata z 3 marca 1981 r. identyfikuje korytarz. Data pomiaru osi Compass pozostaje nieznana.
- **Otwór III i Sala Bernarda.** Zachowano główny ciąg Kujata od otworu odniesionego do GPS. Z Compass pozostały dwa dojścia do stacji 10 i 14, każde po dwa odcinki z `L`, oraz pomiary boczne 10–10.1 i 14–14.0.1. Funkcja odcinka 10–10.1 pozostaje nieustalona. DAT 128–129 powtarzają odwrócone odczyty wcześniejszej osi w `Notwr-SalaBerna.DAT` (24–25).
- **Colorado.** Oś Kujata dochodzi do końca korytarza. Cztery odcinki z DAT 140–143 (33,20 m) zachowano w komentarzu. Nie mają przyłączonych odnóg ani ustalonej daty terenowej, która uzasadniałaby zastąpienie pomiaru Kujata.
- **Mamutowy i Studnia Imieninowa.** Wybrano pomiar główny Kujata. Dwa odcinki Compass z DAT 167–168 podtrzymują odnogi od 30 i 31. Pomiary 674–676 zachowują dojście do Żyrafowego. W drugim pomiarze Kujata odcinki 74–21 (8 odcinków, 135,61 m) są potrzebne dla ciągu do zawaliska i odnogi od 25. Przypisano je do segmentu `L`.
- **Punkty Borowca.** Jedynym dowiązaniem Compass do poprzedniego modelu pozostaje punkt 70 Borowca (74 Kujata). Na odcinku 61–62 wybrano datowany pomiar geodezyjny. Odcinek Compass 61B–KB_6 (DAT 702) pozostał w komentarzu. Odtworzone dowiązanie O2–KB_9 (DAT 696) zachowuje łączność wszystkich jego odnóg. W otworze III stacją z odniesieniem KSW-0240 jest `Czarna:Kujat:0`. Punkty Compass 61B, KB_6, 29.3 i 8W zachowały własne adresy.
- **Okulary i początek KTS.** Wiersz 696 prowadzi od `O2` do `KB_9`, a 771 od `70B` do `!1`. Są to odpowiedniki odczytów 475 i 450 z innymi końcami. Oba zachowano z `L`. W źródle brak zrównania `O2=KB_8` lub `!1=sz11`.
- **Ślepy Zaułek S.** Dla DAT 576 przyjęto upad −40° z wcześniejszych kopii. Dla 583–585 przyjęto kierunki z `lepy_zauek_S.BAK` (60–62). DAT 580 pozostaje wyłączony. Notatka terenowa podaje warianty 108° lub 288°, a wcześniejszy `czarna.DAT` (473) podaje 190°.

Po tych wyborach przyrost długości poligonu względem wersji sprzed importu Compass wynosi **1 388,42 m**. Obejmuje także wyłączenie starszych odcinków Kujata z długości. Survex pomija `#S L` w statystyce automatycznie. W Walls równoważne zestawienie wymaga odłączenia segmentów `L` na karcie **Segments**. Pomiary te nadal uczestniczą w wyrównaniu.

## Ciągi dostępne osobno w Walls

W drzewie projektu 10 odłączonych plików SRV udostępnia 178 odcinków o dodatniej długości (852,34 m odczytów) oraz jedno zrównanie. Można je oglądać i kompilować osobno. Status 10 w `KATASTER.wpj` wyłącza je ze wspólnego modelu. Pliki nie mają własnych współrzędnych wejściowych. Ich długości nie zwiększają długości Jaskini Czarnej.

| SRV | Plik i wiersze w Compass.zip | Odcinki | Przebieg i podstawa wyboru |
| --- | --- | ---: | --- |
| `CZ_MPA` | `jaskinia_czarna_ok.DAT` 276–309 | 33 + 1 zero | Mały po Agacie, 129,10 m. Zachowano różne stacje `d` i `D` oraz zerowy `E→F`. Kopia w `zurko.DAT` 83–116 jest osadzona na pomocniczej bazie, bez pomiarowego nawiązania do wspólnego modelu. |
| `CZ_GBF` | `jaskinia_czarna_ok.DAT` 65–80 | 16 | Wariant Gąbki od `12*` do `0'` o długości 102,10 m, w tym cztery boczne odcinki o łącznej długości 25,10 m. W `czarna.DAT` 65–80 ten sam ciąg biegł od `12` do `0`; w nowszym DAT wszystkie odczyty mają `X`. Data 23.10.1992 i zespół pochodzą ze wspólnego nagłówka Gąbki. Osobna kopia tych odczytów w `zurko.DAT` 143–158 ma anonimowy nagłówek. |
| `CZ_KBALT` | `czarna.DAT` 496–505 | 10 | Dwie gałęzie od `KB_10`, po 4 i 6 odcinków. Zachowano stacje zaczynające się od cudzysłowu i pionowej kreski. Wszystkie odczyty mają `X`. Blok nosi nazwę Ślepy Zaułek S, a część jego odczytów i oznaczenie stacji `KB_10=X` łączą go z pomiarami z sierpnia 1991 r. w `lepy_zauek_S.BAK`. Tych dziesięciu odcinków w BAK brak. Przyjęto rok orientacyjny 1991 i 1 lipca do IGRF. Autorzy obu gałęzi pozostają nieznani. |
| `CZ_SZQA`, `CZ_SZQB` | `jaskinia_czarna_ok.DAT` 717–737, 738–744 | 21 + 7 | Ślepy Zaułek ze znakiem zapytania w nagłówku. Jeden ciąg dochodzi do `sz6.1`, drugi zaczyna się w `70B`. Oba mają flagę `X` i zespół Amirowicz, Gradziński, Ptaszyński. Na podstawie nazwy partii, nazwisk i odnotowanego przez PIG kartowania Ślepego Zaułka w 1991 r. przyjęto rok orientacyjny. Dzień 1.07.1991 służy wyłącznie do wyliczenia deklinacji. [Inwentarz PIG](https://jaskiniepolski.pgi.gov.pl/Details/Information/1445) |
| `CZ_MAL1` | `jaskinia_czarna_ok.DAT` 348–372 | 25 | Wariant `mały1` ma źródłowe końce `KB_8.4` i `Ż7` oraz flagę `X`. Starszy układ z `zurko.DAT` 223–247 zawiera inne końce i kierunki części wektorów. |
| `CZ_NZN1` | `jaskinia_czarna_ok.DAT` 861–888 | 28 | `nieznane1`, dwie wartości wariantowe podane przy odcinkach. Odpowiada gałęzi `g` w `zurko.DAT` 159–186. Najnowszy DAT oznacza odczyty jako `X`. Nazwa `B` występuje także w Małym po Agacie; starsza kopia umieszcza obie grupy w różnych miejscach roboczej bazy. |
| `CZ_KTSW` | `jaskinia_czarna_ok.DAT` 836–849 | 14 | Niepewny fragment Korytarza Trzech Studni od `!12.8*`. Zachowano `X` przez odłączenie i notatkę o konieczności sprawdzenia punktu na planie. Wersja `3studnie.DAT` 29018–29031 (także `3studnie.BAK` 10–23) powtarza pierwsze 10 wektorów; w ostatnich czterech ma te same długości i nachylenia, lecz azymuty inne o 180°. Cztery odczyty alternatywne podano w komentarzach. |
| `CZ_ZURQ` | `zurko.DAT` 10–27 | 18 | `Żurko?`, ciąg z odgałęzieniem, od lokalnego `a`. W zbiorczym DAT blok `Ż` ma inne odczyty i inne stacje. |
| `CZ_MAMM` | `zurko.DAT` 127–132 | 6 | `mamutowy_mały`, od lokalnego `e`, z bocznym odcinkiem od `e1`. |

Z 162 rekordów z flagą `X` w `jaskinia_czarna_ok.DAT` przepisano 111 do powyższych plików. Z pozostałych 51 rekordów 20 opisuje drugi zapis Korytarza Trzech Studni (92–98 i 100–112), a 28 drugi zapis Obejścia przez Mleczny Kominek (186–213), z różnicami m.in. długości 37,40 lub 4,59 ft w wierszach 208 i 805. Oba przebiegi są już reprezentowane w aktywnym bloku KTS–OS. Pozostałe trzy to odłożone przesunięcia robocze z wierszy 81, 850 i 889 (10, 20 i 100 m). W `zurko.DAT` nie włączono siedmiu przęseł `base` po 50 m. Bloki `?` i `dp1` tego pliku oraz wczesne wersje w `Notwr-SalaBerna.DAT` przedstawiają przebiegi znane z aktywnych pomiarów. W `dp1` wiersz 207 ma azymut 140° wobec 185° w wierszu 635 zbiorczego DAT. Dane powierzchniowe, eksporty PLT/PLF i amerykański przykład Fulford pozostają w archiwum.
