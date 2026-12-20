# Andmehõive Labor 3 — arenduspäevik

## 14.11.2026 — Labori 3 ülesandega tutvumine ja repo ettevalmistus

- **Tegime:** lugesime 28.10.2026 ülesande ning vaatasime üle GitHubi senise Andmehõive Labor 2 dokumendid, logid ja 100 Hz püsivara staatuse. Koostasime Labor 3 eraldi kaustastruktuuri ja mõõtmismallid.
- **Juhtus (numbrid):** Labor 3 **0 uut füüsilist mõõtmist**. Varasemas Labor 2-s on 145 ajatemplita rõhumõõtmist ja Labor 1-s 129 + 983 hosti ajatemplit sisaldavat `raw` kirjet; neist ei saa veel arvutada Labor 3 täpset dP/dt, kinnise otsiku IRQ läve ega klapi viivitust. 100 Hz püsivara on koodina olemas, kuid päris seadmel kontrollimata.
- **Otsustasime, ja miks:** algne ülesanne salvestati eraldi muutmata kujul. Me ei märgi ostutellimust, prototüüpi, doseerimist, reaktsiooniaega ega mõõdetud SNR-i tehtuks ilma tõenduseta. Ei muuda teisi aineid ega laboreid.
- **Lahti järgmiseks korraks:** klapi täpne tähis, toide ja vool; relee NO/NC vooluta asend; kaitsediood; LED ja draiver; anduri asukoht ning selle mõõtmise nõuded. Need tuleb kinnitada enne juhtmete ühendamist.

*Järgmised sissekanded lisada uute kuupäevadega. Varasemaid katseid ei ole siia tagantjärele välja mõeldud.*


## 05.12.2026 — Lab 3 lähteandmete ettevalmistus

- **Tegime:** Lab 2 võimendi ja anduri korduskontroll FNIRSI-1013D-ga, 100 Hz püsivara upload ning kuue RAW/OPAMP CSV salvestus. Täielik samm-sammuline sissekanne: [Labor 3 katsepäevik](session_2026-12-05.md).
- **Juhtus:** 18 007 rida, 0 seq lünka, 6002 kehtiva kalibratsiooniga rida. Pingeandmed on nüüd olemas filtri/dP/dt prototüübiks. [Notebook](../notebooks/session_2026-12-05.ipynb).
- **Otsustasime:** hoida 05.12 algandmed Lab 3 kaustas, Lab 2-s viited; CSV-sid ei dubleerita. Kalibreerimata rõhku ei esitata kPa-na.
- **Lahti:** ühesugused kalibreeritud katsed, filtri viivitus ja tuletis; klapi, doseerimise, UV LED/Mean Well LDD-350LW, komparaatori ja IRQ katsed. Täna neid ei tehtud.

## 06.12.2026 — kalibratsiooni selgitus ja järgmise tööploki valik

- **Täpsustus:** Sergei kinnitas, et 05.12 nelja cal_ok=0 faili automaatkalibratsiooni eel ei vabastatud jääkrõhku atmosfääri. See ei ole tõend andmehõive katkestusest; 18 007 algset lugemit säilitatakse muutmata. Pingeanalüüsi jaoks jätkatakse olemasolevate failidega, kinnitatud kPa võrdluseks tuleb kalibratsiooni tingimused täita.
- **Edasi:** Labor 3 osa 1 „Klapp ja impulss“ — 3/2 klapi ja relee tegeliku tähise, mähise toite/voolu ning vooluta asendi kontroll, seejärel ohutu kuivkatse. Uut riistvarakatset selle sissekandega ei kinnitata.

## 06.12.2026 — Crouzet klapi ja relee inventuur

- **Tegime:** tuvastasime klapi Crouzet 81519, korpuse märgistus DC 24 V, 1 W, 24/44/MM. Sergei kinnitas, et oli klappi varem kontrollinud ning jootis ise kaitsedioodi mähise kahe kontakti vahele; diood on fotol nähtav. Täpsed varasema kontrolli mõõtenumbrid ega kuupäev ei ole kinnitatud.
- **Juhtus (arvutus):** nimivool 1 W / 24 V = 41,7 mA; nimiväärtustest arvutatud mähise takistus 24² / 1 = 576 Ω. Need ei ole multimeetriga mõõdetud tulemused.
- **Otsustasime:** M5Stack Mini 3A Relay Unit on Sergei kinnitusel olemas, lisafotot ei nõuta. Klappi ega dioodi pole vaja üksnes dokumenteerimiseks uuesti joota. Dioodi täpne mudel on kinnitamata.
- **Lahti:** kontrollida pingestamata relee COM–ON ja COM–OFF ühendusi; kinnitada klapi vooluta pneumaatiline asend, dioodi polaarsus ja relee DC koormuse sobivus enne 24 V ühendamist. Kogu klapi ja taimeri katse ei ole veel lõpetatud.

