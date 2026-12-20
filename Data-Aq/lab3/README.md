# Andmehõive: Labor 3 — Tilk ja IRQ

> **Seis 20.12.2026:** v5 klapikinnitus prinditud ja poltidega kokku pandud; voolikud fikseeriti hambaorkudega. `PULSE 1000` ajal mõõdeti mähisel 23,98 V; impulsi ajal õhu suund süstla poole on kasutaja kvalitatiivne tähelepanek. Tihendamine, lekkekatse ja vooluta ohutu olek veel tegemata. [Uuem vahekatse](docs/solenoid-progress-2026-12-20.md), [3D mudelid ja fotod](../../3d-printing/lab3/README.md), [juhtimise GUI](src/solenoid_control.py).


> **Uuem seis 05.12.2026:** Lab 2 100 Hz firmware laaditi AtomS3R-ile, RAW/OPAMP rõhusignaalid mõõdeti FNIRSI-1013D-ga ning salvestati kuus CSV-d (18 007 rida, 0 seq lünka). [Katsepäevik](docs/session_2026-12-05.md), [andmed](data/), [analüüs](notebooks/session_2026-12-05.ipynb). See annab Lab 3 filtrite arenduseks päris pingekõverad; dP/dt kPa/s vajab kehtivat kalibratsiooni (ainult 6002 rida on cal_ok=1). 05.12 klapi, tilga, LED-i, komparaatori ja IRQ füüsilisi katseid ei tehtud. 06.12 Sergei kinnitas, et nelja cal_ok=0 faili eel ei vabastatud jääkrõhku atmosfääri; vt katsepäevikut. Pingeanalüüsiks kordussalvestust ei nõuta, kalibreeritud rõhu jaoks jääb piirang. Allpool olev 14.11 seis on ajalooline.


> **Seis 06.12.2026:** [päeva koondprotokoll](docs/session_2026-12-06.md). 24 V / 37 mA elektriline kuivkatse, 50/50 impulssi vastasid käsule (50–100 ms), viivitused 2,6/2,6 ms, kontaktipõrge 508 µs. Järgmisena pneumaatiline ohutu olek; fotode [kaust](docs/images/2026-12-06/). Originaalfotod veel lisamata.

**Töömaht:** 30 tundi · **Hindamine:** 20 punkti · **Meeskond:** 3 tudengit  
**Ülesanne väljastatud:** 28.10.2026 · **Tellimistähtaeg:** 06.11.2026 · **Esimene kaitsmine:** 19.11.2026 veebis

> **Staatus 14.11.2026:** labori ettevalmistus. Käesolevas kaustas ei ole veel uusi füüsilisi mõõtmisi ega kinnitatud klapi, LED-i, komparaatori või IRQ katseid. **Algne õppejõu dokument on täielikult säilitatud:** [`docs/assignment_original.md`](docs/assignment_original.md). Kõik tehtud ja tegemata asjad hoitakse eraldi. Teiste ainete ja varasemate laborite faile ei muudeta.

## Projekti eesmärk

Sama MG400 pumbakast peab täitma kahte vastastikku välistavat tööd: enne klaasi haaramist annustatakse **Anycubic Standard Resin** 10 cc süstlast, hiljem kasutatakse vaakumit klaasi hoidmiseks. 3/2 solenoidklapp eraldab süstla pumbast ja peab vooluta olekus suunama süstla õhku. Klaas vajutatakse mudel-Atomi peale ja 405 nm LED kõvendab vaigu. Ohtudeks on **ummistunud otsik** ja **tühi süstal**; need peavad andma usaldusväärse alarmi ning katkestama doseerimise.

## Neli tööplokki

| Plokk | Ülesanne | Tõendus / väljund | Staatus |
| --- | --- | --- | --- |
| 1. Klapp ja impulss | 3/2 klapi vooluta asendi kontroll; relee ja kaitsediood; Atomi riistvarataimer; LED automaatne väljalülitus | Viis käsu pikkust, kümme kordust igaühe kohta; ostsilloskoobi mõõdetud impulsid ja viivitused | **Elektriline impulss 5 × 10 kontrollitud; viivitused 2,6/2,6 ms. [Katse](docs/relay_pulse_test_2026-12-06.md); esialgne õhu ümbersuunamine kontrollitud kvalitatiivselt; individuaalne statistika, ohutu pneumaatiline olek ja UV veel lahti** |
| 2. Tilga suurus | Vähemalt viis impulsi pikkust × kümme tilka; teise otsiku või rõhu katse; kaamera mõõtkava, vahetükid, ekraanimudelid | [`data/drops.csv`](data/drops.csv), [`data/placement.csv`](data/placement.csv), pildid, rõhukõverad ja [`docs/recipe.md`](docs/recipe.md) | **Mõõtmised puuduvad** |
| 3. Filter ja dP/dt | Toores tuletis, libisev keskmine ja mediaanfilter, spektrid ning filtri müra ja viivitus | [`notebooks/`](notebooks/), samade 100 Hz rõhukõverate kontrollitud analüüs | **100 Hz pilootandmed olemas; filter/dP/dt veel tegemata** |
| 4. Komparaator ja IRQ | Lävi + hüsterees Falstadis; LM358N komparaator; Atom IRQ; klapi väljalülitus, lukustatud alarm, `clear` | [`docs/latency.csv`](docs/latency.csv): 10× IRQ, 10× polling, 10 ummistust, 10 tühja süstalt, 30 normaalset tilka | **Pole mõõdetud** |

