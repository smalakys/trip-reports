# Report structure and the association's requirements

The Lithuanian Alpinism Association's requirements for a climb report (*Reikalavimai įkopimo ataskaitai*),
where each one appears in the report, and which `trip.yaml` field fills it. Agents use this as the
checklist when they interview a report's author; a requirement with no material is asked about, never
invented.

## Order of the report

1. **Titulinis puslapis** – title, subtitle, class and grade pills, headline numbers, dates, team.
2. **Maršruto informacija** – Bendrieji duomenys (one table), Maršruto aprašymas, Atskirų techninių atkarpų
   aprašymas (table, then route topos), Maršruto būklė ir įranga maršrute.
3. **Pasiruošimas ir logistika** – Aklimatizacija ir treniruočių įkopimai, Taktika, Įranga, Nakvynės,
   Pagalba iš šalies.
4. **Įkopimo eiga** – optional intro, Meteorologinės sąlygos, then the days.
5. **Įkopimo duomenys** – Viršūnių pasiekimo laikai, Dienų santrauka (with the GPS note), the expedition
   altitude chart (high altitude), then the map and elevation profile page(s).
6. **Pastabos ir rekomendacijos**.
7. **Nuotraukos**.

The story (sections 2–4) comes before the recorded data (section 5). There is no contents page, no summary
and no numbering.

## I. Įkopimo pasas (the climb's passport)

| Requirement | In the report | `trip.yaml` |
|---|---|---|
| Įkopimo klasė (uolinė, ledo, techninė, aukštuminė; also kalnų žygių) | Title-page pill; "Klasė" row | `kind`, `kind_note` |
| Kalnų rajonas, valstybė | "Valstybė, kalnų rajonas" row; title page | `region`, `country` |
| Viršūnės pavadinimas, aukštis | "Viršūnės" row; summit times | `peaks[].name`, `elevation_m`, `former_name` |
| Maršrutas, sudėtingumo kategorija; ar praeitas pirmą kartą | "Maršruto pavadinimas", "Sudėtingumas" rows; first ascents in the description | `title`, `grade`, `grade_system`, `ice_grade`, `ski_grade`; `route_description` |
| Aukščių skirtumas, ilgis, bendras statumas | Route rows of the sections table; description; daily summary totals | `routes[].note`, `route_description`, the track |
| Atskirų techninių atkarpų ilgis, pobūdis (uolos, ledas, sniegas), sudėtingumas | Atskirų techninių atkarpų aprašymas | `routes[].sections[]`: `name`, `grade`, `ice_grade`, `pitches`, `leader`, `note` |
| Laikas, praleistas įkopime (startas, maršruto pradžia, viršūnė, pabaiga, grįžimas) | Times in the diary; Viršūnių pasiekimo laikai; Dienų santrauka | `days[].text`, peak `lat`/`lon` (or `time`), the track |
| Nakvynių skaičius, vietos, sąlygos | Nakvynės table (or the "Nakvynė" column and camp tables for high altitude); profile bands | `accommodation`, `accommodation_intro`, `camps`, `base_camp` |
| Meteorologinės sąlygos | Meteorologinės sąlygos | `conditions` |
| Komandos vadovas, dalyviai, jų patirtis | "Dalyviai" row; the author's contact in a footnote | `participants[]`: `name`, `leader`, `experience`, `bio`, `note`, `reporter`, `contact` |

## II. Maršruto aprašymas (route description)

| Requirement | In the report | `trip.yaml` |
|---|---|---|
| Viršūnės ar sienos nuotrauka su pažymėtu maršrutu | Under the sections table | `route_topos` (a photo or drawing with the line marked) |
| Maršruto profilio schema; schema UIAA simboliais (Priedas Nr. 2) | Elevation profile (automatic); a UIAA-symbol topo for rock routes | the track; `route_topos` (`size: full`) |
| Techniškai sudėtingų atkarpų aprašymas ir nuotraukos | Sections table, diary, photos | `routes`, `days`, `photos` |
| Maršruto būklė ir įranga maršrute | Maršruto būklė ir įranga maršrute: two paragraphs, conditions then fixed gear | `route_conditions` |
| Kitų asmenų pagalba (nešikai, gelbėtojai, gidai, stovyklos, užmetimai) | Pagalba iš šalies | `support` |
| Dalyvių nuotraukos, nuotrauka ant viršūnės ar maršruto pabaigoje | Nuotraukos | `photos` |
| Taktiniai veiksmai, aklimatizaciniai ir treniruočių įkopimai | Taktika; Aklimatizacija ir treniruočių įkopimai | `tactics`, `acclimatisation` |
| Kalnų rajono žemėlapis ar schema | Map on OpenTopoMap tiles | `map.basemap: tiles`, `map.overview`, `map.detail` |
| Pastabos ir rekomendacijos ateityje kopsiantiems | Pastabos ir rekomendacijos | `recommendations` |

## By class

| Class | Extra material to ask for | Example |
|---|---|---|
| Techninė | The overall grade of combined routes (the hardest sections), rock grade or slope in each pill | [matterhorn](../examples/matterhorn/trip.yaml) |
| Aukštuminė | `base_camp`, every night above base camp in `accommodation` with its altitude, `camps`, acclimatisation rotations, who reached which summit | [lenino-virsune](../examples/lenino-virsune/trip.yaml) |
| Uolinė | A UIAA-symbol topo (`route_topos`, `size: full`), pitches and leaders per section | [piz-badile](../examples/piz-badile/trip.yaml) |
| Ledo | Water-ice grades per section (`ice_grade`), protection (ice screws, Abalakov threads), descent | [goulotte-chere](../examples/goulotte-chere/trip.yaml) |
| Kalnų žygių | `kind_note` (category of the trek), the SAC hiking grade or a ski grade, nights for every stage | [tour-du-mont-blanc](../examples/tour-du-mont-blanc/trip.yaml) |
