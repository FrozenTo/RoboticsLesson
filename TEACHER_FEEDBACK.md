# Failed Cube — õppejõu tagasiside järelkontroll (L1/L2)
  
**05.12.2026.** Alus: õppejõu „Kiired parandused, Labor 1 ja 2“, 04.12, tag `1a37c0a`. Allpool parandused ja piirangud; see ei ole uue riistvaratesti protokoll ega maksimaalse hinde lubadus. Säilitatud meeskonna tegelikud andmed; AI/arvutused on eristatud mõõtmistest. Hilisemad tiimikirjed (klaas, kalibreerimine, 10/10 tõstmist) on arvesse võetud.

## 12 vastuolu

| Õppejõu märkus | Seis ja tõend |
| --- | --- |
| 3D L2 24 vs 30,6 mm | 24 mm oli eeldus. Tegelikud klaasid 29,67×29,67 ja 29,58×29,67 mm, paksus 1,55 mm; töömõõt 29,7, CAD 30,6, prinditud pesa ~30,4 mm ja sobib; arvutuslik külglõtk ~0,35 mm. [Layout](3d-printing/lab2/docs/layout.md). |
| B-2 / config, rida 1 X | Vana plaan vs rakendus eristatud; X 401,19125 vs 391,5 mm. Uus 4 punkti kalibreerimine: jääk 0,58 mm, samm 42,19 × 41,69 mm, klaasi töö-Z −151,1 mm; 10/10 I3/J3. Kohalikku config'i ei kirjutatud üle; tegelik export ja sõltumatu kontroll lahti. [Võrdlus](3d-printing/lab2/docs/grid_reconciliation.md). |
| 0,1 mm/külg sulab, toru 0,2 mm läbimõõdule | Sama külglõtk; risk selgitatud. Muudatus ja prooviprint kinnitamata. [Kaamera](3d-printing/lab2/docs/camera_holder.md). |
| Pastakahoidja v2/v3 nimi | CAD ja 3MF nimetatud v3-ks; v2 STL alles, sisu ei muudetud. [Mudelite inventuur](3d-printing/lab1/docs/models.md). |
| 315−96 ja 29−96 | 219 ja −67 kPa; [L1 README](Data-Aq/lab1/README.md). |
| 100 Hz vs 1,35 Hz | Säilinud logi umbes 1,351 Hz; 100 Hz programm eraldi, päris nõutud logi puudub. [Arhiivianalüüs](Data-Aq/lab1/notebooks/legacy_review.ipynb). |
| Op-amp 1,37 vs ~1,34 | Rth ~8,45 kΩ; lähtekood 37/(100+8,5), gain 1,341014. 2,208 V puhul arvutus ~2,802 V, mõõdetud 2,800 V eri ajal. [Võimendus](Data-Aq/lab2/docs/gain_review_2026-12-05.md). |
| 3,124 V ja küllastus | Ei tõenda küllastumist; ADC ohutusvaru ja sihtvahemiku valik selgitatud. [Võimendus](Data-Aq/lab2/docs/gain_review_2026-12-05.md). |
| CH1 0,00 V | Vasturääkiv näit jäetud kontrollimata; võimalik mõõte-/kanaliseadistus, mitte kinnitatud nullpinge. [Lab2 aruanne](Data-Aq/lab2/docs/Lab2_aruande.md). |
| USB vs WiFi ja .1/.50 | Tegelik USB 115200 baud, .50 jaama plaan, robot .6. [Kanal](Nutilahendused/lab1/docs/letter_channel.md), [draw.io](Nutilahendused/lab1/First%20diagram.drawio). |
| Täht/pilt tagastas alusetu done | Tähe/preset liikumine ja dry-run keeldub kuni kohapealne valideerimine; pildi dekodeerimise tagastus kontrollitud lähtekoodis; TTL, retry, busy ja auth täiendatud. Kood paigaldamata/riistvaral testimata. [API](Nutilahendused/lab2/docs/server_api.md). |
| Droplet port 22 vs HTTPS/DNS | 14.11 ainult 22; L2 04.12 22/80/443, DNS A 174.138.3.104, reserved IP eraldi. [Seadistus](Nutilahendused/lab2/docs/droplet_setup.md). |

## Kuue labori ülevaade

