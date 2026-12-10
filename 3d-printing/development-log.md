# 3D Printimine — Arenduspäevik (`3d-printing/development-log.md`)

> Märkus: Esialgsed L1 ja L2 töösessioonid dokumenteeriti ainult CAD/STL/3mf failide ja `layout.md` kaudu. Allolev päevik koondab olemasolevatest failidest ja commit'idest kontrollitud faktid ning märgib ausalt, mis jäi mõõtmata või vajab uuesti printimist.

## Labor 1 — Kuubid, paindlik tükk ja pastakahoidik (arhiivikokkuvõte)
* **Tegime:** Modelleerisime ja eksportisime lõtkuproovi kuubid (`kuub.stl`, `Cube5x5.stl`, `Cube5x52.stl` 0 mm lõtkuga ja `cubefinalfinalmaybev3.f3d` / `GAP1.3mf` 0,1 mm lõtkuga külje kohta), paindliku konsooltala (`paindliktükk1.f3d`, paksus `1,5 mm`) ning pastakahoidiku versioonid v2 (`108 mm`, ainult `.stl`) ja v3 (`82 mm`, salvestatud ekslikult nimedega `pastakahoidja2.f3d` / `pastakahoidja2.3mf`).
* **Juhtus (numbrid):** 0,1 mm külje kohta lõtk sulas kuubis kinni; varasemates meeskonnavestlustes meenutati, et 0,2 mm hakkas algul kinni ja pärast lahtimurdmist liikus ning 0,3 mm liikus vabalt, kuid repos puuduvad vastavad kontrollitud prindifailid/fotod (säilitatud mälestusena, mitte tõendatud mõõtmisena — enne kindla läve väitmist tuleb 0,2 mm kuup uuesti printida ja pildistada). Paindliku tüki `PAINDLIKT.md` numbrid (`5/10/15/20/30 mm`, 2 mm tala) olid disainiplaani näited, mitte prinditud `1,5 mm` detaili mõõtmised.
* **Otsustasime, ja miks:** Kasutasime L1-s pastakahoidiku kompaktsemat v3 (`82 mm`) kuju.
* **Lahti järgmiseks korraks:** Printida 0,2 mm kuup, mõõta `1,5 mm` paindliku tüki elastsus/püsipaine/murdumine, nimetada `pastakahoidja2.*` ümber v3-ks ja lisada fotod prinditud detailidest ning robotil olevast hoidikust.

