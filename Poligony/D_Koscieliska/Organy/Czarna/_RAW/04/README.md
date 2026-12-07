# Czarna - paczka źródłowa 04

- **Status materiału:** dostępny
- **Pochodzenie danych:** Załącznik Compass.zip przekazany przez dlubom w [zgłoszeniu #175](https://github.com/dlubom/Jaskiniowy-Kataster-Tatr-Zachodnich/issues/175).
- **Autorzy pomiarów:** Zespoły Ślepego Zaułka 2, Ślepego Zaułka S, Gąbki i Mleczarni podano poniżej. W pozostałych aktywnych blokach brak nazwisk.
- **Daty pomiarów:** 1991–1992 dla podpisanych bloków. Daty grudniowe 2008 r. dotyczą opracowania przynajmniej części plików.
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

## Rozszerzenie importu

Z `jaskinia_czarna_ok.DAT` włączono 412 odcinków (2 069,32 m odczytów), w tym
18 w `CZ_SZ2.SRV`. Dwie tożsamości stacji z wektorów zerowych zapisano przez
wspólne identyfikatory `27.7=ml_0` i `KB_10=X`. 40 odcinków pomiarów
równoległych do istniejącej trasy od otworu III, Korytarza Mamutowego lub
odcinka Borowca 61–62 ma `#S L` i nie zwiększa statystyki. Przyrost długości
aktywnego poligonu wynosi 1 713,11 m. To miara sieci pomiarowej.

| SRV | Bloki Compass | Odcinki | Data i zespół |
| --- | --- | ---: | --- |
| `CZ_SZ2` | Ślepy Zaułek 2 | 18 | 1991, Artur Amirowicz, Michał Gradziński, Sławomir Zagórski. |
| `CZ_GABKA` | Gąbka od Korytarza Trzech Studni do Studni Latających Want | 32 | 23.10.1992, Michał Gradziński, Radosław Urbanik, Sławomir Zagórski. |
| `CZ_ML` | Mleczarnia | 45 | 9.11.1992, Krzysztof Bisek, Michał Gradziński, Radosław Urbanik. |
| `CZ_SZS` | Ślepy Zaułek S | 53 | 10–12.08.1991 według notatki w `lepy_zauek_S.BAK`, Krzysztof Bisek, Michał Gradziński, Piotr Ginter. Zbiorczy DAT ma 10.08.1992. Do deklinacji przyjęto 11.08.1991. |
| `CZ_COMP` | Otwór północny, Sala Bernarda, Colorado, Mamutowy, Żyrafowy, Ku Błocku, Partie Narzeczonych, Trawers Trwogi, obejście do Wawelskich, główny ciąg, Okulary, Żurko, KTS–Obejście Strażackiego | 264 | Daty terenowe i zespoły niepotwierdzone. Zachowano `DECL=0.00` z pliku DAT. |

Każdy z czterech datowanych plików używa `#date`. Nagłówki z grudnia 2008 r.
w różnych kopiach podają różne daty przy tych samych odczytach (np. Colorado
i Mleczarnia). PIG opisuje prace zespołu Gradzińskiego w latach 1990–1991,
ale nie pozwala przypisać daty do każdego nienazwanego zespołu w tym archiwum.
[Inwentarz PIG](https://jaskiniepolski.pgi.gov.pl/Details/Information/1445)

Sieć Compass ma jedno dowiązanie do aktywnych ciągów w `70B` (74 Kujata).
Na poziomie źródła `!1` to `sz11` ze Ślepego Zaułka 2. Wiersz 771 powtarza
odwrócony odczyt 450. `sz6.1` łączy Ślepy Zaułek 2 z Mamutowym. Położenia
`0`, `61B`, `KB_6`, `29.3` i `8W` pozostają osobnymi punktami pomiarowymi
Compass. Próba równoczesnego dowiązania w otworze III oraz na punktach 61 i 62
przesuwała stacje starszych ciągów o ok. 5,9 m. `8W` wypada ok. 67 m od
aktywnego `Wawel:8`. Pomiarowy `O2` pozostaje osobny od `KB_6` opisanego jako
punkt 62. Wybór pojedynczego dowiązania pozostawia historyczną sieć bez zmian
w porównaniu współrzędnych Survex do 1 cm.

Przy nowych odcinkach podano wiersze DAT. Zachowano 16 przekrojów LRUD
Ku Błocku od stacji FROM, jak w odpowiadającym mu pliku PLT. Flaga `C` stała
się wariancją `(0)`. W Ślepym Zaułku S przyjęto kąt pionowy −40° z wcześniejszych
kopii dla wiersza 576 oraz kierunki z `lepy_zauek_S.BAK` (wiersze 60–62)
dla wierszy DAT 583–585, gdzie nowszy zapis odwraca całe wektory przy tych
samych końcach. Wiersz 580 odłożono z powodu notatki „108 lub 288”.

W archiwum pozostają 162 rekordy `X`, osiem ukrytych powtórzeń Korytarza
Triumfalnego `PLC`, odwrócone powtórzenie Sala Bernarda–70B (99), kopia pomiaru
do `KB_9` (696), 18 odczytów anonimowego wariantu Ślepego Zaułka S oraz
34 rekordy odłączonego ciągu Mały po Agacie. Dodatkowe fragmenty z `zurko.DAT`
i `3studnie.DAT` zawierają warianty, dane bez dowiązania i sztuczne wektory
robocze. Siatki powierzchniowe to dane odrębne od pomiarów podziemnych.
