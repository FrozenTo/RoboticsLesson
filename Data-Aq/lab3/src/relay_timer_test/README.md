# Lab 3 — relee ja riistvarataimeri kuivkatse

Eraldi PlatformIO projekt, Arduino-ESP32 2.x (espressif32 6.7.0), COM4 / 230400. Lab 2 100 Hz püsivara ei muudeta, kuid Atomi flashis asendab testprogramm ajutiselt rõhulogija. Testi ajal rõhku ei logita. 06.12.2026 riistvaraline töö kinnitatud: GPIO2/GPIO6, 50 impulssi, viivitus 2,6/2,6 ms; [protokoll](../../docs/relay_pulse_test_2026-12-06.md).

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
