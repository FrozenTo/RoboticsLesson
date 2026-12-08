# Kaamerakinnitused — teadaolevad versioonid

Õppejõu sliceri kontroll: v2 2 h 28 min → v3 3 h 51 min, vahe 83 min (+56,1% hinnangulisest ajast), massi kasv +10 g (sliceri hinnang, mitte kaalumine). Failid [models](../models/) ja [mudeliregister](models.md). Tugevuse/vibratsiooni mõõtmine pole säilinud, seega suurem mass ei tõesta stabiilsuse paranemist. Täpne geomeetriline erinevus tuleb Fusionis vaadata; direct mudelil pole parameetrilist ajalugu.

Õppejõu märkus: socketClearance=0,2 mm **läbimõõdule** = 0,1 mm/külg, sama mis L1 kinnisulanud kuubis. 0,2 mm/külg = 0,4 mm läbimõõdule on ainult kavandatud alguspunkt; toru geomeetria, materjal, kinnitus ja tegelik tolerants võivad erineda. Enne uut printi mõõta toru ja pesa; mudelit ei muudetud. XIAO füüsiline kinnitus on meeskonna 05.12 kinnituse järgi valmis; toitevalik ja mõõtetulemused vt 08.12 sissekanded. [BOM](bom.md).

| Puuduv näit | Miks | Mida näitaks | Mida teame |
| --- | --- | --- | --- |
| Tööriista kaal enne/pärast kaamerat | lisatav kaamerakomplekt 10,62 g; algne ja paigaldatud kogumass mõõtmata | 500 g kogukoormuse varu | lisatav mass 2,124% kogupiirist; tegelik varu teadmata |
| Lauakaamera kõrgus ja värin | kõrgus u 500 mm; 1920 × 1080 video, 100% kiiruse seadistus, maksimaalne pildinihe 0,626 px | täielik vaateväli ja stabiilsus | torni v2/v3 sliceri ajad; USB seaded tarkvaras 1280×720, 15 fps (taotlus, mitte mõõdetud) |
| XIAO nurk, kõrgus, korduvus, toide | paigaldusfoto tehtud, üles laaditud; nurga/kõrguse/korduvuse mõõtmised puuduvad | vaba iminapp, ohutu liikumine, terav pilt | füüsiline kinnitus meeskonna järgi valmis; kaamerakood ja STL olemas, eraldi F3D saadud |
| Fotod | prinditud detaili ja robotil kinnituse fotod repos | tegelik paigaldus ja läbivus | mudelifailid olemas; ei asenda fotot |

[Saadud kaamerakinnituste Fusioni arhiivid ja kontrollsummad](../../received_models_2026-12-05.md). Uut kinnitust ei projekteerita üksnes varasema dokumentatsioonipuuduse tõttu.


**08.12.2026 — kaamerakomplekti kaal:** operaatori kaalutud XIAO kaamerakomplekt 10,62 g (2,124% 500 g kogukoormuse piirist). Kaaluti lisatav komplekt eraldi, mitte kogu tööriista enne ja pärast. Algse tööriista massi, paigaldatud kogumassi ja koormusvaru ei mõõdetud; komplekti täpset osade loetelu ega kaalu mõõtemääramatust ei logitud. Varasem 15–25 g hinnang hõlmas ka kaablit; võrreldavus pole kinnitatud.


**08.12.2026 — lauakaamera kõrgus:** Logitech C920 objektiivi keskpunkt on ruudustiku pinnast ligikaudu 50 cm (500 mm) kõrgusel. Operaatori ligikaudne mõõtmine; piisavalt pikka joonlauda ei olnud, täpsem mõõtemääramatus teadmata. Kogu ruudustiku nähtavus, roboti maksimaalne kõrgus, vibratsioon ja eemaldamise-järgse paigutuse korduvus vajavad eraldi kontrolli.


**08.12.2026 — lauakaamera stabiilsuskatse 100% kiiruse seadistusega.** Aku paigaldamise etapp jäeti ohutuse tõttu välja. Operaator vähendas autofookuse mõju. Video `WIN_20261208_15_21_36_Pro.mp4`: 1920 × 1080, 927 kaadrit, u 31,55 s. OpenCV halltoonides normaliseeritud mallisobitus (TM_CCOEFF_NORMED), esimese kaadri mall, ±24 px otsinguaken, paraboolne subpiksliline tipu hinnang; nihe esimese u 3 s mediaanasendi suhtes. Protsentiilid hõlmavad ka liikumistevahelisi pause; kõik kaadrid ületasid korrelatsiooni läve 0,75.

