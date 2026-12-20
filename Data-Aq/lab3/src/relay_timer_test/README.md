# Lab 3 — relee ja riistvarataimeri kuivkatse

Eraldi PlatformIO projekt, Arduino-ESP32 2.x (espressif32 6.7.0), COM4 (varasem seadistus; 20.12 kasutusel COM6) / 230400. Lab 2 100 Hz püsivara ei muudeta, kuid Atomi flashis asendab testprogramm ajutiselt rõhulogija. Testi ajal rõhku ei logita. 06.12.2026 riistvaraline töö kinnitatud: GPIO2/GPIO6, 50 impulssi, viivitus 2,6/2,6 ms; [protokoll](../../docs/relay_pulse_test_2026-12-06.md).

AtomS3R Grove: must GND, punane 5 V, kollane GPIO2 → U023 DIN, valge GPIO1 (relee ei kasuta). GPIO5 jääb puutumata. Allikad: https://docs.m5stack.com/en/core/AtomS3R ja https://docs.m5stack.com/en/unit/Unit_Relay .

Esimene katse ainult releega, 24 V ja klapp lahti, pump OFF. Upload'i ajal eemaldada välised ühendused vajadusel. Lab 3 kaustast:

```powershell
& "$env:USERPROFILE\.platformio\penv\Scripts\pio.exe" run -d src/relay_timer_test -t upload
python -m serial.tools.miniterm COM4 230400
```

Käsud minitermis: STATUS, PULSE <50..3000 ms>, STOP. PULSE 3000 ainult koormuseta läbivustestiks. Riistvarataimer katkestab GPIO2 impulsi; väljund on vaikimisi LOW ning automaatseid impulsse ei ole. STOP pole riistvaraline hädaseiskamine. Relee COM–NO peaks sulguma impulsi ajaks ja avanema pärast seda; kinnitada mõõtmisega.

Järgmine etapp: eraldi voolupiiratud 24 V DC toide, +24 V → COM, NO → klapi dioodi katoodi (triibuga) poolne mähisekontakt, teine mähisekontakt → 0 V. NC vaba. Kontrollida dioodi polaarsust, relee sobivust induktiivsele DC koormusele, isoleerida ühendused, enne ühendamist kõik toited välja. 24 V ei tohi sattuda Atomi/Grove/GPIO külge. Klapi esimene impulss 200 ms ilma pumba, rõhu, süstla ja vaiguta; veenduda, et klapp vabastab. Seejärel kontrollida pneumaatiline vooluta olek. Uut katset ei loeta tehtuks enne tegelikku mõõtmist.

## GPIO6 — ostsilloskoobi võrdlussignaal

GPIO2 (Grove DIN) jääb releele. GPIO6 on vaba ja dubleerib GPIO2 käsusignaali sama GPIO_OUT_W1TS/W1TC registrikirjutusega, sh taimeri katkestuses ja STOP käsul. See on käsusignaali koopia, mitte sõltumatu mõõtmine relee DIN klemmil. GPIO6 ei ühenda 24 V ahelaga. 06.12 kahekanaliline mõõtmine kinnitati; vt katseprotokolli. Mõlema sondi maad on ühised: samaaegseks mõõtmiseks kasutada ainult kontrollitud ühist 0 V punkti, pärast toiteallika väljundi isolatsiooni ja maanduse sobivuse kinnitamist; muidu mõõta eraldi või kasutada diferentsiaalsondi.

**Jätk:** pneumaatiline ohutu olek; tarkvara ei muudetud päeva lõpus. Vt [päeva koondprotokoll](../../docs/session_2026-12-06.md).

## 20.12.2026 — teine relee UV LED draiveri jaoks

**Kuivkatse püsivara, mitte lõplik doseerimis- või kõvendamisprogramm.** Kasutaja tuvastas fotolt Mean Well LDD-350LW (350 mA), teatas LED-i süttimisest eraldiseisvas katses; LED-i täpne mudel, nimivoolu sobivus ja valguskaitse ei ole veel kinnitatud. GPIO7 valiti teise U023 relee juhtimiseks; GPIO2/6 säilivad ja GPIO5 jääb rõhuandurile. Püsivara ei muuda MG400 ühendust ega Lab 2 logijat.

