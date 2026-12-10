## 03.10.2026 — kasutaja ja GitHub Copilot

### Tegime
- Lisati AtomS3R-i USB-seriali `GET_CHAR` päring ja `CHAR=<täht>` vastus.
- Valitud täht salvestatakse Preferences-i, et säiliks taaskäivituse järel.
- MG400 joonistusloogika loeb tähe COM4 kaudu ning genereerib 20 mm 5x7 joonglüüfi.
- Seriali tööriistade vaikimisi port ühtlustati COM4-ga.

### Juhtus
- PlatformIO firmware build õnnestus.
- Host-side seriali ja A-Z geomeetria testid läbivad.
- Windowsis tuvastati Atom USB Serial Device nimega COM4.
- Firmware'i ei laaditud AtomS3R-i; olemasolev firmware ei salvesta senist valitud tähte.

### Otsustasime, ja miks
- Firmware'i upload vajab eraldi kinnitust, sest see taaskäivitab Atomi ning senist valikut ei saa vana firmware'iga lugeda.
- Host loeb ekraani valiku enne MG400-iga ühendamist; seriali päringu viga peatab liikumise.

### Lahti järgmiseks korraks
- Kinnitada firmware'i upload. Esimese uue firmware käivituse vaikevalik on A, kui Preferences-is pole varem salvestatud tähte.
- Pärast uploadi kontrollida `GET_CHAR` vastust ja seejärel joonistada Atomil kuvatav täht.

### Lisandus 03.10.2026
- Pärast kasutaja kinnitust laaditi uus firmware COM4 kaudu edukalt üles; esimesel katsel flashi kontroll ebaõnnestus, korduskatsel hash kontroll õnnestus.
- Uus firmware käivitus vaikevalikuga A; varasemat RAM-is olnud tähte vana firmware ei säilitanud.
- Kaks hosti `GET_CHAR` päringut ei saanud vastust; live joonistamist ei alustatud.
- PlatformIO serial monitor näitas `CHAR=` teateid nupuvajutustel; pärast hosti päringu korduskatseid luges PC ekraanilt tähe `H`.
- H 20 mm offline SVG eelvaade jäi mõõdetud paberiala sisse; robotile H liikumiskäsku ei saadetud.
- Täielik Python testikomplekt: 24 testi läbis.

### Lahti järgmiseks korraks
- Testida uut pika vajutuse `PRINT=<täht>` sündmust COM4 kaudu ning kinnitada joonistuse käivitumine MG400-il.

### Lisandus 03.10.2026 — print-nupu protokoll
- Pikk vajutus ei vali enam juhuslikku tähte; see saadab ekraanil oleva tähe `PRINT=<täht>` sündmusena.
- Host kuulab sündmust, kontrollib web-ühenduse vabastamist, teeb IK ja pen-up eelkatsed ning käivitab seejärel sama tähe joonistuse.
- Firmware build ja upload COM4 kaudu õnnestusid; flashi hashid verifitseeriti.
- Pärast uploadi hosti `GET_CHAR` kontroll ebaõnnestus Windowsi COM4 `ClearCommError` / `PermissionError` veaga; pika vajutuse `PRINT=` sündmust pole veel riistvaral kontrollitud.
- MG400 joonistust ei käivitatud.

### Lisandus 03.10.2026 — COM4 taaskontroll
- Pärast AtomS3R-i lühikest resetti hosti `GET_CHAR` päring õnnestus; ekraanitäht oli `H`.
- `PRINT=` pika vajutuse sündmust ja MG400 joonistust pole veel käivitatud.

### Lisandus 03.10.2026 — pika vajutuse joonistustest
- Host listener sai Atomilt `PRINT=K`; sündmuse hetkel valitud täht oli K, mitte varasemalt loetud H.
- IK ja pen-up eelkatsed läbisid; MG400 joonistas 20 mm K-tähe ning tõstis pliiatsi Z=-188 mm kõrgusele.
- Lõppolek: robot ENABLED (idle), feedback korras, viga puudub.

### Lisandus 03.10.2026 — kirjavormi parandus
- Triibulised rasterread asendati A-Z ühendatud keskjoone radadega.
- Iga SVG rada on pidev pliiatsi all; pliiats tõstetakse ainult eraldi radade vahel.
- K eelvaade sisaldab kahte rada ja jääb 20 mm suuruse sisse.
- Pärast parandust tuli Atomilt `PRINT=M`; 8-segmendiline pen-up eelkatse läbis ja MG400 joonistas ühe pideva 20 mm M-keskjoone.

