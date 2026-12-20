# Andmehõive Labor 3 — püsivara ja tööriistad

Selles kaustas hakatakse arendama **ainult Labor 3 uut** AtomS3R püsivara, mis toetab:

- käske `{"cmd":"dispense","ms":200}`, `{"cmd":"uv","ms":5000}` ja `{"cmd":"clear"}`;
- solenoidklapi riistvarataimeriga sulgemist ning UV LED-i taimeriga automaatset kustumist;
- komparaatori IRQ-d (lühike ISR: avariiseiskamise signaal ja lipp, ülejäänud logika väljaspool ISR-i);
- lukustuvat alarmi ning `{"ev":"alarm","why":"clog"}` või `empty` sündmusi;
- rõhu 100 Hz logimist koos päris ajatempli ja katse ID-ga.

**Integreeritud Lab 3 püsivara pole veel valmis.** Eraldi [relay_timer_test](relay_timer_test/) riistvarataimeri test töötab; 06.12 mõõdeti 5 × 10 impulssi, viivitused 2,6 ms mõlemal frondil ([protokoll](../docs/relay_pulse_test_2026-12-06.md)). Mähise toide/vool 24 V / 37 mA ja relee kontaktid on kuivkatses kontrollitud; enne integreeritud katset tuleb kinnitada õhupordi vooluta olek, LED draiveri parameetreid, komparaatori ohutut väljunditaset ning vaba GPIO/IRQ viigu valikut.

Varasem [Labor 2 100 Hz püsivara kavand](../../lab2/src/atom_pressure_100hz/) jääb puutumata. **Ära kasuta vana pumbakontrolli automaatselt doseerimiseks**: fail-safe, häire lukk ja päris pumbaoleku tagasiside tuleb eraldi teostada ja kontrollida.

## 05.12.2026 — korduskasutatav 100 Hz mõõtetööriist

Töötav püsivara ja CSV logija jäävad oma algsesse asukohta: [Lab 2 firmware](../../lab2/src/atom_pressure_100hz/) ja [capture_100hz.py](../../lab2/src/capture_100hz.py). Lab 3 algandmed salvestatakse nüüd `Data-Aq/lab3/data/`. Lab 3 juurest näiteks (pump OFF, voolik atmosfääril, GPIO5 füüsiliselt OPAMP väljundil):

```powershell
python ../lab2/src/capture_100hz.py --port COM4 --expect-config opamp --trial-id opamp_atm_03 --phase baseline --duration 30 --output data/opamp_atm_03.csv
```

See on rõhusignaali logija, mitte Lab 3 klapi/IRQ püsivara. Kontrolli cal_ok=1.

## Jadaühenduse GUI — `solenoid_control.py`

Minitermi asemel saab kasutada Python/Tkinteri abivahendit olemasoleva `relay_timer_test` püsivara jaoks. Sulge enne ühendamist muu jadamonitor. COM6 on viimati kasutatud port, vali tegelik port GUI-s. Käivitamine Lab 3 juurekaustast:

```powershell
python -m pip install pyserial
python src/solenoid_control.py
```

230400 baud, COM-port valitav. Solenoid (GPIO2, GPIO6 võrdlussignaal) ja UV lamp (GPIO7) on GUI-s eraldi. GPIO5 on rõhuanduri jaoks reserveeritud.

- Solenoid: `PULSE <50–3000>` ms, käivita ühe klõpsuga. 3000 ms on ette nähtud ainult koormuseta katseks.
- UV: `UV <50–1000>` ms, ajutine katsepiir, mitte kõvendusretsept. Käivita ainult kohapeal, kui kaitsekate ja sobivad kaitsevahendid on kontrollitud. Hoia UV nuppu vähemalt 0,6 s all ja vabasta nupul. Lühike klõps või kursori nupult eemaldamine tühistab toimingu. Valitud impulsi kestus ei sõltu nupu allhoidmise ajast. Tarkvara ei kontrolli füüsilist kaitsekatet.
- Mõlemad aktiveerimisnupud lukustuvad kuni impulsi lõpu ja mõlema OFF-oleku kinnituseni. Atomi riistvarataimer lõpetab impulsi; Python ei määra tegelikku väljalülitamishetke ega korda automaatselt käsku.
- `STATUS` kontrollib mõlemat väljundit ühendamisel, pärast impulsi lõppu ja nupu „Check status“ vajutamisel. Jõudeolekus ei saadeta päringuid. Kui püsivara vaikib ja operatsioonisüsteem ühenduse katkemist ei tuvasta, ilmneb see alles järgmise päringu või käsu ajal. ON / OFF tähendab püsivara teatatud juhtolekut, mitte mõõdetud õhuvoolu, releekontakte ega valgust. Teadmata olek kuvatakse UNKNOWN.
- Ühine `STOP` lülitab mõlemad väljundid välja. Vastuse ajalõpu või vea korral üritab GUI saata STOP-i; enne uut impulssi on vajalik kinnitatud olek. Ühenduse sulgemisel oodatakse STOPPED-vastust või ajalõppu. Ühenduse kadumisel ei eeldata OFF-olekut. STOP ei asenda füüsilist hädaseiskamist ega toite eraldamist.
- Kasuta esmalt koormuseta ja UV toide eraldatud; päris UV katse alles pärast kaitsemeetmete kontrolli. Ei ole lisatud veebiliidest, võrgukäske ega MG400 juhtimist.

Hosti automaattestid (ilma riistvarata, Lab 3 juurekaustast):

```powershell
python -m unittest discover -s src -p "test_solenoid_control.py" -v
```

Versiooni 1.1 kõik 30 hostitesti on läbitud. Uuendatud rakenduse katse Windowsis füüsilise Atomiga on veel tegemata. Den1ko MG400 ühendus, server ja Atomi püsivara jäävad muutmata.