| Teise U023 Grove-kaabli juhe | AtomS3R tagumine viigupesa |
|---|---|
| Must | GND |
| Punane | 5 V (mitte 3,3 V ega 24 V) |
| Kollane (DIN) | G7 |
| Valge (NC) | Ühendamata ja isoleeritud |

Enne ühendamist USB ja 24 V välja. Kontrollida viigumärgiseid; GPIO7 füüsiline ühendus tuleb kinnitada. Esimene test mõlemal releel **koormuseta**: 24 V toide väljas, UV LED draiver ja klapp releekontaktidelt lahutatud, pump OFF. Relee COM–NO läbivus kontrollida enne ja pärast impulssi ning reseti ajal. Kui relee lülitub alglaadimisel, mitte ühendatud koormusega jätkata; vajadusel kontrollida juhtsignaali riistvaralist pull-down lahendust.

Käsud (ka väiketähtedega), 230400 baud:
- `PULSE 200` — GPIO2 ja GPIO6, 50–3000 ms (3000 ainult koormuseta).
- `UV 200` — GPIO7, 50–1000 ms, esialgne kuivkatse piir; ei ole mõõdetud kõvendamisaeg.
- `STATUS` — eraldi RELAY ON/OFF ja UV ON/OFF.
- `STOP` — mõlemad väljundid LOW, taimer seiskub.
- Üks riistvarataimer; samaaegne käsk tagastab `ERR: busy`. Taimer käivitatakse enne relee aktiveerimist, aegumise katkestus viib mõlemad väljundid LOW olekusse. GPIO6 on ainult klapi käsusignaali koopia. Algse solenoidi PULSE_START/PULSE_END protokoll säilib; UV_START/UV_END on uued vastused.
- STOP ja tarkvara taimer ei asenda füüsilist ohutusseiskamist; GPIO boot/reset olek ja relee kontaktid tuleb katses kinnitada.

Windowsis Lab 3 kaustast (kui COM6 on päriselt Atomi port ja jadaühendus suletud):
```powershell
& "$env:USERPROFILE\.platformio\penv\Scripts\pio.exe" run -d src/relay_timer_test -t upload --upload-port COM6
python -m serial.tools.miniterm COM6 230400
```
Katsetada STATUS, PULSE 200, UV 200, STATUS, STOP; ainult üks relee peab vastava käsu ajal klõpsama. Katsetada vahemikust väljas käsku UV 1001, ühenduse kadumist impulsi ajal ja taaskäivitust koormuseta. Hiljem kontrollida impulsi pikkust ostsilloskoobiga.

UV draiveri toide on plaanis lülitada teise relee COM–NO kontaktiga, mitte otse GPIO-ga: LDD-350LW DIM on lahtiselt aktiveeritud ja lülitub GND kaudu välja; 3,3 V ei ole spetsifikatsiooni järgi kindel HIGH. LED-i koormust mitte ühendada enne nimivoolu, relee DC koormuse, boot/reset oleku, kaitsva katte, prillide ja ühenduste isoleerimise kontrolli. Katsed ainult kohapeal, mitte kaugjuhtimisega.

Allikad: [AtomS3R](https://docs.m5stack.com/en/core/AtomS3R), [Unit Relay](https://docs.m5stack.com/en/unit/Unit_Relay), [LDD-L andmeleht](https://www.meanwell.com/Upload/PDF/LDD-L/LDD-L-SPEC.PDF).

Testimise seis: hosti C++11 makett (Arduino/GPIO/taimeri imitatsioon) läbis algoleku, kanalite maskid, kattumise tõkestamise, aegumise, STOP, vahemiku, väiketähtede, liiga pika rea, varase aegumise ja taimeri vea testid. PlatformIO build/upload ning tegelik riistvarakatse veel tegemata; varasemad 06.12 mõõtmised kehtivad varasema püsivara kohta.