### Lisandus 03.10.2026 — tähtede järjestikune paigutus
- Listener jääb tööle järjestikusteks `PRINT=` sündmusteks.
- Iga valmis tähe järel nihkub järgmine paigutus robot +Y suunas 20 mm; paberi serva ületav täht peatab jada enne liikumist.
- Järgmine positsioon salvestatakse `letter_cursor.json` faili; uue paberi korral saab alustada keskelt `--reset-cursor` võtmega.
- Täielik testikomplekt: 28 testi läbis.

### Lisandus 03.10.2026 — TCP preset ja numbrirežiim
- TCP stardipose preset salvestati faili `robot_start_pose.json`: X=181.12, Y=-225.14, Z=-188.00, R=17.58. Paberi mõõteala ei muudetud.
- Atomi ühe vajutusega liigub valik aktiivses tähestikus, topeltvajutusega vahetub A-Z ja 0-9 režiim ning pika vajutusega saadetakse `PRINT=<sümbol>`.
- Host lisas 0-9 keskjoone glyphid ja seriali parseri toe numbritele.
- PlatformIO build õnnestus; pärast kinnitust laeti uus firmware COM4 kaudu üles ja flashi hashid kontrolliti.
- Pärast rebooti vastas COM4 päringule `GET_CHAR`; valik oli F. Robotile liikumiskäsku ei saadetud.
- Selle paberi järgmine salvestatud kirjutuspositsioon on M-tähest 20 mm paremal.

### Lisandus 03.10.2026 — paberi alguspunkti määramine
- Kasutaja kinnitas, et X=181.12, Y=-225.14 kirjeldab pen-tipi paberi algusnurgas; laius kulgeb +Y suunas 260 mm ja kõrgus +X suunas 123 mm.
- Varasemad koodipiirid X=260..383, Y=-123..137 säilitati selles logis; drawer piirid muudeti uuele kasutaja kinnitatud alguspunktile mõõtmeid säilitades.
- Kirjutuskursor lähtestati 0 mm nihkele uuest paberi algusnurgast.

### Lisandus 03.10.2026 — alguspunkti uuendus
- Kasutaja määras uueks paberi algusnurgaks pen-tip pose X=261.51, Y=-153.01, Z=-188.00, R=-162.37.
- Drawer piirid nihutati sinna, säilitades +Y suunas 260 mm laiuse, +X suunas 123 mm kõrguse ja Z=-198 mm kontaktpinna.
- `robot_start_pose.json` uuendati ning `letter_cursor.json` algusnihe on 0 mm.

## 24.10.26 — kasutaja ja Codex

### Tegime
- Loodi Labori 2 dokument `lab2/README.md` Falstadi simulatsiooni arengu kirjeldamiseks.
- Kasutaja esitatud algsed kuvatõmmised salvestati kausta `lab2/docs/images/`: esmalt maksimaalne puhumine, seejärel maksimaalne imemine.

### Juhtus
- Puhumise kuvatõmmisel on sisend 2,3 V ja väljund 3,3 V; imemise kuvatõmmisel on sisend 345 mV ja väljund 200,4 mV.
- Dokumenteeriti kuvatõmmistel näidatud simulatsiooniväärtused. Füüsilise skeemi mõõtmisi selles töös ei tehtud.

### Otsustasime, ja miks
- Pildid on eraldi failid ja kuvatakse Labori 2 README-s koos pealdistega, et simulatsiooni mõlemad olekud oleksid võrreldavad.

### Lahti järgmiseks korraks
- Lisada kuvatõmmistele vastava Falstadi skeemi jagamislink või eksporditud lähtefail.

### Lisandus 24.10.26 — Labori 2 tööjuhend
- Kasutaja esitatud `Smart Solutions [Lab 2] EST.md` lisati faili `lab2/README.md` täieliku tööjuhendina.
- Senised Falstadi märkmed ja mõlema kuvatõmmise lingid säilitati README lõpus.
- Sama töösessiooni käigus lisati Andmehõive tööjuhend faili `../Data-Aq/lab2/README.md`.
- Tööjuhendite ülesandeid selles töös ei täidetud; uusi riistvaramõõtmisi ei tehtud.


## 23.11.26 — kasutaja ja Codex

### Tegime
- Ehitati `lab1/sketch_sep12a` olemasolev püsivara PlatformIO keskkonnas `m5stack-atoms3r` ja laaditi Atomile pordi COM6 kaudu.

### Juhtus
- Build õnnestus: RAM 22792 baiti, programm 525225 baiti.
- PlatformIO esptool 4.5.1 upload ebaõnnestus kahel korral veaga `Unable to verify flash chip connection (No serial data received.)`.
- Esptool 4.11.0 ja `--no-stub` abil õnnestus samade build-failide üleslaadimine; kõigi nelja flash-pildi hashid kontrolliti.
- Pärast resetti saabus COM6 kaudu 115200 baud juures püsivara serial-väljund. Näidud sisaldasid `P_abs=-28.7..-28.2 kPa` ja `Air=LOW`; need ei kinnita rõhuanduri mõõtmise korrektsust.