| Labor | Parandatud / dokumenteeritud | Veel mõõtmata või puudu (põhjus, eesmärk ja asendusinfo viidatud failides) |
| --- | --- | --- |
| 3D L1 | [README](3d-printing/lab1/README.md), [mudelid](3d-printing/lab1/docs/models.md), [painduv detail](3d-printing/lab1/PAINDLIKT.md), [pastakahoidik](3d-printing/lab1/docs/pen_holder.md), [BOM](3d-printing/lab1/docs/bom.md). V3 failinimed, 0 mm STL ja 0,1 mm selgitus; K/M tegelik joonistamine. | 0,2/0,3 mm kuubi konkreetne failiseos (katse meeskonna järgi tehtud), 1,5 mm tala elastne/plastne paine ja murd, hoidiku Z-järeleandmine, fotod; v2 CAD/3MF ei leitud. |
| 3D L2 | [README](3d-printing/lab2/Readme.md), [inventuur](3d-printing/lab2/docs/models.md), [layout](3d-printing/lab2/docs/layout.md), [kalibreerimine](3d-printing/lab2/docs/grid_reconciliation.md), [refit](3d-printing/lab2/docs/refit_test.md), [kaamera](3d-printing/lab2/docs/camera_holder.md), [BOM](3d-printing/lab2/docs/bom.md). Kuus F3Z disaini, direct mudelid, v2/v3 printide võrdlus, C920 bgcode taastatud ajaloost, tegelikud nihikumõõdud ja sobivus; 06.12 refit 20/20 (10 × 2). | 5 × 4 asemel 10 × 2 protokolli sobivus õppejõuga kinnitada, sõltumatu kauge ruudu viga ja pinna Z, kohaliku config export, 1×1 f3d, puuduva STL/3MF eksport, tööjaam/väljund/praak, XIAO kinnitusfoto ja täpne failiseos (füüsiline kinnitus meeskonna järgi valmis), kaamera lõtk, kaal, kõrgus, värin ja fotod. |
| Andmehõive L1 | [README](Data-Aq/lab1/README.md), [sensor_choice](Data-Aq/lab1/docs/sensor_choice.md), [pump](Data-Aq/lab1/docs/pump_control.md), [Notebook](Data-Aq/lab1/notebooks/legacy_review.ipynb), [BOM](Data-Aq/lab1/docs/bom.md). Rõhuarvutus, 5,06 vs 5,01 V ja tegelik logisagedus selgitatud; arhiivi statistika käivitatud, 10/10 klaasikatse link. | 100 Hz 10 s pärislogi, multimeeter vs ADC kolmes punktis, pump sees/väljas LSB/FFT, targa kasti 5 numbrit, käivitus-/seisuajad ja USB watchdog. |
| Andmehõive L2 | [README](Data-Aq/lab2/README.md), [gain](Data-Aq/lab2/docs/gain_review_2026-12-05.md), [Notebook](Data-Aq/lab2/notebooks/pressure_analysis.ipynb), [pump](Data-Aq/lab2/docs/pump_control.md), [BOM](Data-Aq/lab2/docs/bom.md). Kolm väljundit ja arvutused; erineva aja sisendid selgelt märgitud. | Samaaegsed sisend/väljund paarid, 30+30 100 Hz, SNR ja FFT, pooliku haarde aeg; gain'i uue püsivara füüsiline kontroll. |
| Nutikad L1 | [README](Nutilahendused/lab1/README.md), [kanal](Nutilahendused/lab1/docs/letter_channel.md), [tähed](Nutilahendused/lab1/docs/letters.md), [Atomi leht](Nutilahendused/lab1/docs/atom_page.md), [pick](Nutilahendused/lab1/docs/pick_test.csv), [latentsus](Nutilahendused/lab1/docs/latency.md), [BOM](Nutilahendused/lab1/docs/bom.md). USB skeem, K/M, 10/10, .50. | Captive portal ja pildikatse L1-s, 30 ajatemplit, kolmanda tähe füüsiline tõend ja mõõdetud suurus, 20% kiirus logimata. |
| Nutikad L2 | [README](Nutilahendused/lab2/README.md), [API](Nutilahendused/lab2/docs/server_api.md), [Atomi leht](Nutilahendused/lab2/docs/atom_page.md), [droplet](Nutilahendused/lab2/docs/droplet_setup.md), [ohutus](Nutilahendused/lab2/docs/safety_agreement.md), [kaamerad ja latentsus](Nutilahendused/lab2/docs/latency_and_cameras.md), [BOM](Nutilahendused/lab2/docs/bom.md). Vanas kuivtestis oli done, uues lähtekoodis mitte. Salvestatud Full/Full sequence ei ole kinnitatud kaugpresets; vaikimisi keeldumine. | Koodi build/flash/deploy, offline testide käivitamine (Flask puudus), päris remote tähe/preset integratsioon, 30+30 latentsus, kaamera FPS/viide/ribalaius, 3 katkestust, Atom unplug, dropleti taastamise tegelik aeg. |

## Päevik, repo ja esitamine

- [3D](3d-printing/development-log.md), [Andmehõive L1](Data-Aq/development-log.md), [Andmehõive L2](Data-Aq/lab2/docs/development-log.md), [Nutilahendused](Nutilahendused/development-log.md): ajaloolised kirjed ja 05.12 parandused, sh teadaolevad piirangud.
- README-d, checklistid ja BOM-id täiendatud; tõendamata füüsilisi katseid ei märgita valmis. [TODO](TODO.md) jääb tööde nimekirjaks. Vana postoffice haru ei ole kasutuses; aktiivne server on `Nutilahendused/lab2/server/server.py`.
- Koodi ja arvutuste täiendamine ei asenda riistvaratesti. TODO järgi viidi kuus L1/L2 tagi varasemale kontrollitud commitile; pärast uusi muudatusi kontrollida tagid uuesti ning anda õppejõule teada. Tagide tegelikke sihtviiteid selles järelkontrollis ei kinnitatud. L3 ülesandeid ei muudetud.


