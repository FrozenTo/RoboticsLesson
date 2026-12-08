# Labor 2 — tellimus (BOM)

Tellimus läheb välja **16.10.26** ja peab jõudma kohale enne kaitsmist.
Iga rea juures on üks lause, **milline osa seda küsib**.

> **KAARDISTA ISE.** Täida kogused ja lõplik otsus (kui midagi ära jätta, kirjuta miks).

| # | Osa | Kogus | Küsib (osa) | Põhjendus |
| :--- | :--- | :--- | :--- | :--- |
| 1 | PLA filament | | kõik prindid | Hoidikud + kalibreerimisprint + paar ümbertegemist |
| 2 | Atomi mannekeen (nominaal 24 × 24 × 13 mm; päris Atom 24,10 × 24,10 × 13,05 mm) | | Töökoha hoidik | Töökohal istub mannekeen, päris Atomi ei kulutata |
| 3 | Akumoodulid | | Sisendhoidik | Vähemalt üks, et pesa päris asja peal proovida |
| 4 | Polükarbonaatklaasid: mõõdetud töömõõt 29,7 × 29,7 × 1,55 mm | ≥ 4 + varu | Klaasi sisendhoidik, test | Töölehe kavandatud kogus ≥4 + varu; tegelik tellimus/kogus kinnitamata |
| 5 | 6 × 2 mm magnetid | | Hoidiku jalg | Kui jala lõtk on liiga suur ja hoidik loksub |
| 6 | Seeed XIAO ESP32S3 Sense (113991115) | 1 | Tööriista kaamera | Kaameramoodul iminapa kõrvale |
| 7 | USB-C–USB-C kaabel | 1 | Tööriista kaamera toide | Tööjaama monitori USB-C pesast |
| 8 | USB veebikaamera (UHD) | 1 | Laua kohal olev kaamera | Teine kaamera, näeb kogu lauda |
| 9 | USB pikenduskaabel | 1 | Veebikaamera | Peab ulatuma posti otsast jaamani |
| 10 | Juhtme kinnitus / tõmbetõke | | Tööriista kaamera toide | Kinnitus on osa prindist, mitte kleeplint |

## Kaamera toide — otsus

Vali üks kolmest (vt [`../Readme.md`](../Readme.md) osa 4) ja kirjuta, miks:

- [x] USB-C juhe — lihtsaim, aga juhe peab kaasa tulema; kinnitus ja tõmbetõke vajalikud.
- [ ] Aku kaamera juures — juhet ei ole, aga aku on kaal käe otsas ja saab tühjaks.
- [ ] Roboti enda toide käe otsast — mõõda pinge enne ühendamist; vale pinge katkestab mooduli.

**Valik ja põhjendus:** USB-C–USB-C kaabel monitori USB-C pesast; lihtne, sest monitoride juures olid USB-C–USB-C kaablid juba olemas ning eraldi kaablit ei olnud vaja otsida. Kaabli liikumisulatuse ja tõmbetõkke kontroll eraldi kinnitamata. Labori 2 kaamerate kood ja BOM on [Nutilahendused](../../../Nutilahendused/lab2/docs/bom.md).

## Kasutatud vahendid (kinnituseks)

- 3D-printer: Prusa CORE One Gen2
- Materjal: Prusa PLA
- Viilutaja: PrusaSlicer
- CAD: Autodesk Fusion 360


05.12.2026: [nihikumõõdud](layout.md); klaasi 24 mm oli töölehe nominaal, mitte kasutatud klaas. Tellimuse tegelikke koguseid ega Mouseri koode ei ole leitud; tühjad kogused on kinnitamata, mitte null. Printeri ja materjali kohta vt päevikut; 3D L1 BOM-i u 50 g on hinnang, mitte kaalumine.
