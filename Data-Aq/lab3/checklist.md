# Andmehõive — Labor 3 kontrollnimekiri

**Alus:** [õppejõu originaalne laboriülesanne](docs/assignment_original.md).  
**Seisuga 20.12.2026:** ruudud tähistavad ainult kinnitatud osatulemusi; [06.12 koondprotokoll](docs/session_2026-12-06.md) ja [uuem vahekatse](docs/solenoid-progress-2026-12-20.md). Valmis mall või kood **ei ole mõõdetud tulemus**.

## 1. Klapp, taimer, UV LED

- [x] Crouzet elektriline kuivkatse: Tenma 72-2930, 24 V, impulsi ajal 37 mA ja klapi klõps, pärast impulssi 0 mA. Pneumaatiline ohutu olek veel tegemata; ajamõõtmine allpool.

- [x] Relee kuivkatse: COM–NC suletud ja COM–NO avatud pingestamata; AtomS3R GPIO2 testprogramm lülitab releed, COM–NO läbivus impulsi ajal kinnitatud multimeetriga. Ajastus mõõdetud 06.12, vt allpool.

- [x] Crouzet 81519 olemas, märgistus DC 24 V / 1 W / 24/44/MM; Sergei kinnitas varasemat klapi kontrolli ja enda joodetud kaitsedioodi. M5Stack Mini 3A Relay Unit olemas. Vt [arenduspäevikut](docs/development-log.md). Varasema kontrolli mõõtenumbrid puuduvad; 06.12 elektrilised näidud on ülal.

- [x] V5 klapikinnitus prinditud ja kokku pandud; voolikud hambaorkudega fikseeritud. [3D printimise prototüüp](../../3d-printing/lab3/README.md).
- [x] `PULSE 1000` ajal mähise klemmidel 23,98 V; impulsi ajal õhk liikus süstla suunas (kvalitatiivne kasutaja kinnitus). [Vahekatse](docs/solenoid-progress-2026-12-20.md).
- [ ] Voolikute silikoontihendus, lekkekatse ja rõhukindluse kontroll.
- [ ] Klapi 3/2 asend on multimeetriga ja pneumaatiliselt kontrollitud: vooluta süstal õhku, pump eraldatud.
- [ ] Klapi mähise pinge/vool, relee kontaktide lubatud DC koormus ning kaitsediood kontrollitud; skeem olemas.
- [x] Riistvarataimeri elektriline kuivkatse: 50, 60, 70, 80, 100 ms × 10; kasutaja kinnitas 50/50 nominaalile vastavat katset. [Koondtulemus](docs/relay_pulse_test_2026-12-06.md).
- [ ] Üksikute lugemite salvestus ning arvutatud keskmine ja hajuvus (koondkinnitusega ei saa täpset statistikat taastada).
- [x] Relee sisse-/väljalülituse viivitus: 200 ms käsul eraldi frontidelt 2,6/2,6 ms.
- [x] Kontaktipõrge: mõõdetud 508 µs (0,508 ms), [protokoll](docs/relay_pulse_test_2026-12-06.md).
- [ ] Relee eluea arvutus ning dioodiga/ilma dioodita pingetipu võrdlus dokumenteeritud.
- [ ] UV LED juhtimine draiveriga ja iseseisev ajaline väljalülitus kontrollitud; ohutuskate ning prillid olemas.
- [ ] Anduri asukoht voolikus valitud ja põhjendatud; klapi väljalülitumisel rõhu kadumine kinnitatud.

## 2. Tilk ja kaamera

- [ ] Vähemalt viis impulsi pikkust × 10 tilka; iga tilga rõhukõver salvestatud ning `data/drops.csv` täidetud.
- [ ] Teine muutuja (otsik või rõhk) testitud kolme impulsi pikkusega.
- [ ] Prinditud mõõtkavaga tilgaplaadid ja vahetükid; kaamera kalibreeritud mm/piksel; kontuuripildid olemas.
- [ ] Atomi ekraanipoole mõõtude järgi mudelid; `data/placement.csv` koos x/y nihete ja pindaladega.
- [ ] `docs/recipe.md` sisaldab kinnitatud otsikut, rõhku, impulssi, UV aega ning mudelile liimitud klaasi katset.

## 3. Filtreerimine ja dP/dt

- [ ] Kontrollitud 100 Hz rõhukõverate ajatelg ning kalibreeritud rõhk kPa-des olemas.
- [ ] Arvutatud toores dP/dt, filtreeritud dP/dt, spektrid (fft/PSD) ning võrreldud libisevat keskmist ja mediaani.
- [ ] Filtri müra ja viivitus mõõdetud, lõplik filter valitud kahe arvulise põhjendusega.
- [ ] Labor 2 pooliku haarde pärislogi põhjal leitud dP/dt lävi ja otsuse aeg; kui logi puudub, puudus välja toodud.
- [ ] Normaalse tilga, kinnise otsiku ja tühja süstla rõhukõverad ning eristav tunnus numbritega.

## 4. Komparaator ja IRQ

- [ ] Falstadi skeemis komparaatori lävi ja hüsterees tõendatud kolme sisendiga (normaalne, kinnine, müra).
- [ ] Füüsilise komparaatori kõrge väljund on enne Atom GPIO ühendust kontrollitud (mitte üle 3,3 V).
- [ ] IRQ sulgeb klapi ja lukustab alarmi; uus dispense keeldub kuni `clear` käsuni; sündmus väljastatakse.
- [ ] `docs/latency.csv`: 10× IRQ, 10× polling ja põhitsükli koormusega võrdlus, mõõdetud mähiselt.
- [ ] 10 kinnise otsiku katset, 10 tühja süstla katset ja 30 normaalse tilga valehäirekatset.

## 5. Dokumentatsioon, tarvikud ja kaitsmine

- [ ] `docs/bom.md` kontrollitud ja tegeliku 06.11 tellimuse esitamise seis tõendatud (kuupäev on juba möödunud).
- [ ] `docs/development-log.md` täiendatud pärast iga päris töösessiooni, kus on numbrid ja põhjused.
- [ ] Vajalikud `src/`, `data/`, `notebooks/`, `docs/`, `README.md`, Falstadi eksport, foto- ja ostsilloskoobitõendid olemas.
- [ ] Pumbajuhtimise seosed [Labor 2 dokumendiga](../lab2/docs/pump_control.md) läbi kontrollitud.
- [ ] Kaitsmise demo ja Git tag `data-acquisition-lab3` valmis.

**Esimene kaitsmine:** 19.11.2026 veebis. **Hindamine:** 5 p tööfailid, 5 p analüüs, 5 p prototüüp, 5 p dokumentatsioon.

**05.12.2026 vahekontroll:** 6 päris 100 Hz CSV-d, 18 007 rida, 0 seq lünka; 4 faili kalibratsioon kehtetu, seega kalibreeritud rõhu ja filtri/IRQ nõudeid veel täidetuks ei märgita. [Katsepäevik](docs/session_2026-12-05.md).

**06.12.2026 päeva lõpp:** järgmine kord alustada pneumaatilise ohutu oleku kontrollist. [Fotoregister](docs/images/2026-12-06/README.md).
