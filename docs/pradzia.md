# Kaip paruošti įkopimo ataskaitą su Claude Code

Šis vadovas skirtas alpinistams, kurie nėra programuotojai. Jums nereikės rašyti kodo ar mokytis komandų:
ataskaitą paruošia Claude Code, o jūs pasakojate apie įkopimą, atsakote į klausimus ir sakote, ką pakeisti.

*English: [getting-started.md](getting-started.md).*

## Ką gausite

- **Ataskaitą PDF formatu (A4)**, kurios struktūra atitinka Lietuvos alpinizmo asociacijos reikalavimus
  įkopimo ataskaitai: titulinis puslapis, bendrieji duomenys ir komanda, maršruto aprašymas ir techninės
  atkarpos, pasiruošimas ir logistika, įkopimo eiga (orai ir dienoraštis), įkopimo duomenys (viršūnių
  laikai, dienų santrauka, žemėlapis ir aukščio profilis), pastabos ir rekomendacijos, nuotraukos.
- **Dvi PDF versijas**: pilnos kokybės – spausdinti ir archyvuoti, ir lengvesnę (`-web`) – siųsti el. paštu
  ar dėti į svetainę.

Kaip tai atrodo, matyti [pavyzdžiuose](../README.md#examples): po vieną techninės, aukštuminės, uolinės,
ledo ir kalnų žygių klasės ataskaitą.

## Ko reikia

- Kompiuterio (macOS, Windows arba Linux) su internetu.
- Claude paskyros su mokamu planu, kuriame yra Claude Code (Pro arba Max).
- Maždaug 15 minučių pirmam paruošimui. Vėliau kiekviena nauja ataskaita prasideda iškart.

## 1. Įdiekite Claude

1. Parsisiųskite ir įdiekite [Claude darbalaukio programą](https://claude.ai/download).
2. Prisijunkite savo Claude paskyra.
3. Programos viršuje pasirinkite skiltį **Code**. Ten dirbsite su ataskaitomis.

## 2. Parsisiųskite šią saugyklą

Paprasčiausias būdas:

1. Atsisiųskite [ZIP archyvą](https://github.com/smalakys/trip-reports/archive/refs/heads/main.zip).
2. Išarchyvuokite jį ten, kur laikysite ataskaitas, pavyzdžiui, `Dokumentai/trip-reports`.

Jei kompiuteryje turite `git`, galite Claude paprašyti: „Parsisiųsk https://github.com/smalakys/trip-reports
į mano Dokumentų aplanką“. Taip vėliau bus paprasčiau atnaujinti (žr. „Dažni klausimai“).

## 3. Paruoškite darbui (vieną kartą)

1. Claude Code pasirinkite aplanką `trip-reports`, kurį ką tik išarchyvavote.
2. Parašykite: **„Paruošk šią saugyklą darbui.“**
3. Claude patikrins, ar kompiuteryje yra Python (3.11 arba naujesnė versija) ir Ghostscript, prireikus
   paaiškins, kaip juos įdiegti, ir įdiegs ataskaitų įrankį. Pabaigoje sukurs pavyzdinę ataskaitą, kad
   įsitikintų, jog viskas veikia.

**Leidimai.** Claude prieš paleisdamas komandas kompiuteryje prašo jūsų leidimo. Perskaitykite, ką jis
nori padaryti: įprastos šio darbo komandos – `tripreport`, `make`, `pip`, failų kopijavimas į aplanką
`reports/`. Jei nesuprantate, ką komanda daro, paklauskite Claude: „Ką ši komanda daro?“

## 4. Ką paruošti prieš kuriant ataskaitą

Nebūtina turėti visko – Claude paklaus to, ko trūksta. Tačiau kuo daugiau medžiagos, tuo geresnė ataskaita.

| Medžiaga | Kur ją gauti | Pastabos |
|---|---|---|
| **GPS įrašai (GPX)** | Garmin Connect ir Strava svetainėse: atidarykite veiklą → meniu → *Export GPX*. Kitose programėlėse ieškokite *Export* ar *GPX*. | Kiekvienos dienos failas atskirai – gerai, Claude juos sujungs. Pulso ir kiti jutiklių duomenys bus pašalinti. |
| **Nuotraukos** | Telefonas, fotoaparatas | Sudėkite į vieną aplanką. Pasakykite, kas fotografavo (pagal nutylėjimą – ataskaitos autorius). Pažymėkite, kurią norite ant viršelio. |
| **Užrašai** | Dienoraštis, žinutės, balso įrašo tekstas | Bet kokia forma ir kalba. Svarbiausia – laikai, vietos, sąlygos, sunkumai, sprendimai. |
| **Komanda** | – | Dalyvių vardai, pavardės, svarbiausi ankstesni įkopimai, kas rengė ataskaitą ir jo kontaktas. |
| **Maršruto vadovas** | Knyga, svetainė | Maršruto pavadinimas, sudėtingumas, ilgis. Galite nufotografuoti puslapius. |

Medžiagą galite palikti, pavyzdžiui, aplanke „Atsisiuntimai“ – Claude ją nukopijuos ten, kur reikia.

## 5. Pirmoji ataskaita

Parašykite Claude, pavyzdžiui:

> Noriu paruošti įkopimo į Gran Paradiso ataskaitą. GPX failai ir nuotraukos – aplanke Atsisiuntimai/Gran
> Paradiso. Kopėme su Jonu 2026 m. liepos 3–5 d., nakvojome Rifugio Vittorio Emanuele. Mano užrašai: ...

Toliau Claude:

1. sukurs ataskaitos aplanką `reports/<pavadinimas>/` ir nukopijuos į jį jūsų failus;
2. paklaus to, ko trūksta (klasė, sudėtingumas, komanda, orai, įranga, nakvynės, pagalba iš šalies);
3. parašys tekstą lietuviškai, laikydamasis alpinizmo terminų žodyno
   ([terminology-lt.md](terminology-lt.md)), ir niekada neišgalvos faktų – ko nežino, to paklaus;
4. sudarys ataskaitą, peržiūrės kiekvieną puslapį ir pasakys, kur rasti PDF.

Ataskaita laikoma aplanke `reports/<pavadinimas>/out/`:

- `report-lt.pdf` – pilnos kokybės (spausdinti, archyvuoti, pateikti asociacijai);
- `report-lt-web.pdf` – lengvesnė (el. paštui ir svetainei).

## 6. Pataisymai

Peržiūrėkite PDF ir sakykite, ką pakeisti, savais žodžiais:

- „Antros dienos aprašyme parašyk, kad 10:30 apsisukome dėl vėjo.“
- „Pirmoji nuotrauka turi būti ant viršelio.“
- „Pridėk šias nuotraukas iš aplanko Atsisiuntimai/Nauji.“
- „Patikrink visą tekstą: ar terminai teisingi ir ar niekur neprieštarauja skaičiai.“
- „Pasiūlyk kelis ataskaitos pavadinimus ir paantraštes.“

Claude kiekvieną kartą iš naujo sudarys PDF. Galite redaguoti ir patys: visas ataskaitos tekstas yra faile
`reports/<pavadinimas>/trip.yaml`.

## Privatumas

- Aplankas `reports/` niekada neįkeliamas į internetą: jūsų GPS įrašai, nuotraukos ir ataskaitos lieka
  jūsų kompiuteryje.
- Iš GPS failų pašalinami pulso, kadencijos ir galios duomenys.
- Kitų žmonių kontaktų ataskaitoje nenurodykite be jų sutikimo. Ataskaitos autoriaus kontaktas rašomas
  pastaboje po bendrųjų duomenų lentele.

## Dažni klausimai

**Claude rašo angliškai.** Parašykite jam lietuviškai – atsakys lietuviškai. Ataskaitos tekstas visada
rašomas lietuviškai (arba angliškai, jei to paprašysite).

**Ataskaitoje klaida skaičiuose (atstumas, pakilimas).** Skaičiai paimti iš GPS įrašo, kuris visada turi
paklaidų. Jei turite patikimesnius bendrus skaičius (iš maršruto vadovo), pasakykite juos Claude: visų
dienų skaičiai bus proporcingai pataisyti.

**Nėra GPS įrašo.** Ataskaitą galima paruošti ir be jo, bet tada nebus žemėlapio, aukščio profilio ir dienų
santraukos lentelės. Kartais įrašą turi kitas komandos narys.

**Kaip atnaujinti įrankį?** Jei parsisiuntėte ZIP: parsisiųskite naują ZIP, išarchyvuokite ir perkelkite į
jį savo aplanką `reports/`. Jei parsisiuntėte su `git`: paprašykite Claude „Atnaujink saugyklą“.

**Ar galiu pakeisti ataskaitos išvaizdą?** Atskiros ataskaitos turinį – taip, prašykite Claude. Bendrą visų
ataskaitų išvaizdą (spalvas, šriftus, skyrių tvarką) keičia saugyklos prižiūrėtojas, kad visos ataskaitos
atrodytų vienodai; pasiūlymus rašykite [GitHub](https://github.com/smalakys/trip-reports/issues).

**Kiek tai kainuoja?** Pats įrankis nemokamas. Claude Code naudojimas įskaičiuotas į jūsų Claude planą.
