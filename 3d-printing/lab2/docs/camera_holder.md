# Kaamerakinnitused — teadaolevad versioonid

Õppejõu sliceri kontroll: v2 2 h 28 min → v3 3 h 51 min, vahe 83 min (+56,1% hinnangulisest ajast), massi kasv +10 g (sliceri hinnang, mitte kaalumine). Failid [models](../models/) ja [mudeliregister](models.md). Tugevuse/vibratsiooni mõõtmine pole säilinud, seega suurem mass ei tõesta stabiilsuse paranemist. Täpne geomeetriline erinevus tuleb Fusionis vaadata; direct mudelil pole parameetrilist ajalugu.

Õppejõu märkus: socketClearance=0,2 mm **läbimõõdule** = 0,1 mm/külg, sama mis L1 kinnisulanud kuubis. 0,2 mm/külg = 0,4 mm läbimõõdule on ainult kavandatud alguspunkt; toru geomeetria, materjal, kinnitus ja tegelik tolerants võivad erineda. Enne uut printi mõõta toru ja pesa; mudelit ei muudetud. XIAO füüsiline kinnitus on meeskonna 05.12 kinnituse järgi valmis; tegelik toitevalik ja mõõtetulemused pole kirjas. [BOM](bom.md).

| Puuduv näit | Miks | Mida näitaks | Mida teame |
| --- | --- | --- | --- |
| Tööriista kaal enne/pärast kaamerat | lisatav kaamerakomplekt 10,62 g; algne ja paigaldatud kogumass mõõtmata | 500 g kogukoormuse varu | lisatav mass 2,124% kogupiirist; tegelik varu teadmata |
| Lauakaamera kõrgus ja värin | kõrgus u 500 mm; 1920 × 1080 video, maksimaalne pildinihe 5,803 px; kiirus kinnitamata | täielik vaateväli ja stabiilsus | torni v2/v3 sliceri ajad; USB seaded tarkvaras 1280×720, 15 fps (taotlus, mitte mõõdetud) |
| XIAO nurk, kõrgus, korduvus, toide | mõõtetulemused ja paigaldusfoto puuduvad | vaba iminapp, ohutu liikumine, terav pilt | füüsiline kinnitus meeskonna järgi valmis; kaamerakood ja STL olemas, eraldi F3D saadud |
| Fotod | prinditud detaili/robotil kinnituse fotod puuduvad repos | tegelik paigaldus ja läbivus | mudelifailid olemas; ei asenda fotot |

[Saadud kaamerakinnituste Fusioni arhiivid ja kontrollsummad](../../received_models_2026-12-05.md). Uut kinnitust ei projekteerita üksnes varasema dokumentatsioonipuuduse tõttu.


**08.12.2026 — kaamerakomplekti kaal:** operaatori kaalutud XIAO kaamerakomplekt 10,62 g (2,124% 500 g kogukoormuse piirist). Kaaluti lisatav komplekt eraldi, mitte kogu tööriista enne ja pärast. Algse tööriista massi, paigaldatud kogumassi ja koormusvaru ei mõõdetud; komplekti täpset osade loetelu ega kaalu mõõtemääramatust ei logitud. Varasem 15–25 g hinnang hõlmas ka kaablit; võrreldavus pole kinnitatud.


**08.12.2026 — lauakaamera kõrgus:** Logitech C920 objektiivi keskpunkt on ruudustiku pinnast ligikaudu 50 cm (500 mm) kõrgusel. Operaatori ligikaudne mõõtmine; piisavalt pikka joonlauda ei olnud, täpsem mõõtemääramatus teadmata. Kogu ruudustiku nähtavus, roboti maksimaalne kõrgus, vibratsioon ja eemaldamise-järgse paigutuse korduvus vajavad eraldi kontrolli.


**08.12.2026 — lauakaamera pildi stabiilsus:** video `WIN_20261208_15_12_35_Pro.mp4`, 1920 × 1080, 32,69 s, 948 kaadrit (keskmiselt u 29 kaadrit/s). OpenCV halltoonides normaliseeritud mallisobitus (TM_CCOEFF_NORMED), esimese kaadri mall, ±24 px otsinguaken, paraboolne subpiksliline tipu hinnang; nihe esimese u 3 s mediaanasendi suhtes. Tabeli protsentiilid pärast esimest 3 s hõlmavad ka liikumistevahelisi pause.

| Staatiline piirkond (x,y,w,h px) | Mediaan (px) | P95 (px) | Maksimum (px) | Min korrelatsioon |
| --- | ---: | ---: | ---: | ---: |
| Ülemine vasak ruudustik (370,55,180,180) | 0,203 | 1,965 | 5,803 | 0,925 |
| Alumine vasak ruudustik (340,500,180,220) | 0,135 | 1,623 | 4,717 | 0,949 |
| Lauaserv (605,765,140,75) | 0,112 | 0,908 | 2,264 | 0,961 |

Suurim pildinihe u 28,7 s juures (kaadrinumbri ja keskmise kaadrisageduse põhjal), üldiselt väike. Operaatori hinnangul võib Windowsi kaamerarakenduse autofookus mõjutada pilti; mehaanilist vibratsiooni ja optilisi efekte ei eristatud. MG400 rakenduse autofookuse olek ega katse liikumiskiirus pole kinnitatud; seega täiskiiruse nõuet ei loeta tõendatuks. Video analüüsiti algfailist; videofaili GitHubi ei lisatud. Mõõdetud pildinihe ei ole eraldi kalibreeritud füüsiline vibratsioon millimeetrites.