## Labor 2 — Gridfinity hoidikud ja kaamerakinnitused (arhiivikokkuvõte)
* **Tegime:** Koostasime Gridfinity hoidikute koosti `lab2_models.f3z` (6 disaini: klaasi sisendhoidik `Lab2_Glass_Input_Holder`, `lab2_bin_1x1_gridify`, `Kamera holder`, kolm 2×2 Atomi/aku hoidiku versiooni), 1×1 kalibreerimiskasti (`41,2 × 41,2 × 20 mm`), veebikaamera torni v2 → v3 (`2h28m` → `3h51m`, `+10 g`, `+1 h 23 min`) ning `L_front_pos` ja `C920 Holder Only - Fit Test` proovid.
* **Juhtus (numbrid):** Õppejõu kontroll (04.12.2026) tuvastas kolm lahknevust: (1) klaasi sisendhoidiku mudelis on `glass_width = 30 mm` (pesa `30,6 mm`), kuigi labori klaas on `24 mm` (`layout.md` ütleb `24,4 mm`); (2) `layout.md` ja `config.json`/`cells.json` kasutavad erinevaid ruute (Rida 1 `X = 401,19` vs valem `391,5`); (3) kaameratoru ava lõtk `socketClearance = 0,2 mm` läbimõõdule on sama `0,1 mm/külg`, mis L1 kuubis kinni sulas.
* **Otsustasime, ja miks:** Mõõtsime 05.12.2026 komponendid nihikuga üle ja dokumenteerisime tulemused failides `layout.md`, `print_todo.md` ja `checklist.md` (commit'id `378a0bd`–`be9c9b8`).
* **Lahti järgmiseks korraks:** Parandada klaasihoidiku parameeter (`24 mm` klaasile) ja printida uuesti, ühtlustada `layout.md` ja roboti `config.json`/`cells.json`, teha `refit_test.csv` (5 ringi × 4 klaasi), lisada fotod ja XIAO tööriistakaamera kinnitus.

## 05.12.2026 — kohal: Daniel (õppejõu tagasiside dokumentatsiooni parandused)
* **Tegime:** Lõime `3d-printing/development-log.md`, lisasime `lab1/docs/bom.md`, märkisime `PAINDLIKT.md`-s selgelt, mis on plaan vs prinditud `1,5 mm` tala, ning täitsime `lab1/README.md` ja `lab2/Readme.md` „KAARDISTA ISE” osad koos failide inventuuri, lahknevuste ausa selgituse ja 3-realiste selgitustega mõõtmata numbritele.
* **Lahti järgmiseks korraks:** Füüsilised mõõtmised, fotod, 0,2 mm kuup ja parandatud 24 mm klaasihoidiku uuesti printimine.

## 05.12.2026 — Sergei / ChatGPT, dokumentide järelkontroll

- **Parandus varasemale kirjele:** 24 mm klaas oli õppejõu esialgne eeldus. Toomase mõõtmised 29,67×29,67 ja 29,58×29,67 mm, paksus 1,55 mm on [layout](lab2/docs/layout.md). Töömõõt 29,7 mm; 30,6 mm pesa arvutuslik lõtk 0,45 mm/külg. 24 mm peale ei muudeta. Varasem päevikusissekanne säilitatud ajalooliselt.
- **Tegime:** dokumentide ja mudelifailide register, v3 failinime parandus (samad blobid), kontrollnimekirja tõendite audit, ruudustiku võrdlus ja kaamera/refit selgitused. [L1 mudelid](lab1/docs/models.md), [L2 mudelid](lab2/docs/models.md), [koordinaadid](lab2/docs/grid_reconciliation.md). 03.10 K ja M joonistamise tõend Nutilahenduste päevikus; hoidiku versiooni ei kinnita.
- **Juhtus:** X lähteväärtuste arvutuslik vahe 9,69125 mm; sama kuubi ja toru läbimõõdulõtk 0,2 mm = 0,1 mm/külg. Uusi mõõtmisi, CAD ümbermodelleerimist ega printeri/roboti katseid ei tehtud.
- **Lahti:** füüsilised fotod, 0,2 mm kuup, painde/Z-piir, kalibreerimine, kaamera ja 20 haaret; õppejõu nimetatud C920 bgcode ei leitud praegusest puust. Mudelit ega robotikoordinaate ei muudetud.


## 05.12.2026 — kohal: Toomas (teised kohalolijad kinnitamata)

- Tegime: mõõtsime prinditud klaasipesa, proovisime klaasi sobivust ning kalibreerisime ruudustiku nelja punktiga pärast esialgset ebatäpset liikumist.
- Juhtus: pesa ≈30,4 mm (nihikuga raske järjepidevalt mõõta), klaas sobib ja liigub veidi külgsuunas; arvutuslik külglõtk ≈0,35 mm. Kalibreerimise jäägid 0,58 mm, samm 42,19 × 41,69 mm, klaasi Z −151,1 mm. I3 ja J3 vahel 10/10 edukat üleviimist.
- Otsustasime: klaasipesa ei muudeta 24 mm peale; kasutame mõõdetud XY kalibreerimist. [Mõõdud](lab2/docs/layout.md), [kalibreerimine](lab2/docs/grid_reconciliation.md).
- Lahti: sõltumatu kauge ruudu viga, ruudustiku Z referents, tegelik paigutus, 20 klaasi katse ja 42 mm nihutamiskatse.

### 05.12.2026 — faili taastamine Git ajaloost (ChatGPT)
Õppejõu viidatud C920 prooviprindi bgcode oli 04.12 commit'is `1a37c0a` juurkaustas, kuid uuemas puus puudus. Taastatud `lab2/models/camera_upperholder_TEST_0.4n_0.2mm_PLA_COREONE_45m.bgcode` sama blobi SHA-ga `9f2a6fb701690632a153d9271f3e45600d67dab0`. Uut slicing'ut ega printi ei tehtud.

## 05.12.2026 — Sergei, täiendavate Fusioni mudelite üleandmine (dokumenteeris ChatGPT)

- **Tegime:** Sergei kinnitas Cube ülesande ja XIAO füüsilise kinnituse tegemist ning saatis 6 Fusioni arhiivi (3 kuubimudelit, 3 kaamerakinnitust). Kontrollisime ZIP-struktuuri, sisseehitatud eelvaateid, baidimahte ja Git blob SHA-1. [Saadud failide register](received_models_2026-12-05.md).
- **Juhtus:** kaks samanimelist arhiivi erinevad repos olevatest baitidest; säilitame uued eraldi versioonid. Varasem päeviku meenutus 0,2 mm pärast lahtimurdmist ja 0,3 mm vabalt jääb meeskonna tähelepanekuks, mitte uueks mõõtmiseks. XIAO kinnitus ei ole enam tegemata füüsiline töö.
- **Otsustasime:** varasemaid päevikukirjeid ei muudeta, aktiivsed README, mudeliregistrid ja TODO täpsustatakse. Faile ei muudeta ega kirjutata üle. Binaarfailid on ette valmistatud repo kaustadesse, käesoleva dokumentatsioonikommiti ajal ootavad eraldi Git'i lisamist (otsene binaarülekanne ei olnud võimalik).
- **Lahti:** kontrollida arhiivide lisamine kontrollsummade järgi; täpne lõtkuparameetrite ja eksportide vastavus, painde/Z mõõtmised, foto, kaamera toide/kaal ja refit-katsed jäävad kinnitamata. Uusi füüsilisi katseid ei tehtud.


## 06.12.2026 — Toomas (teised kohalolijad kinnitamata)

- Tegime: klaasi läbijooksu ja korduvpaigutuse katse, kaks klaasi kümnes ringis.
- Juhtus: kõik 20 tsüklit õnnestusid (20/20); esimesed kaks ringi 10%, kolmas 50%, hilisemaid kiirusi eraldi ei kinnitatud. Pärast esimest ringi robot taaskäivitati. Kiiruse muutmise ajal muid muudatusi ei tehtud.
- Otsustasime: dokumenteerida tegelik 10 × 2 protokoll, sest kasutada oli ainult kaks klaasi. [CSV](lab2/docs/refit_test.csv), [aruanne](lab2/docs/refit_test.md).
- Lahti: õppejõu kinnitus asendusprotokollile; 42 mm nihutamiskatse, sõltumatu kauge ruudu viga ja pinna Z, fotod ja kaamera mõõtmised.


### 06.12.2026 — nihutamiskatse (Toomas)

- Pärast 20 tsüklit viidi sisendhoidik I2-st I3-sse; tööjaam H2 ja väljund E2 jäid samaks. Jada muudeti I3 → H2 → E2, ilma uue punkti õpetamiseta; operaator kinnitas õnnestumist.
- Üks eraldi edukas tsükkel, [CSV](lab2/docs/moved_holder_test.csv). Nominaal 42 mm, arvutatud rea samm 41,689 mm. Füüsiline nihe ega mõõteviga ei ole logitud.
- Lahti: sõltumatu kauge ruudu XY/Z mõõtmine ja kaamera mõõtmised.


### 06.12.2026 — E3 sõltumatu XY kontroll (Toomas)

- Rakenduse XY 313,77 / −21,63 mm; käsitsi keskpunkti joondades 315,28 / −21,63 mm. Arvutatud erinevus 1,51 mm, üle 1 mm sihi. [CSV](lab2/docs/grid_verification.csv).
- Atomi ja täiskomplekti hoidikute lehtrid aitavad operaatori sõnul väikseid nihkeid mehaaniliselt kompenseerida; nende tolerantsivahemik mõõtmata. Edukas koostamisprotsess ei võrdu alla 1 mm XY täpsusega.
- E3 on sõltumatu, kuid sisemine ruut. Telgede suund, kaugem ruut ja pinna Z veel kontrollida.


## 08.12.2026 — Toomas

Ruudustik kalibreeriti nelja plaadi kaupa, kahe referentsiga plaadi kohta (8 punkti), sest ühe afiinse mudeli korral esines lokaalseid nihkeid ja kahtlustati plaatide ühenduskohti. Lõplikus kontrollis C2, H1, C4, H4 ja H3: 4/5 punkti 1 mm piires, keskmine 0,443 mm; H1 1,239 mm. [Referentsid ja tulemused](lab2/docs/grid_reconciliation.md). Vahepealseid kalibreerimiskatseid ega Z preset'ide muudatusi eraldi ei loetletud. Pinna Z referents mõõdeti samal päeval: −156,86 mm (iminapa esmakontakt).



**08.12.2026 — kaamerakomplekti kaal:** operaatori kaalutud XIAO kaamerakomplekt 10,62 g (2,124% 500 g kogukoormuse piirist). Kaaluti lisatav komplekt eraldi, mitte kogu tööriista enne ja pärast. Algse tööriista massi, paigaldatud kogumassi ja koormusvaru ei mõõdetud; komplekti täpset osade loetelu ega kaalu mõõtemääramatust ei logitud. Varasem 15–25 g hinnang hõlmas ka kaablit; võrreldavus pole kinnitatud.


**08.12.2026 — lauakaamera kõrgus:** Logitech C920 objektiivi keskpunkt on ruudustiku pinnast ligikaudu 50 cm (500 mm) kõrgusel. Operaatori ligikaudne mõõtmine; piisavalt pikka joonlauda ei olnud, täpsem mõõtemääramatus teadmata. Kogu ruudustiku nähtavus, roboti maksimaalne kõrgus, vibratsioon ja eemaldamise-järgse paigutuse korduvus vajavad eraldi kontrolli.




08.12.2026 — lauakaamera stabiilsuskatse 100% kiiruse seadistusega: 1920 × 1080, 927 kaadrit, maksimaalne pildinihe 0,626 px. Aku paigaldamise etapp jäeti ohutuse tõttu välja. Operaator vähendas katse ajal autofookuse mõju. Tegelikku TCP kiirust ei logitud. Täpsem meetod ja tulemused kaamera dokumentatsioonis.


**08.12.2026 — fototõendid:** operaator edastas kümme pilti, sh XIAO ja C920 kaameravaated, kinnitused, tööjaam, hoidikud ja kalibreerimishoidik. C920 tegelik 1280 × 720 ekraanipilt asendab varem ettevalmistatud videokaadri. Failid on üles laaditud kausta `3d-printing/lab2/docs/images/`; kõik kümme fotot on repos. Täpne loend kaamera dokumentatsioonis.


**08.12.2026 — XIAO kaamera toide:** valiti USB-C–USB-C kaabel tööjaama monitori USB-C pesast. Lahendus on lihtne, sest kõigi labori monitoride juures oli USB-C–USB-C kaabel juba olemas ning eraldi kaablit ei olnud vaja otsida. Aku lisaks käe otsa massi ja vajaks laadimist; roboti tööriistapordist toitmine eeldaks pinge ja ühenduse sobivuse kontrolli ning vajadusel pingemuundurit. Need on alternatiivide tehnilised puudused, mitte eraldi tehtud võrdluskatsed. Kaamera töötab valitud toitega; kaabli kinnituse, tõmbetõkke, lõtku ja kogu liikumisulatuse kontrolli ei ole eraldi kinnitatud.


## 10.12.2026 — esitamise eelkontroll

Pastakahoidik pildistati MG400 küljes. Uus jaama v20 varukoopia sisaldab lõplikku kalibreerimist, hoidikuid ja jadasid. Labor 2 README koondab olemasolevad tulemused ühte tabelisse; varasemad päeviku sissekanded jäävad alles.