### Otsustasime, ja miks
- Kasutati ROM-bootloaderit, sest flashi lugemine ilma upload-stubita õnnestus. Püsivara lähtekoodi ja projektiseadeid selles töös ei muudetud.

### Lahti järgmiseks korraks
- Kontrollida ekraani ja nupu tööd ning rõhuanduri ühendust ja näite. MG400 liikumist selles töös ei testitud.

### Eraldi latentsuskatse 23.11 (taastatud 10.12)
- 23.11.2026: 32 vajutust, neist 30 täielikku kolme ajatempliga tõstetud pliiatsi katset. Atom→jaam keskmine 4,566 ms, max 5,118 ms; jaam→esimene robotikäsk 18,116 ms, max 37,342 ms; kokku 22,682 ms, max 41,732 ms. Kellade sünkroniseerimise hinnanguline määramatus ±0,656 ms.
- [Algne CSV](lab1/docs/latency.csv), [arvutused](lab1/docs/latency.md). Katse oli tõstetud pliiatsiga, mitte tähe joonistamise kestuse mõõtmine.

## 04.12.2026 — kohal: Daniel (ja Toomas kaugelt)

### Tegime
- Paigaldasime `Narva-VPN3` (`143.198.250.135` / `narva3.roboarena.org`) dropletile Labor 2 Postkontori serveri (`Nutilahendused/lab2/server/server.py`, Gunicorn `127.0.0.1:8765`, SQLite, HTTP Basic Auth, `X-Atom-Key`, tööde lubamisnimekiri, 120 s aegumine, 30 s Atomi vaikuse tuvastus).
- Avasime UFW-s pordid `80/tcp` ja `443/tcp` (lisaks `22/tcp`), seadistasime `nginx` pöördproksi ja võtsime `certbot 2.9.0` abil Let's Encrypt ECDSA HTTPS sertifikaadi (`https://narva3.roboarena.org`, kehtib kuni `2027-03-04`).
- Varundasime AtomS3R eelmise 8 MB flashi (`esptool v5.7.0`, `atoms3r_backup.bin`), kompileerisime ja laadisime peale Labor 2 püsivara (`Nutilahendused/lab2/firmware/`, ISRG Root X1 TLS kontroll, ühtne seadete/testi leht, rõhuanduri ADC/mV/kPa test, `GET_CHAR`/`CHAR=`/`PRINT=` ühilduvus).
- Ühendasime AtomS3R `NK-009` 2,4 GHz mobiilse hotspoti (`192.168.137.72`) ja USB pordi `COM5` külge; testisime telefonist mobiilse andmesidega (WiFi väljas) `https://narva3.roboarena.org` lehte, pildi saatmist ja `atom_bridge.py --dry-run` käivitust.

### Juhtus (numbrid)
- `narva3.roboarena.org` A-kirje viitas `174.138.3.104` (sama masina `eth0` avalik IP, Reserved IP `143.198.250.135`).
- Esimese pilditesti (töö `#3`, `1921×2048` progressiivne JPEG, `223 KB`) ajal vastas Atom `"done"`, kuid ekraanil pilti ei ilmunud — põhjus: `M5GFX` `tjpgd` dekooder ei toeta progressiivset JPEG-i ega nii suurt faili. Lisasime serverisse `Pillow` teisenduse `128×128` baseline JPEG-iks (~5 KB); töö `#4` ja `#7` kuvasid pildi AtomS3R ekraanil korrektselt.
- AtomS3R tegi üle 285 eduka HTTPS postilkäigu (`poll_count: 285`, 5 s intervall, `online: true`).
- Kuivtest (`--dry-run`) töötas töödega `#5` (`letter K`) ja `#6` (`letter P`), kuid päris MG400 tähejoonistamist silla kaudu veel ei käivitatud.

### Otsustasime, ja miks
- Hoidsime kaamerad ja `mg400_grid_website_v19` ainult labori arvutis `NK-009` (mitte dropletis), vastavalt Labor 2 ohutusreeglile.
- Hoidsime paroolid ja `X-Atom-Key` ainult dropleti `.env` failis (`chmod 600`) ja Atomi NVS-is, mitte GitHubis.

### Lahti järgmiseks korraks
- Ühendada L1 tähejoonistaja `atom_bridge.py` külge, täita `data/sequences.json`, mõõta latentsused (1 s ja 5 s) ja kaamerate viide/FPS/ribalaius, teha katkestustestid.

## 05.12.2026 — kohal: Daniel (õppejõu tagasiside parandused)

