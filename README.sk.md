[🇵🇱 Polski](README.md) | [🇬🇧 English](README.en.md) | 🇸🇰 **Slovenčina**

# Tatranský kataster jaskýň

![2D zobrazenie v programe Walls](doc/walls_2d_screen.png)
![3D zobrazenie v programe Walls](doc/walls_3d_screen.png)
![Survex Aven](doc/Survex.jpeg)

[![Latest Release](https://img.shields.io/github/v/release/dlubom/Jaskiniowy-Kataster-Tatr-Zachodnich)](https://github.com/dlubom/Jaskiniowy-Kataster-Tatr-Zachodnich/releases/latest)

[Stiahnite si najnovšie vydanie](https://github.com/dlubom/Jaskiniowy-Kataster-Tatr-Zachodnich/releases/latest)

[3D model online](https://dlubom.github.io/Jaskiniowy-Kataster-Tatr-Zachodnich/)

### Súbory na stiahnutie

- `JKTZ-vX.Y.Z.zip` obsahuje projekt Walls, model Survex, DXF a polygónové ťahy vo formáte SHP v priečinku `exports/caves/`.
- `JKTZ-sektory-vX.Y.Z.zip` zoskupuje tie isté súbory SHP (XYZ, EPSG:32634) podľa sektorov GPS katastra. Každý priečinok obsahuje zoznam `files.json` s názvami pre GIS a Potree.

### Popis projektu
Projekt má za cieľ zhromaždiť všetky kartografické údaje o tatranských jaskyniach na jednom mieste. Využitím softvéru Walls je hlavným cieľom vytvoriť priestorové zosumarizovanie meracích postupov, súradníc vstupov do jaskýň a modelu terénu. Projekt je otvorený pre všetkých záujemcov, aby uľahčil prieskumné, vzdelávacie a podporoval vedecký výskum. Zhromaždenie komplexných a presných údajov predstavuje výzvu kvôli rozmanitosti metód a času ich vykonávania.

### Doplňujúce súbory údajov

Kataster obsahuje objekty, pre ktoré sú k dispozícii údaje z jaskynných meraní. Dopĺňajú ho dva súvisiace súbory údajov, ktoré zahŕňajú aj objekty, ktoré zatiaľ nie sú v tomto repozitári:

- [GPS Kataster Obiektów Tatr](https://github.com/dlubom/gps-kataster-obiektow-tatr) — databáza GPS polôh vchodov do jaskýň a ďalších terénnych objektov. Tento projekt používa zverejnené najlepšie GPS merania na určenie súradníc vchodov. Hotové údaje pre GIS a prácu v teréne si môžete stiahnuť z [najnovšieho vydania](https://github.com/dlubom/gps-kataster-obiektow-tatr/releases/latest).
- [Georeferencer](https://github.com/dlubom/Georeferencer) — georeferencované skeny plánov jaskýň vo formáte GeoTIFF, ktoré zahŕňajú aj objekty bez údajov z meraní v tomto katastri. Hotový balík GeoTIFF si môžete stiahnuť z [najnovšieho vydania](https://github.com/dlubom/Georeferencer/releases/latest).

Projekt používa program Walls. Stiahnite si [najnovšie vydanie](https://github.com/wallscavesurvey/walls/releases) alebo si prečítajte [používateľskú príručku (PDF)](https://texasspeleologicalsurvey.org/software/walls/Walls_manual.pdf).

Projekt funguje aj v programe [Survex](https://survex.com/) — stačí nainštalovať najnovšiu verziu a otvoriť súbor `KATASTER.wpj` v programe Aven alebo skompilovať z príkazového riadku: `cavern KATASTER.wpj`. V programe Aven je možné načítať aj model terénu `Powierzchnia/Survex/N49E019_VF1.hgt`.

### Ako môžete pomôcť?
Začleníme do projektu aj vašu spoluprácu a zdieľanie vlastných meraní. Kontaktujte: [darek.lubomski@gmail.com](mailto:darek.lubomski@gmail.com).

Pokyny na prípravu prostredia pre nových vývojárov a ich agentov sú uvedené v
[CONTRIBUTING.md](https://github.com/dlubom/Jaskiniowy-Kataster-Tatr-Zachodnich/blob/master/CONTRIBUTING.md). Po naklonovaní repozitára začnite príkazom
`python scripts/initial-setup.py`.

### Licencia
[Creative Commons Attribution-ShareAlike 4.0](http://creativecommons.org/licenses/by-sa/4.0/).

### Obsah projektu
Aktuálny zoznam jaskýň zahrnutých do projektu nájdete v súbore [Zoznam jaskýň](LISTA_JASKIN.md).

### Súvisiace projekty
Stojí za zmienku projekt [Caves of the Tatra Mountains](https://github.com/RadostW/jaskinie) vedený Speleoklubu Warszawski. Uplatňujú odlišnú filozofiu — vychádzajú z vlastných súčasných terénnych meraní, nie zo získavania údajov z historických zdrojov. Využívajú tiež sekundárnu digitalizáciu plánov jaskýň, bez informácií o hĺbke. Je to zaujímavý prístup, hoci zamerať takto všetky tatranské jaskyne bude veľkou výzvou. Projekt používa formát Survex a je licencovaný pod CC BY-SA 4.0.

### História zmien
Všetky zmeny v projekte sú zdokumentované v súbore [CHANGELOG.md](CHANGELOG.md).

### Zdrojové súbory `_RAW/`
Vydanie vo formáte ZIP neobsahuje adresáre `_RAW/` s pôvodnými zdrojovými súbormi meraní. Tieto slúžia na overenie a archiváciu údajov. Ak ich chcete získať, naklonujte repozitár alebo si stiahnite [vetvu master](https://github.com/dlubom/Jaskiniowy-Kataster-Tatr-Zachodnich/archive/refs/heads/master.zip).
