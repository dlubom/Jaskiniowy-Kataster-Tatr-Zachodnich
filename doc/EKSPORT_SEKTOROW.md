# Ciągi pomiarowe według sektorów KOT

Dla GIS i Potree rozpakuj `JKTZ-sektory-<wersja>.zip`. Każdy folder ma kod
sektora z GPS Katastru Obiektów Tatr (KOT). `PL` i `SK` oznaczają odpowiednio
Polskę i Słowację poza sektorami. W folderze znajdują się pełne zestawy
`.shp`, `.shx`, `.dbf`, `.prj` oraz jeden `files.json` w UTF-8 bez BOM.
Ścieżki są względne wobec tego pliku. Poniższy przykład przedstawia KSZ.

```json
{
  "files": [
    {"path": "BandziochKom.shp", "label": "Bańdzioch Kominiarski"},
    {"path": "Pawlikowskiego.shp", "label": "Jaskinie Pawlikowskiego"}
  ]
}
```

Wpisy są posortowane według polskich etykiet, a przy remisie według nazwy pliku.
Puste sektory są pomijane. Kolory ustala odbiorca.

Główna paczka `JKTZ-<wersja>.zip` zachowuje projekt Walls, model Survex,
DXF, zbiorczy SHP i płaski katalog `exports/caves/`. Importer jktz-mapa czyta
rekurencyjnie wszystkie SHP spod tej ścieżki. Rozpakuj paczkę sektorową osobno,
aby uniknąć zdublowania geometrii.

## Generowanie lokalne

W czystym katalogu projektu z Pythonem 3.12, Survex i GDAL wykonaj:

```bash
uv sync --locked --python 3.12
uv run jktz-gps-snapshot logs/gps-snapshot
uv run jktz-validate --gps-snapshot logs/gps-snapshot --export-version test --sectors
uv run jktz-build-zip test
```

Katalog migawki musi być nowy lub pusty, a `exports/` nie może istnieć.
Jeśli masz już sprawdzoną migawkę, pomiń pobieranie i wskaż jej katalog.
Walidator kopiuje lokalną migawkę do katalogu tymczasowego. Sprawdza sumy
SHA-256 kopii `best-measurements.csv` i `katalog.gpkg` względem `snapshot.json`
i korzysta z tych kopii aż do zakończenia eksportu. Etap sektorowy sprawdza
zgodność par `(object_id, measurement_id)` w CSV i warstwie `best`, również
dla otworów bez ciągu JKTZ. Wymaga pól `best.sector_code` i
`best.sector_name` ([KOT #58](https://github.com/dlubom/gps-kataster-obiektow-tatr/pull/58)).
Odwołania w SRV i szablonie wymagają identyfikatorów `O-…`. Starsza migawka
z identyfikatorami sektorowymi zatrzyma walidację, a brak kolumn sektorów
zatrzyma pakowanie. Dla uzgodnionego testu przed wydaniem KOT można podać
sprawdzoną migawkę także lokalnemu hookowi, np.
`JKTZ_GPS_SNAPSHOT="$PWD/logs/gps-snapshot" git push`. Domyślnie hook i CI
pobierają najnowsze wydanie.

Trzecie polecenie zapisuje sprawdzone `exports/` i `JKTZ-sektory-test.zip`.
Jeśli w miejscu ZIP-u istnieje katalog, walidacja zatrzyma się przed kompilacją.
Jeśli zapis ZIP-u się nie powiedzie, walidator wycofa własny katalog `exports/`
i zachowa wcześniejszy ZIP. Po usunięciu przeszkody ponów trzecie polecenie.
Ostatnie polecenie tworzy główny `JKTZ-test.zip`. Aby tylko przetestować oba eksporty,
pomiń `--export-version test` i ostatnie polecenie. Zwykłe `jktz-validate`
i `jktz-exports` zachowują dotychczasowe działanie. W CI pakowanie PR
oraz wydania zawsze włącza `--sectors` na tej samej migawce co walidacja.
W PR obie paczki są osobnymi artefaktami na 14 dni.

## Dodawanie ciągu i decyzje historyczne

1. Uzupełnij podziemne SRV o `CAVE_ID` i `OBJECT_REF` dla otworów.
   Pierwszy człon nazwy stacji wskazuje istniejący zestaw SHP zgodnie
   z filtrem Survex. Dla każdego obiektu weryfikowane jest przejście
   z `objects.cave_id` przez `caves.system_cave_id` do końcowego `CAVE_ID`.
   Pomiary powierzchniowe nie decydują o przypisaniu.
2. Dodaj nazwę bez rozszerzenia i etykietę do `LABELS` w
   [sector_config.py](../src/jktz/exports/sector_config.py). Nazwy uzgodnione
   z WROGEO mogą różnić się od nazw katalogowych. Osobne zestawy dla jednego
   systemu, np. Lodowa Miętusia i Studnia w Kazalnicy, zachowują własne wpisy.
3. Dla wszystkich otworów końcowej jaskini lub systemu, również poza pomiarami
   JKTZ, sprawdź sektory warstwy `best`. Jeśli jest ich kilka, dodaj do
   `HISTORICAL_ENTRANCES` parę końcowy identyfikator → identyfikator otworu
   z najwcześniejszym udokumentowanym odkryciem. Podaj datę, uzasadnienie
   i źródło w komentarzu. Kod sektora zawsze pochodzi z bieżącej migawki.
   Brak decyzji, obcy otwór lub brak danych Best blokują paczkę.
4. Uruchom walidację z `--sectors`. Po kontroli liczby odcinków, geometrii,
   atrybutów, CRS i zasięgu walidator pakuje oryginalne pliki XYZ
   w EPSG:32634 bez przycinania. Następnie odczytuje ZIP i porównuje
   listę wpisów oraz bajty wszystkich składników i manifestów.

Podstawą decyzji jest pole `exploration_history` w
[jaskinie_polski_pig_dump.jsonl](jaskinie_polski_pig_dump.jsonl).

| System | Otwór | Uzasadnienie |
| --- | --- | --- |
| [Bańdzioch Kominiarski](https://jaskiniepolski.pgi.gov.pl/Details/Information/1299) | O-0593 | Wejście dolne odkryto 11.07.1968. Dzisiejszy górny otwór poznano 23.09.1976. |
| [Wielka Śnieżna](https://jaskiniepolski.pgi.gov.pl/Details/Information/490) | O-0745 | Śnieżną odnaleziono 07.07.1959, Wielką Litworową w 1962 r. Dla Jasnego Awenu PIG podaje tylko 1959 r. Kolejność odkryć w tym roku pozostaje niepewna. Oba otwory leżą w MLZ w sprawdzonej migawce. |
| [Ptasia Studnia](https://jaskiniepolski.pgi.gov.pl/Details/Information/1473) | O-0870 | Janusz Flach odkrył Ptasią Studnię 10.07.1960. Lodową Litworową poznano następnego dnia, a Jaskinię nad Dachem w listopadzie 1962 r. |