- **Relee kontrolli jätk:** Sergei kontrollis pingestamata M5Stack releed multimeetri läbivustestiga ja kinnitas, et COM–NC on ühendatud (helisignaal). COM–NO lahutatud olek tuleb veel eraldi kinnitada. Klapi juhtimiseks kavandame COM–NO ühenduse, et relee väljalülitamisel katkeks mähise toide; pneumaatiline ohutu olek vajab eraldi kontrolli.

- **Relee läbivustest lõpetatud:** Sergei kinnitas multimeetriga, et pingestamata COM–NO ei anna helisignaali (kontakt lahti); COM–NC annab helisignaali (kontakt kinni). Kasutame COM–NO ahelat. Relee pingestatud olekut, juhtsignaali ja klapi pneumaatilist ohutut olekut pole selle testiga veel kinnitatud.

### 06.12.2026 — relee juhtimise kuivkatse

- M5Stack Mini 3A Relay Unit ühendati AtomS3R Grove-porti. Eraldi testprojekt `src/relay_timer_test` kasutab GPIO2 ja riistvarataimerit. Esimesel upload'il tekkis esptooli flash-side viga; hilisem töö kinnitatud päris relee juhtimisega. COM4 avamisel tekkis ka PermissionError (port oli hõivatud); minitermis kasutati käske relee impulssideks.
- Sergei kuulis käsu järel kahte klõpsu ning kinnitas COM–NO läbivustesti multimeetriga: kontakt sulgub impulsi ajal. Varem oli kinnitatud COM–NC suletud ja COM–NO avatud pingestamata olekus. Täpseid impulsi pikkusi veel ostsilloskoobiga ei mõõdetud.
- Järgmine samm: Crouzet 24 V mähise eraldi toiteahel COM–NO kaudu, dioodi polaarsuse ja relee DC koormuse sobivuse kontroll; kuivkatse ilma rõhu, süstla ja vaiguta. 24 V katset ei loeta veel tehtuks.

### 06.12.2026 — Crouzet 24 V elektriline kuivkatse

- Ühendasime eraldi Tenma 72-2930 laboritoiteallika: +24 V → relee COM, NO → klapi mähise dioodi katoodi poolne kontakt, teine mähisekontakt → toite 0 V; NC vaba. AtomS3R juhib M5Stack releed Grove kaudu. Katse ilma pumba, rõhu ja vaiguta.
- Toiteallika OUT ei püsinud algul aktiivne; OCP lülitas väljundi välja ka eemaldatud väljundjuhtmetega. Pärast OCP väljalülitamist töötas väljund. Seadistus 24 V, voolupiir 0,100 A vastavalt katsejuhisele; OCP väljalülitumise täpne põhjus kinnitamata. CC voolupiirangut ei tõstetud.
- COM4 taasavamisel esines FileNotFoundError; hilisem relee juhtimine kinnitas ühenduse taastumist (taastamise täpne meetod ja pordi number pole kinnitatud).
- Sergei kinnitas `PULSE 3000` katse: Crouzet klapp klõpsab, Tenma näitab impulsi ajal 24 V ja 0,037 A, pärast impulssi 0,000 A. Arvutuslik võimsus 0,888 W, nimivõimsus 1 W, nimivool 41,7 mA; mõõdetud vool on nimivoolust ligikaudu 11,2% väiksem. Tegemist on toiteallika näitudega, mitte ostsilloskoobi ega täppismultimeetri mõõtmisega.
- Elektriline lülitus ja väljalülitus kinnitatud; täpne impulsi kestus, relee viivitus, klapi pneumaatiline vooluta asend ja rõhu muutumine veel mõõtmata. Järgmiseks FNIRSI-1013D kahekanaliline mõõtmine: GPIO2 juhtsignaal ning mähise pinge; ühiste sondimaade ohutust tuleb kontrollida enne ühendamist.

### 06.12.2026 — ostsilloskoobi esimene impulss ja GPIO6 võrdlussignaal

Sergei kinnitas, et FNIRSI-1013D CH2 näitas klapi impulssi. Täpne amplituud ja kestus pole veel esitatud. GPIO2 on Grove-kaabli kaudu releega hõivatud, GPIO6 on Sergei kinnitusel vaba. Muutsime `src/relay_timer_test/src/main.cpp`: GPIO2 ja GPIO6 tõusvad ja langevad sama registrikirjutusega, ka taimeri ISR-is ja STOP käsul. GPIO6 on käsusignaali koopia. Muudetud programmi build/upload ja kahekanalilised mõõtmised pole veel kinnitatud. Sondide ühise maa ohutus tuleb enne kahe ahela ühendamist kontrollida.

