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

230400 baud, `STATUS`, `STOP` ja 50–1000 ms üksikimpulsid. Näidatakse püsivara teatatud olekut, mitte mõõdetud õhuvoolu. Süntaks kontrollitud, GUI füüsiline katse kinnitamata. STOP ei asenda hädaseiskamist; kasutada ainult juhendatud testseadistuses. Ei muuda den1ko MG400 veebiliidese ega Atomi veebipüsivara funktsionaalsust.