| Staatiline piirkond (x,y,w,h px) | Mediaan (px) | P95 (px) | Maksimum (px) |
| --- | ---: | ---: | ---: |
| Ülemine vasak ruudustik (370,55,180,180) | 0,119 | 0,287 | 0,626 |
| Alumine vasak ruudustik (340,500,180,220) | 0,090 | 0,248 | 0,514 |
| Lauaserv (605,765,140,75) | 0,085 | 0,289 | 0,516 |

**Tulemus:** kõigi kolme piirkonna maksimaalne pildinihe jäi alla ühe piksli; suurim 0,626 px. Pilt oli katse ajal stabiilne. Mõõdeti pildinihet, mitte eraldi mehaanilist vibratsiooni; tegelikku TCP kiirust ei logitud.

Video analüüsiti algfailist. [Katsevideo](videos/webcam_stability_100percent_2026-12-08.mp4) on repos (tihendatud 1080p koopia).


**08.12.2026 — fototõendid:** operaator edastas kümme pilti, sh XIAO ja C920 kaameravaated, kinnitused, tööjaam, hoidikud ja kalibreerimishoidik. C920 tegelik 1280 × 720 ekraanipilt asendab varem ettevalmistatud videokaadri. Failid on üles laaditud kausta `3d-printing/lab2/docs/images/`; kõik kümme fotot on repos. Täpne loend kaamera dokumentatsioonis.

| Failinimi | Sisu |
| --- | --- |
| [xiao_snapshot_2026-12-08.webp](images/xiao_snapshot_2026-12-08.webp) | XIAO kaamera vaade töökohale (iminapp ja ruudustik) |
| [xiao_mount_side_2026-12-08.webp](images/xiao_mount_side_2026-12-08.webp) | XIAO kinnitus tööriista küljel |
| [logitech_mount_side_2026-12-08.webp](images/logitech_mount_side_2026-12-08.webp) | Logitech C920 post ja ülemine kinnitus, külgvaade |
| [logitech_mount_front_2026-12-08.webp](images/logitech_mount_front_2026-12-08.webp) | Logitech C920 posti alus ja paigutus, eestvaade |
| [mg400_setup_2026-12-08.webp](images/mg400_setup_2026-12-08.webp) | MG400 tööjaam, neljaosaline ruudustik, hoidikud ja hädaseiskamisnupp |
| [logitech_snapshot_2026-12-08.webp](images/logitech_snapshot_2026-12-08.webp) | C920 tegelik ekraanipilt (1280 × 720), ruudustiku välispiir kaadris, robot varjab osa ruute ja ei ole tervikuna näha |
| [holders_angle_2026-12-08.webp](images/holders_angle_2026-12-08.webp) | Täiskomplekti, Atomi ja klaasi hoidikud koos detailidega, kaldvaade |
| [holders_top_2026-12-08.webp](images/holders_top_2026-12-08.webp) | Samad hoidikud pealtvaates, joonlaud kõrval |
| [calibration_holder_top_2026-12-08.webp](images/calibration_holder_top_2026-12-08.webp) | Kalibreerimishoidik pealtvaates |
| [calibration_holder_side_2026-12-08.webp](images/calibration_holder_side_2026-12-08.webp) | Kalibreerimishoidik kaldkülgvaates |


**08.12.2026 — XIAO kaamera toide:** valiti USB-C–USB-C kaabel tööjaama monitori USB-C pesast. Lahendus on lihtne, sest kõigi labori monitoride juures oli USB-C–USB-C kaabel juba olemas ning eraldi kaablit ei olnud vaja otsida. Aku lisaks käe otsa massi ja vajaks laadimist; roboti tööriistapordist toitmine eeldaks pinge ja ühenduse sobivuse kontrolli ning vajadusel pingemuundurit. Need on alternatiivide tehnilised puudused, mitte eraldi tehtud võrdluskatsed. Kaamera töötab valitud toitega; kaabli kinnituse, tõmbetõkke, lõtku ja kogu liikumisulatuse kontrolli ei ole eraldi kinnitatud.