## Järgmiste mõõtmiste ettevalmistus

[LAB12_MEASUREMENTS.md](LAB12_MEASUREMENTS.md) koondab kuue labori mõõteplaani, tühjad andmemallid ning eristab 20 klaasi refit-katset, 42 mm nihutamiskatset, 100 Hz toor-/võimendatud signaali ja eraldi 5 Hz resolutsioonikatset. L2 mobiilse andmeside ekraanipilt on TODO järgi lisatud; uue lähtekoodi paigaldust ja live-liikumist ei kinnitata selle põhjal. Nelja punkti [mõõtearhiiv](3d-printing/lab2/docs/grid_calibration_2026-12-05.json) ei asenda NK-009 config'i.

### 05.12 lisatäpsustus
Kuubikatse ja XIAO kinnitus on Sergei kinnitusel tehtud. Varasemad 0,2 ja 0,3 mm tähelepanekud on päevikus; uued arhiivid ei tõenda ise lõtku mõõtmist. [Kuus saadud Fusioni mudelit, sihtteed ja SHA-d](3d-printing/received_models_2026-12-05.md). Uut printi/kinnitust ei nõuta ainult vananenud dokumentatsiooni põhjal; binaarfailide lisamine Git'i ja puuduvad mõõtetõendid jäävad eraldi.


06.12.2026: kahe olemasoleva klaasiga tehti kümme ringi, kõik 20 tsüklit edukad. [Tulemused ja kiiruse/restarti märkused](3d-printing/lab2/docs/refit_test.md). Algset 5 × 4 protokolli ei esitata täidetuna; sõltumatu XY/Z ja 42 mm nihutus jäävad lahti.


06.12.2026 — lisaks edukas ühe ruudu nihutus I2 → I3 (H2/E2 samad), [katsetabel](3d-printing/lab2/docs/moved_holder_test.csv). Funktsionaalne test tehtud, mõõdetud XY viga ja pinna Z puuduvad.


06.12.2026 — sõltumatu E3 XY kontroll: 1,51 mm, üle 1 mm sihi. [CSV](3d-printing/lab2/docs/grid_verification.csv). E3 on sisemine ruut; telgede ja kaugema ruudu kontroll ning pinna Z jäävad lahti. Suunavad lehtrid aitavad funktsionaalset joondamist, ei tõenda väiksemat XY viga.


08.12.2026: lõplik nelja plaadi / 8 referentsi kalibreerimine, 5 sõltumatut kontrollpunkti; 4/5 ≤ 1 mm, keskmine 0,443 mm, H1 1,239 mm. [Referentsid ja mõõtmised](3d-printing/lab2/docs/grid_reconciliation.md). Pinna Z kontaktreferents −156,86 mm mõõdetud; õpetaja ruudunimede vastavus ja kogu ruudustiku 1 mm täpsus veel kinnitamata.


08.12.2026 — lisatav XIAO kaamerakomplekt kaaluti: 10,62 g. Enne/pärast kogu tööriista massi ei mõõdetud, seega 500 g piiri järgimine pole selle katsega tõendatud. [Kaamera mõõtmised](3d-printing/lab2/docs/camera_holder.md).


**08.12.2026 — lauakaamera kõrgus:** Logitech C920 objektiivi keskpunkt on ruudustiku pinnast ligikaudu 50 cm (500 mm) kõrgusel. Operaatori ligikaudne mõõtmine; piisavalt pikka joonlauda ei olnud, täpsem mõõtemääramatus teadmata. Kogu ruudustiku nähtavus, roboti maksimaalne kõrgus, vibratsioon ja eemaldamise-järgse paigutuse korduvus vajavad eraldi kontrolli.


08.12.2026 — lauakaamera videoanalüüs: 948 kaadrit, 1920 × 1080, maksimaalne pildinihe 5,803 px. Täiskiirus ja autofookuse olek kinnitamata; mehaanilist ja optilist mõju eraldi ei hinnatud. Täpsemad piirkonnad ja meetod kaamera dokumentatsioonis.


08.12.2026 — lauakaamera korduskatse 100% kiiruse seadistusega (aku paigaldamise etapp ohutuse tõttu välja jäetud): 927 kaadrit, maksimaalne pildinihe 0,626 px. Esimene katse 42%, maksimum 5,803 px. Mõlemad videod 1920 × 1080; autofookuse olek ja tegelik TCP kiirus kinnitamata. Erinev liikumisjada ei võimalda omistada erinevust üksnes kiirusele. Täpsemad andmed kaamera dokumentatsioonis.
