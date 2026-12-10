# Failed Cube — õppejõu tagasiside järelkontroll (L1/L2)
  
**10.12.2026.** Alus: õppejõu „Kiired parandused, Labor 1 ja 2“, 04.12, tag `1a37c0a`. Allpool parandused ja piirangud; see ei ole uue riistvaratesti protokoll ega maksimaalse hinde lubadus. Säilitatud meeskonna tegelikud andmed; AI/arvutused on eristatud mõõtmistest. Hilisemad tiimikirjed (klaas, kalibreerimine, 10/10 tõstmist) on arvesse võetud.

## 12 vastuolu

| Õppejõu märkus | Seis ja tõend |
| --- | --- |
| 3D L2 24 vs 30,6 mm | 24 mm oli eeldus. Tegelikud klaasid 29,67×29,67 ja 29,58×29,67 mm, paksus 1,55 mm; töömõõt 29,7, CAD 30,6, prinditud pesa ~30,4 mm ja sobib; arvutuslik külglõtk ~0,35 mm. [Layout](3d-printing/lab2/docs/layout.md). |
| B-2 / config, rida 1 X | Vana plaan vs rakendus eristatud; X 401,19125 vs 391,5 mm. Lõplik 8 referentsi kalibreerimine: 4/5 kontrolli 1 mm piires, keskmine 0,443 mm; H1 1,239 mm. Pinna Z −156,86 mm. [v20 config](MG400%20python%20apps/mg400_grid_website_v20/config.json) sisaldab samu referentse. [Võrdlus](3d-printing/lab2/docs/grid_reconciliation.md). |
| 0,1 mm/külg sulab, toru 0,2 mm läbimõõdule | Sama külglõtk; risk selgitatud. Muudatus ja prooviprint kinnitamata. [Kaamera](3d-printing/lab2/docs/camera_holder.md). |
| Pastakahoidja v2/v3 nimi | CAD ja 3MF nimetatud v3-ks; v2 STL alles, sisu ei muudetud. [Mudelite inventuur](3d-printing/lab1/docs/models.md). |
| 315−96 ja 29−96 | 219 ja −67 kPa; [L1 README](Data-Aq/lab1/README.md). |
| 100 Hz vs 1,35 Hz | Säilinud logi umbes 1,351 Hz; 05.12 hilisemas seansis saadi päris 100 Hz andmed, 18 007 rida; [mõõteprotokoll](Data-Aq/lab3/docs/session_2026-12-05.md). [Arhiivianalüüs](Data-Aq/lab1/notebooks/legacy_review.ipynb). |
| Op-amp 1,37 vs ~1,34 | Rth ~8,45 kΩ; lähtekood 37/(100+8,5), gain 1,341014. 2,208 V puhul arvutus ~2,802 V, mõõdetud 2,800 V eri ajal. 05.12 kahekanalilise mõõtmise ulatuste suhe u 1,362. [Võimendus](Data-Aq/lab2/docs/gain_review_2026-12-05.md). |
| 3,124 V ja küllastus | Ei tõenda küllastumist; ADC ohutusvaru ja sihtvahemiku valik selgitatud. [Võimendus](Data-Aq/lab2/docs/gain_review_2026-12-05.md). |
| CH1 0,00 V | Vasturääkivat näitu ei kasutata. 05.12 korrati kahekanalilisi mõõtmisi kolmes rõhuolukorras; [protokoll](Data-Aq/lab3/docs/session_2026-12-05.md). [Lab2 aruanne](Data-Aq/lab2/docs/Lab2_aruande.md). |
| USB vs WiFi ja .1/.50 | Tegelik USB 115200 baud, .50 jaama plaan, robot .6. [Kanal](Nutilahendused/lab1/docs/letter_channel.md), [draw.io](Nutilahendused/lab1/First%20diagram.drawio). |
| Täht/pilt tagastas alusetu done | Tähe/preset liikumine ja dry-run keeldub kuni kohapealne valideerimine; pildi dekodeerimise tagastus kontrollitud lähtekoodis; TTL, retry, busy ja auth täiendatud. Kohalikud salvestatud jadad on v20 varukoopias; sild keeldub praegu valideerimata kaugliikumisest. [API](Nutilahendused/lab2/docs/server_api.md). |
| Droplet port 22 vs HTTPS/DNS | 14.11 ainult 22; L2 04.12 22/80/443, DNS A 174.138.3.104, reserved IP eraldi. [Seadistus](Nutilahendused/lab2/docs/droplet_setup.md). |

## Kuue labori ülevaade

