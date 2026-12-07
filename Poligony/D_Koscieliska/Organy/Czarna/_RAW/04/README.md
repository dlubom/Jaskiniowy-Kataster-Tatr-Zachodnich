# Czarna - paczka źródłowa 04

- **Status materiału:** dostępny
- **Pochodzenie danych:** Załącznik Compass.zip przekazany przez dlubom w [zgłoszeniu #175](https://github.com/dlubom/Jaskiniowy-Kataster-Tatr-Zachodnich/issues/175).
- **Autorzy pomiarów:** Zależnie od bloku. Ślepy Zaułek 2: Artur Amirowicz, Michał Gradziński, Sławomir Zagórski.
- **Daty pomiarów:** Zależnie od bloku. Ślepy Zaułek 2: 1991; w Compass wpisano 1.01.1991.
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