### Tegime
- Parandasime õppejõu tagasiside (`teacher notes/Kiired parandused, Labor 1 ja 2.pdf`) põhjal `Nutilahendused` L1 ja L2 puudused:
  - `atom_bridge.py` ei vasta enam `letter` tööle võltsilt `"done"` ilma robotit liigutamata (tagastab live-režiimis ausalt `"refused"`).
  - AtomS3R püsivaras kontrollitakse `drawPng`/`drawJpg` tegelikku tagastusväärtust, lisati Atomi lehele HTTP Basic Auth parool ja eemaldati koodist kõvakodeeritud AP parool `atoms3r123` (asendati eFuse MAC-põhise seadmepõhise vaikeparooliga).
  - Uuendati `droplet_setup.md` (Nginx, HTTPS, avatud pordid `22/80/443`, ühtne DNS `narva3.roboarena.org`), parandati L1 arvuti IP lahknevus (`192.168.1.1` → `192.168.1.50`), lisati `bom.md` (L1 ja L2), L2 `safety_agreement.md`, `postkontor_chain.drawio`, ning täideti L1/L2 README-de „KAARDISTA ISE” ja mõõtmata numbrite 3-realised selgitused.
  - Eemaldati vana ühildumatu haru `smart-lab2-postoffice`.

### Märkus Labor 1 kohta
- Labor 1 captive portal, `latency.csv` ja `pick_test.csv` tulemused jäid Labor 1 ajal mõõtmata/tegemata; nende 3-realised selgitused lisati `Nutilahendused/lab1/README.md` faili ning `First diagram.drawio` lahknevus (WiFi vs USB serial) dokumenteeriti ausalt.


## 05.12.2026 — kohal: Toomas (teised kohalolijad kinnitamata)

- Tegime: klaasi üleviimise katse I3 ja J3 vahel; esialgu robot ei tabanud õigesti, seejärel rakendasime nelja punkti kalibreerimise ja muutsime klaasi Z väärtuseks −151,1 mm.
- Juhtus: pärast parandust õnnestusid kõik 10 tõstmist ja asetust (10/10). [CSV](lab1/docs/pick_test.csv), [kalibreerimine](../3d-printing/lab2/docs/grid_reconciliation.md).
- Otsustasime: kasutame tegelikult mõõdetud ruudustikku, mitte varasema malli koordinaate.
- Lahti: kiirus, R, lähenemis-Z ja täpne suund jäid selles katses logimata; 20 klaasi refit-katse eraldi.

## 05.12.2026 — dokumentide ja lähtekoodi järelkontroll (ChatGPT)
- Säilitatud meeskonna uus 10/10 üleviimise katse ja 4 punkti kalibreerimine. L1 USB skeem parandatud; K/M tõendid, A koodipunktid, kanal, Atomi lehe piirang, pick ja latentsuse seis dokumenteeritud.
- L2 lähtekood: TTL kontroll enne tööd, kaug PRINT eemaldatud, veebiparooli muutmine; serveris busy/JSON/terminalseisundi kontroll ja idempotentne tulemuse retry. Sild keeldub kaugliikumisest kuni kohapealne valideerimine; dry-run ei ole done.
- Lisatud offline testid ja teoreetiline polli võrdlus. Flask puudub siin keskkonnas, testid käivitamata; ei ole kompileeritud, flashitud, deploy'tud ega robotit liigutatud. Päris latentsus, kaamerad, katkestused ja liikumise integratsioon lahti.


**10.12.2026 — kohaliku varukoopia taastamine:** 23.11 püsivara sissekanne ja latentsuse CSV taastati; 05.12 varasem märge mõõtmata latentsusest põhines tollal GitHubis nähtaval tühjal failil.

## 10.12.2026 — latentsuse lähtekoodi taastamine (kasutaja ja Codex)

### Tegime
- Taastasime [23.11 latentsuskomplekti](../MG400%20python%20apps/Atom_MG400_Latency_Kit/README.md) taastepaketist ning kontrollisime failide SHA-256 väärtusi. Rakendus asub olemasoleva kirjutaja kõrval; katseaegne püsivara on eraldi arhiivis `firmware/main_2026-11-23.cpp`.

### Juhtus
- Taastati varasema katse lähtekood ja juhend, mitte uus mõõteseeria. [23.11 latentsuse CSV ja analüüs](lab1/docs/latency.md) ning varasemad novembri ja detsembri päevikukirjed säilitati.

### Otsustasime, ja miks
- Aktiivset püsivara ja olemasolevaid kirjutajamooduleid ei asendatud; robotirakendusi ei käivitatud ega püsivara üles laaditud. Algse juhendi teed ja COM6 seadistus on ajaloolised.

### Lahti järgmiseks korraks
- Enne võimalikku uut katset kontrollida tegelikku tööala, ühendusi ja püsivara ühilduvust. Taastamine ei kinnita uusi riistvaratulemusi; esitamise tage selles töös ei muudeta.