## Sõltuvused ja olemasolevad lähtefailid

- [Andmehõive Lab 2](../lab2/README.md): MPX5700AP, parandatud LM358P skeem, [pumbajuhtimise ülevaade](../lab2/docs/pump_control.md), [100 Hz püsivara kavand](../lab2/src/atom_pressure_100hz/). **100 Hz püsivara kontrolliti 05.12 päris seadmel**; pilootlogid Lab 3 data kaustas. Võrreldav kalibreeritud 30+30 ja pooliku haarde ajatemplid veel puuduvad.
- [Nutilahendused Lab 2](../../Nutilahendused/lab2/README.md): side ja veebiliidese kontekst. Lab 3 Atomi lehe nupud ning alarmi kaudu roboti peatamine tuleb veel kooskõlastada.
- 3D printimine: süstlahoidik, rõhukindel õhuühendus, kaamera nihe `tool_offsets.md`, mõõteskaalaga tilgaplaat ja päris mõõtudega Atomi ekraanimudel. [V5 klapikinnitus prinditud](../../3d-printing/lab3/README.md); lekkekindlus, lõplik Gridfinity asukoht, tilgaplaadid ja muud mudelid veel lahti.
- Riistvara: Crouzet 81519, DC 24 V / 1 W, kaitsediood (Sergei joodetud) ning M5Stack Mini 3A Relay Unit on olemas ([BOM](docs/bom.md), [arenduspäevik](docs/development-log.md)). Mähise vool 37 mA (Tenma näit), relee COM–NO/NC kontrollitud. LED draiveri parameetrid, vaba ADC/IRQ viik, pneumaatiline ohutus ja DC koormuse sobivus veel kinnitada.

## Tööfailid

- [`checklist.md`](checklist.md) — nõuded, kontrollid ja tegelik täitmise seis.
- [`src/`](src/) — [eraldi relee/taimeri testprojekt](src/relay_timer_test/) on riistvaral kontrollitud; integreeritud IRQ ja logija veel arendamisel.
- [`data/`](data/) — kuus päris 100 Hz rõhusignaali pilootfaili ja eraldi päistega tilga/paigutuse mallid; tilgakatseid pole veel tehtud.
- [`notebooks/`](notebooks/) — filtreerimise, tuletise, FFT ja katseandmete võrdlemise ülesanded.
- [`docs/bom.md`](docs/bom.md), [`docs/recipe.md`](docs/recipe.md), [`docs/latency.csv`](docs/latency.csv), [`docs/development-log.md`](docs/development-log.md) — dokumentatsioon ja mõõtmisvormid.

## Algne tööjärjekord (ajalooline; 06.12 jätk vt koondprotokollist)

1. **Fikseeri olemasolevad osad ja nende andmelehed.** Klapi täpne tähis, alalisvoolupinge ja -vool; relee COM/ON/OFF tegelik ühendus vooluta olekus; UV LED/driver; kaitsediood ja suruõhu ühendused. Vanas Lab 2 võimendis kasutati **LM358P**; algne Lab 3 ülesanne mainib **LM358N**. Kontrolli, milline mikroskeem ja mitu vaba kanalit päriselt on.
2. **Kavanda ohutu väljalülitus enne doseerimist.** Vooluta on klapp süstla õhku laskvas asendis; vooluta LED on kustunud. 5 V tasemed ei tohi pääseda Atomi 3,3 V viikudele.
3. Seejärel alusta taimeri ja IRQ **kuiva pingetesti** ilma vaigu, rõhu ja UV kiirguseta, kuni klapi ning LED-i elektriline töö on kontrollitud. Füüsilise klapi juhtimine eeldab eraldi riistvarakinnitust.
4. Alles pärast seda doseerimiskatsed, kaameramõõtmised ning 100 Hz rõhukõverad ja dP/dt analüüs.

**Ohutus:** ära suuna 405 nm valgust silmadesse, käsitle kõvenemata vaiku kaitsevahenditega, ära jäta ummistunud süstalt rõhu alla ega ühenda Atomi GPIO-le üle 3,3 V. Pumba- ja UV-katsed toimuvad ainult juhendatud füüsilise seadistusega.

**Git tag kaitsmiseks:** `data-acquisition-lab3` — **ei ole loodud**; lisada alles siis, kui kontrollitud tulemused on valmis.