### 06.12.2026 — 50 kordusega impulsside ostsilloskoobi kontroll

- **Tegime:** FNIRSI-1013D kahekanaliline kuivkatse GPIO6 käsusignaali koopial ja klapi mähisel; 10 ms/div. PULSE 200 eraldi tõusva/langeva frondi mõõtmine T-kursoritega. 50 ms mõlemal kanalil; alla 50 ms käsku tarkvara ei lubanud. Valiti 50/60/70/80/100 ms, igaüks 10 korda.
- **Juhtus:** 2,6 ms sisse ja 2,6 ms välja; Sergei kinnitas 50 kordust ja kõik vastasid käsule kuvatud täpsuse piires. Üksiklugemeid ei salvestatud; keskmist ja standardhälvet ei oletata. [Katseprotokoll](relay_pulse_test_2026-12-06.md), [koond-CSV](../data/relay_pulse_summary_2026-12-06.csv).
- **Lahti:** kontaktipõrge, dioodiga pingetipp, kontaktide eluiga, pneumaatiline ohutu olek ja rõhu muutumise viivitus, UV taimer, doseerimine ja IRQ.

- **Kontaktipõrge:** CH2 tõusval frondil nähtav, Sergei mõõdetud kestus 508 µs (0,508 ms). Katset ei korrata üksnes dokumenteerimiseks. Edasi pneumaatilise vooluta oleku kontroll. Dioodiga/ilma dioodita pingetipp ja relee eluea arvutus jäävad eraldi lahti.

### 06.12.2026 — päeva lõpetamine

Päeva kogu tööjärjekord, tõrked, mõõtmised, piirangud ning jätkamise punkt on [koondprotokollis](session_2026-12-06.md). Fotode üleslaadimise kaust ja register: [images/2026-12-06](images/2026-12-06/README.md). Järgmisel korral alustame ohutu pneumaatilise vooluta oleku kontrollist. Uusi mõõtmisi selle dokumenteerimise ajal ei tehtud.

## 20.12.2026 — varasemate detsembri klapikatsete koond

- **Osalejad:** Toomas ja meeskonnakaaslane; täpne osalejate nimekiri ning üksikkatsete kuupäevad kinnitamata. Toomase edastatud tähelepanekud ja fotod.
- **Tegime:** prinditud v5 `seib` ja `mount` kokku pandud kolme poldiga; õhuühendusi proovitud, voolikud hambaorkudega fikseeritud. Jadaühendus COM6, 230400 baud, `PULSE 200` kaks klõpsu.
- **Mõõtmine:** `PULSE 1000` ajal mähisel 23,98 V. Kasutaja kinnitusel suunati aktiveerimisel õhk süstlasse. Rõhku, õhuvoolu ja korduste arvu ei mõõdetud. Tihendus on puudu.
- **Otsustasime:** statsionaarne Gridfinity paigutus vähendab robotile lisatavat massi; täpne paigutus pärast katseid. Loodud Minitermi asemel eraldi GUI, mille riistvaraline test pole kinnitatud; MG400/jaama veebiliides ja ühendus den1ko vastutusel.
- **Lahti:** silikoon ja lekkekontroll, pumba eraldamine ning süstla atmosfääri ventimine vooluta olekus, rõhuanduri taastamine, UV ja järgmised mõõtmised. [Vahekatsete protokoll](solenoid-progress-2026-12-20.md).

### 20.12.2026 — UV draiver ja kahe relee kuivkatse püsivara

- **Osalejad:** Toomas ja meeskonnakaaslane (täpne nimekiri kinnitamata).
- **Tegime:** fotolt tuvastati Mean Well LDD-350LW (350 mA nimivool); Toomas teatas, et eraldiseisvas katses LED süttis. Tegelikku LED-i voolu ega pinget selles katses ei ole dokumenteeritud, täpne LED-i mudel kinnitamata. Teine M5Stack U023 olemas; GPIO7 valitud tagumise viigupesa kaudu, GPIO2/6 ja GPIO5 otstarve säilib. 
- **Otsus:** üks Atom ja kaks releed. UV draiveri toite lülitamine COM–NO kaudu on kavandatud, sest DIM lahtiselt aktiveerub ja 3,3 V HIGH ei ole garanteeritud. UV ja klapi impulsid testis vastastikku välistatud. Uued UV / STATUS vastused ja STOP mõlemale, väiketähed lubatud; UV 50–1000 ms kuivkatse piir. GPIO7 ühenduse ning relee boot/reset käitumise kontroll enne koormust.
- **Tarkvarakatse:** hosti C++11 imitatsiooni testid läbitud; PlatformIO build ja upload ning riistvaraline test kinnitamata. Uusi mõõteandmeid ei lisatud. [Püsivara ja katsejuhis](../src/relay_timer_test/README.md).
- **Edasi:** koormuseta pulse/UV/STOP test, COM–NO ja alglaadimise kontroll, UV LED nimivool ja kaitsekate, ajamõõtmine, silikooni sobivus ja pneumaatika.

