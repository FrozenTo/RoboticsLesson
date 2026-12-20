# Klapi ja pneumaatika vahekatse — 20.12.2026

**Staatus:** osaline prototüübi funktsioonikatse, mitte rõhukindluse ega doseerimise vastuvõtukatse. Koondatud Toomase varasematest detsembri töösessioonide teadetest ja fotodest (pärast 06.12.2026; kõigi üksikkatsete täpne kuupäev ja osalejad pole fikseeritud).

## 1. Kinnitus ja õhuühendused

- Õppejõu Fusion 360 v5 mudelist eraldati `seib` ja `mount`; mõlemad on samas STL-is eraldi, prindialusele paigutatud detailidena. Detailid prinditi ja klapp kinnitati kolme poldiga.
- Prinditud prototüübi [mudelid, prindiseaded ja fotod](../../../3d-printing/lab3/README.md) on 3D printimise kaustas.
- Esialgu oli ühendatud ainult kaks voolikut ning õhu suund ei olnud selge. Prooviti ka Y-liitmikuga ühendatud haru: süstla kolb liikus pingestamata klapiga, kuid see ei tõendanud klapi nõutud lülitusloogikat. Seda ühendust ei loeta lõplikuks.
- Järgnenud katsetes kasutati kõiki kolme ühenduskohta; voolikud fikseeriti hambaorkudega. Toomase kinnitusel suunati impulsi ajal õhk nüüd süstla poole. Enne impulssi oli tunda õhu väljumist väljalaskest. See on kvalitatiivne tähelepanek, mitte rõhu/vooluhulga mõõtmine ega täielik pordiskeemi kinnitus.
- Voolikute ümbrus on veel silikooniga tihendamata. Lõplik tihendusmaterjal, paigaldus ja hermeetilisus ei ole kinnitatud; töö- või katserõhku ei mõõdetud. Vooluta asendis tuleb eraldi tõendada pumba eraldamine ja süstla rõhu vabastamine atmosfääri.

## 2. Elektriline kontroll

Kasutati eelnevat [relee/taimeri testpüsivara](../src/relay_timer_test/), AtomS3R GPIO2 (GPIO6 ostsilloskoobi võrdlussignaal), M5Stack releed ja eraldi 24 V toiteallikat. Varasem [06.12 protokoll](relay_pulse_test_2026-12-06.md) jääb muutmata.

| Näit või katse | Tulemus | Piirang |
| --- | --- | --- |
| USB jadaühendus | COM6, 230400 baud | Pordi nimi võib muutuda |
| `PULSE 200` | `PULSE_START,200` ja `PULSE_END`; kaks kuuldavat klõpsu | Klõpsud ei tõenda õhupidavust |
| `PULSE 1000` | Mähise klemmidel **23,98 V**; klapi liikumist oli tunda | Toomase multimeetri näit, mitte uus ajastusmõõtmine |
| Toide välja lülitatud | Hilisemas kontrollis 0 V, õhk ei lülitunud | Varasema näilise lülitumise põhjus toite puudumisel jäi selgitamata |
| Õhusuuna proov pärast voolikute fikseerimist | Impulsi ajal õhk süstla suunas | Kvalitatiivne; korduste arv, rõhu- ja vooluhulga andmed puuduvad |

Minitermi väljavõte (kasutaja edastatud):

```text
--- Miniterm on COM6  230400,8,N,1 ---
STATUS
READY: GPIO2 relay + GPIO6 scope reference; PULSE 200 / STATUS / STOP
RELAY OFF
PULSE 200
PULSE_START,200
PULSE_END
```

Varasem 06.12 mõõdetud 37 mA jääb kehtima selle katse kohta. Hilisemate toiteallika näitude ühikud ja mõõtehetked ei olnud piisavalt selged, et neist uut voolutulemust tuletada. Rõhuanduri breadboard oli klapi eraldiseisva katse ajaks eemaldatud; selle taastamine ja kalibratsioon on eraldi ülesanne.

## 3. Juhtimise abivahend

Lisatud on [solenoid_control.py](../src/solenoid_control.py), mis pakub Minitermi asemel Tkinteri graafilist liidest: pordi valik, 50–1000 ms üksikimpulsid, STATUS ja STOP. Kasutab sama testpüsivara ja 230400 baud kiirust, ei muuda roboti ega Atomi veebilehe koodi. Python-süntaks kontrollitud; GUI toimimine füüsilisel seadmel ei ole eraldi kinnitatud. STOP on tarkvarakäsk, mitte hädaseiskamisnupp.

## 4. Järgmised sammud

1. Kinnitada sobiv silikoon ja tihendusviis; tihendada, lasta nõuetekohaselt kõveneda ning teha juhendatud rõhu- ja lekkekontroll. Ärge kasutage tihendamata prototüüpi töö-/katserõhul ega vaiguga.
2. Mõõta klapi mõlemad asendid: impulsi ajal pump → süstal; vooluta süstal → atmosfäär ja pump isoleeritud; üles märkida rõhu kadumine.
3. Taastada 100 Hz rõhuanduri ahel ja kontrollida kalibratsiooni.
4. UV LED/draiveri ning ohutu väljalülituse katse, seejärel tilga- ja paigutuskatsed, dP/dt, komparaator ja IRQ.
5. Kooskõlastada integreerimine den1ko-ga (MG400, veebiliides ja serveripoolne ühendus).

Järgmistele katsetele ei ole omistatud mõõtmistulemusi ega tehtud linnukesi.
