# Andmehõive Labor 3 — komponentide loend (BOM)

**Staatus:** vajaduste inventuur, **mitte ostukinnitus**. Tellimistähtaeg oli **06.11.2026**; tellimuse esitamist ei ole kontrollitud; allpool on 06.12 seisuga kinnitatud olemasolevad osad. Osade täpsed mudelid ja Mouseri koodid tuleb vajadusel tegelikult tarnitud osadelt/dokumentidest üle vaadata.

| Osa | Ülesanne ja kontroll | Päritolu ülesandes | Tegelik olemasolu |
| --- | --- | --- | --- |
| 3/2 solenoidklapp — Crouzet 81519 | Märgistus DC 24 V, 1 W, 24/44/MM. Arvutuslik nimivool 41,7 mA ja takistus 576 Ω; 06.12 Tenma toiteallika näit 24 V / 37 mA impulsi ajal, 0 mA pärast impulssi; mõõdetud takistus puudub. Vooluta pneumaatiline asend tuleb süsteemis kinnitada. | Õppejõult | Olemas, Sergei kinnitas varasemat kontrolli |
| M5Stack Mini 3A Relay Unit | Atomi signaali ja klapi mähise koormuse eraldamine; COM–NC kinni ja COM–NO lahti vooluta, 06.12 elektriline impulss kontrollitud | Õppejõult | Olemas, Sergei kinnitus 06.12.2026 |
| Kaitsediood | Klapi mähisega rööbiti; katood (triibuga ots) +24 V poole. Täpne diooditüüp kinnitamata. | Vahendite loendis | Olemas, Sergei jootis ise; fotol nähtav |
| 2 × 4 mm Y-kiirliitmik | Napi haru ja anduri ühendus | Õppejõult | Kinnitamata |
| Anycubic Standard Resin | 405 nm kõvenev vaigumaterjal, umbes 200–230 mPa·s ülesande järgi | Õppejõult | Kinnitamata |
| Metcal 910-B 10 cc mustad süstlad | Doseerimine; täitmine õppejõu poolt | Õppejõult | Kinnitamata |
| Otsikud kolmes suuruses ja korgid | Tilga suuruse katse; kinnise otsiku juhtum | Õppejõult | Kinnitamata |
| 405 nm LED + sobiv draiver | Kõvendamine, riistvarataimeriga ohutu väljalülitus | Meeskonnalt/ühine tellimus | Täpne tootekood kinnitamata |
| LM358N, takistid, kondensaatorid | Komparaator ja Schmitti hüsterees; kontrollida tegelikku kiibi varianti ja vaba kanalit | Riiulilt | Kinnitamata |
| AtomS3R, MPX5700AP ja Lab 2 LM358P op-amp | Rõhu mõõtmine ja juhtimine | Varasematest labidest | Kasutatud varem; Lab 3 seadistus kinnitamata |
| Ostsilloskoop, multimeeter, nihik | Relee, viivituse, ADC ja mõõtkava kontroll | Riiulilt | Kinnitamata |
| MG400 pump/kast, voolik, statiivid | Suruõhk, vaakum ja doseerimise katsed | Varasematest labidest | Kasutatud varem; Lab 3 seadistus kinnitamata |
| XIAO ESP32S3 Sense kaamera | Tilkade mõõtmise fotod | 3D printimine L2 | Kaamera kalibreering kinnitamata |
| Hele PLA, vahetükid, ekraanimudelid | Tilgaplaat ja mõõdetav klaasi asend | 3D printimine L3 | Pole GitHubis kinnitatud |
| UV kaitseprillid 405 nm jaoks, nitriilkindad, isopropanool | Ohutu kõvendamine ja vaigu käsitlemine | Õppejõult | Kinnitamata |
| Nõelventiil (vajadusel) | Napi haru õhukulu piiramine, kui avatud napp takistab rõhu tekkimist | Tingimuslik | Vajadus mõõtmata |

**Enne ühendamist kontrolli:** päris solenoidklapi toitespetsifikatsioon, relee kontaktide DC induktiivkoormus, kaitsedioodi sobivus, GPIO lubatud pinge 3,3 V, LED draiveri ühendus ja ühenduste vooluta asend. Ära asenda neid mõõdetud väärtustega oletusi.

Ühine tellimistabel: https://moodle.ut.ee/mod/url/view.php?id=1535601

**20.12.2026 täpsustus:** Crouzet mähise klemmidel mõõdeti 23,98 V käsu `PULSE 1000` ajal. V5 PLA klapikinnitus ja kolm kinnituspolti, voolikud ning hambaorgid on prototüübis kasutatud; silikoontihendus veel puudu. Tihendusmaterjali täpne toode, vooluta klapiasend ja rõhukindlus kinnitamata. [Vahekatse](solenoid-progress-2026-12-20.md) ja [3D prototüüp](../../../3d-printing/lab3/README.md).