### 20.12.2026 — solenoidi ja UV ühine kohalik juhtimisrakendus

- **Osalejad:** Toomas (riistvara kokkuvõte); tarkvaramuudatus tehtud ChatGPT abil. Füüsilise katse täpne osalejate nimekiri kinnitamata.
- **Teatatud riistvara seis:** üks AtomS3R, kaks M5Stack U023 releed, Crouzet 24 V klapp, Mean Well LDD-350LW (350 mA nimivool), 405 nm LED ja 24 V toide. Toomase kinnitusel mõlemad releed ja lamp töötasid. Püsivara laaditi PlatformIO kaudu lipuga `--no-stub`. Tihendamine, UV ajamõõtmine ja kaitsekatte kontroll on veel lahti. Uusi mõõteväärtusi ei esitatud.
- **Tarkvara:** `src/solenoid_control.py` toetab eraldi klapi- ja UV-impulsse, eelseadeid, mõlema väljundi tagasisidet, ühist STOP-i, jadaühenduse logi ning aja- ja ühendusevigade käsitlemist. Üle 1000 ms klapi test ja iga UV impulss vajavad ühekordset 15 s kinnitust. Firmware'i piirid 50–3000 / 50–1000 ms säilisid, automaatne väljalülitus jääb Atomile. Ei muudetud püsivara, MG400 ühendust ega serverit.
- **Tarkvaratest:** 23/23 hosti protokolli-, transpordi- ja juhtnuppude olekutesti (testandmed/imiteeritud jadaühendus), Python süntaks korras. Windowsi GUI ning füüsilise COM-pordi ja releede kooskatse kinnitamata; uusi füüsilisi mõõtmisi ei tehtud.
- **Edasi:** testida mõlema kanali vastuseid, STOP-i ja USB eemaldamist esmalt koormuseta ning UV-toide isoleeritud; pärast kaitsekatte ja kaitsemeetmete kontrolli UV ajamõõtmine. Pneumaatiline lekkekontroll ja ohutu vooluta olek jätkuvalt vajalikud.

### 20.12.2026 — kohaliku juhtimisrakenduse v1.1 parandus

- **Osalejad** — Toomas esitas COM6 logi. Tarkvaraparandus tehti ChatGPT abil.
- **Tähelepanek** — esialgse STATUS-käsu järel saabunud READY käivitas eksliku STOP-i. Jõudeoleku päringud blokeerisid ajutiselt nupud. Logis olid PULSE 100 ja UV 200 algus- ja lõputeated. Uusi füüsilisi mõõtmisi ei tehtud.
- **Muudatus** — ühendamisel aktsepteeritakse READY teadet kuni esimese olekukontrolli lõpuni. Pärast seda jääb taaskäivituse kaitse alles. Jõudeolekus päringuid ei saadeta. Kinnituskastid eemaldati, klapi jaoks piisab ühest klõpsust. UV impulss käivitub nupu vabastamisel pärast vähemalt 0,6 s allhoidmist. Impulsi lõpetab endiselt Atomi taimer.
- **Testid** — 30 hostitesti läbitud, sh COM6 sündmuste järjekord ja üks minut imiteeritud jõudeolekut. Järgmiseks kontrollida uut versiooni Windowsis koormuseta ja UV toide eraldatud. UV kaitsekatte kontroll ja ajamõõtmine on veel tegemata.

### 20.12.2026 — kohaliku juhtimisrakenduse v1.2

- **Osalejad** — Toomas täpsustas kasutusviisi. Muudatus tehti ChatGPT abil.
- **Juhtimine** — UV nupu allhoidmise nõue eemaldati. Üks klõps saadab ühe UV käsu. Lilla nupp näitab valitud kestust. Kestuse muutmine ei käivita lampi. Impulsi ajal on mõlemad käivitusnupud lukus. Atomi taimer ja ühine STOP jäid muutmata.
- **Kontroll** — 30 hostitesti läbitud, sh ühe klõpsu käsk, korduskäsu tõkestamine ja STOP. Uusi riistvaramõõtmisi ei tehtud.
- **Edasi** — kontrollida Windowsi rakendust esmalt eraldatud UV toitega. Enne lambi kasutamist kontrollida kaitsekatet ja kaitsevahendeid.