| Labor | Tulemused ja tõendid |
| --- | --- |
| 3D L1 | [README](3d-printing/lab1/README.md), [mudelid](3d-printing/lab1/docs/models.md), [painduv detail](3d-printing/lab1/PAINDLIKT.md), [pastakahoidik](3d-printing/lab1/docs/pen_holder.md). Kuubikatse, v3 failinimed, 1,5 mm tala, K/M joonistamine ja 10.12 paigaldusfoto. |
| 3D L2 | [README](3d-printing/lab2/Readme.md), [paigutus](3d-printing/lab2/docs/layout.md), [kalibreerimine](3d-printing/lab2/docs/grid_reconciliation.md), [refit](3d-printing/lab2/docs/refit_test.md), [kaamerad](3d-printing/lab2/docs/camera_holder.md). 20/20 (10 × 2), hoidiku nihutus, lõplik 8 punkti, pinna Z, 10,62 g kaamerakomplekt, u 50 cm kõrgus, 0,626 px stabiilsuskatse ja fotod. |
| Andmehõive L1 | [README](Data-Aq/lab1/README.md), [anduri valik](Data-Aq/lab1/docs/sensor_choice.md), [pump](Data-Aq/lab1/docs/pump_control.md), [arhiivianalüüs](Data-Aq/lab1/docs/legacy_analysis.md). Ajalooline logi 1,35 Hz; uus 100 Hz toorsignaali seeria on 05.12 protokollis. |
| Andmehõive L2 | [README](Data-Aq/lab2/README.md), [võimendus](Data-Aq/lab2/docs/gain_review_2026-12-05.md), [05.12 mõõtmised](Data-Aq/lab3/docs/session_2026-12-05.md). 18 007 lugemit; 6002 kehtiva rõhureferentsiga. Piloot-SNR ja spekter pingeühikutes, mitte lõplik kalibreeritud paariskatse. |
| Nutilahendused L1 | [README](Nutilahendused/lab1/README.md), [kanal](Nutilahendused/lab1/docs/letter_channel.md), [tähed](Nutilahendused/lab1/docs/letters.md), [pick](Nutilahendused/lab1/docs/pick_test.csv). USB, K/M, 10/10. [23.11 latentsus](Nutilahendused/lab1/docs/latency.md): 30 täielikku katset, keskmine 22,682 ms ja max 41,732 ms. |
| Nutilahendused L2 | [README](Nutilahendused/lab2/README.md), [API](Nutilahendused/lab2/docs/server_api.md), [droplet](Nutilahendused/lab2/docs/droplet_setup.md), [kaamerad](Nutilahendused/lab2/docs/latency_and_cameras.md). HTTPS, pildikuvamine, mobiilne ligipääs, Atomi vaikuse tuvastus, kaks kaamerat. Kohalik ja kaugkäskude täitmine on eraldi. |

## Taastatud lähtekood ja pilootkatsed — 10.12.2026

23.11 [latentsuse lähtekood ja juhend](MG400%20python%20apps/Atom_MG400_Latency_Kit/README.md) on taastatud: püsivara on eraldi arhiivifailis ning rakendus olemasoleva kirjutaja kõrval. Aktiivset püsivara ega olemasolevat robotikoodi ei asendatud.

Andmehõive L1 [taastatud pumbakatsetes](Data-Aq/lab1/docs/pump_test_2026-11-23.md) on kaks tarkvaraliselt kinnitatud imemise väljalülitamise sündmust; CSV sündmuste vahed on 2,219 s ja 0,922 s. Need on esialgsed tõendid, mitte kalibreeritud rõhupiiri või füüsilise seiskumisaja mõõtmised. [Pumba ülejäänud nõuded](Data-Aq/lab1/docs/pump_control.md) — tehase võrdlus, mõõdetud hüsterees, töötsükkel, USB eemaldamine ja automaatne puhumine — jäävad lahti. Taastepaketi kontrollsummad kontrolliti; uusi riistvarakatseid ei tehtud.

## Esitamine

Iga labori README, päevik ja mõõtefailid sisaldavad mõõtmiste üksikasju ning vajaduse korral mõõtmata arvude põhjendusi. [TODO](TODO.md) on meeskonna tööjärg, [LAB12_MEASUREMENTS](LAB12_MEASUREMENTS.md) mõõteplaan. Kuue täiendava Fusioni arhiivi sihtteed ja kontrollsummad on [failiregistris](3d-printing/received_models_2026-12-05.md).

10.12 kontrolliti kuut esitamise tagi: kõik osutasid commit'ile `3a51ce1` (05.12). Pärast paranduste lõplikku ülevaatust tuleb uuendada tagid ja teavitada õppejõudu.
