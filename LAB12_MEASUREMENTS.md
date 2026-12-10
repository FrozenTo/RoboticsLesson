# Lab 1 & 2 — mõõtmiste ja tõendite tööplaan (05.12.2026)

Alus: KKallas ZIP (1), 04.12 õppejõu tagasiside, resolutsiooni konsultatsioon ja repo tegelikud andmed. [TODO](TODO.md) ja [tagasiside](TEACHER_FEEDBACK.md) jäävad tööde nimekirjaks. Siinsed CSV päised ei ole mõõtetulemused. Uued katsed lisada kuupäeva, osalejate, seadistuse ja toorandmeviitega; vanu mõõteandmeid ei kirjutata üle.

## 1. 3D printimine: üks füüsiline sessioon

- L1: prindi 0,2 mm/külg kuup; mõõda tegelik lõtk ja kas silinder pöörleb. 1,5 mm painduvat detaili katseta järkjärgult: elastne tagasitulek, jääv deformatsioon, murd; pastakahoidiku ohutu vedrutav Z käik. Lisa fotod, Fusion/STL/3MF paarid.
- L2: klaasi tegelik töömõõt 29,7 × 29,7 × 1,55 mm, pesa ~30,4 mm. Varasem 24 mm eeldus ei kehti. [Layout](3d-printing/lab2/docs/layout.md). Teiste pesade tegelikud mõõdud, lõtk ja sobivus tuleb kontrollida.
- [Kalibreerimise arhiiv](3d-printing/lab2/docs/grid_calibration_2026-12-05.json): neli punkti ja sobitusjääk 0,58 mm. Varunda kohaliku arvuti tegelik config/cells/sequences; ära kasuta arhiivi live-config'ina.
- Sõltumatu ruut: mõõda tooli keskpunkt samas koordinaatide süsteemis ja R-is, võrdle arvutatud XY-ga, kirjuta x/y viga ja eukleidiline viga. [Mall](3d-printing/lab2/docs/grid_verification_template.csv). Pinna Z on eraldi mõõtmine. Kinnita õpetaja ja rakenduse ruutude nimetuste vastavus füüsiliselt.
- [Refit 20](3d-printing/lab2/docs/refit_test.csv): algne 5 ringi × 4 klaasi; 06.12 tegelikult 10 × 2 ja 20/20 edukad tsüklid ([aruanne](3d-printing/lab2/docs/refit_test.md), asendusprotokolli sobivus õppejõuga kinnitada); sisend → mannekeen tööjaamas → ainult klaas uuesti tõsta → väljund. Liimi ei kasutata. Kõik neli etappi kirja jah/ei; kui eelnev etapp ebaõnnestub, hilisemad jäävad N/A, mitte õnnestunuks. Ringide vahel robot disabled, kõik hoidikud välja ja samasse ruutu tagasi, sama jada ilma ümberõpetuseta. Märgi nihkumine ja põhjus, mitte ainult õnnestunud read.
- [42 mm nihutus](3d-printing/lab2/docs/moved_holder_test.csv): 06.12 I2 → I3, jada I3 → H2 → E2 õnnestus. Arvutatud samm ≈ 41,689 mm, tegelik mõõteviga eraldi mõõtmata. [Tühi mall](3d-printing/lab2/docs/moved_holder_template.csv).
- Kaamerad: tööriista kaal enne/pärast kaamerat, kaabli vaba liikumine, post kõrgus ning pildi värin pikslites; märgi lahutus ja mõõtkava. Fotod reaalsest kinnitamisest.

## 2. Andmehõive: kasuta ühte kinnitatud katseseadistust

Enne ühendamist mõõda multimeetriga toore ja võimendatud väljundi kogu kavandatud vahemik. Atom ADC ≤ 3,3 V; toide välja juhtmete muutmisel. Teine ADC viik tuleb füüsiliselt ja dokumentatsiooniga kinnitada. Poolik haare tehakse laual, mitte tõstetud klaasiga. Ära tekita üleanduri lubatud rõhku ega ADC ülepinget; resolutsiooni konsultatsiooni süstla mahud vajavad rõhu/mahu ja surnud mahu kontrolli. Ärge järgige küllastuse tekitamise näidet piirväärtuste kontrollita.

- L1 100 Hz: [eraldi firmware ja logija](Data-Aq/lab2/src/atom_pressure_100hz/README.md); 10 s, 1000±5 lugemit kanali kohta, seadme aeg ja seq. Vana 1,35 Hz logi ei tõenda seda; 05.12 uuemad 100 Hz RAW/OPAMP andmed on [mõõteprotokollis](Data-Aq/lab3/docs/session_2026-12-05.md), sh kehtiva ja kehtetu rõhureferentsi eristus. Nõutud `t_ms,adc,p_kpa,pump` eksport tehakse ainult kinnitatud rõhu ja tegelikult logitud pumbaolekuga; tühja pump_state ei asendata nulliga.
- [ADC/multimeeter mall](Data-Aq/lab1/data/adc_multimeter_template.csv): kolm rõhuolukorda samal ajal, Vs, pinge erinevus ja suhteline viga; 2% kriteerium. Müra: stabiilsed pump OFF/ON lõigud, sample std LSB-des ja spekter; 50 Hz on 100 Hz Nyquisti piiril, vajab sobivat eraldi proovivõttu. Vähemalt kahe tipu allika väljalülitamise kontroll.
- [Pumba mall](Data-Aq/lab1/data/pump_template.csv): tegelik DO/mootori olek, mitte rõhust oletatud. 5 min tehase tark kast, ON/OFF rõhud, ON/OFF ajad ja starts/min. Oma kast sama kolmes olukorras: klaas, õhk, korgitud voolik; 10 haarde töötsükkel ning USB katkestuse kontroll. Tõrke korral pump peab jääma seisma; vana skripti 500 ms watchdog ei ole tõendatud. Enne katkestustesti kinnita ohutu väljalülitus kohapeal.
- L2 [100 Hz CSV](Data-Aq/lab2/src/capture_100hz.py) koos `trial_id,seq,config,t_ms`: 30 füüsilist impulssi, sama sündmuse raw/opamp proovid. `CONFIG DUAL` alles pärast teise ohutu ADC viigu kinnitamist. [Impulsiakende mall](Data-Aq/lab2/data/pulse_windows_template.csv): märgi iga katsenumbri jaoks sama ajabaasi baasjoone ja platoo algus/lõpp graafikult; SNR = 20 log10(|platoo keskmine − baasjoone keskmine| / platoo valimi standardhälve). Võrdle kPa ühikutes ja ühesuguse proovivõtu/akendega; puuduv paar, kalibreerimata rõhk või seq lünk on põhjus katse üle kontrollida, mitte asendada andmeid.
- Praktiline resolutsioon: **eraldi katse**, õpetaja 3 taset × 10 kordust, 5 Hz, hoia 10 s, vali igast katsest graafiku põhjal 5 s stabiilne osa. [Akende mall](Data-Aq/lab2/data/resolution_windows_template.csv) sisaldab kompressiooni, konfiguratsiooni, rõhureferentsi ja akent; rõhureferentsi päritolu `measured` (sõltumatu referents) või `model` (Boyle'i mudel, eeldused eraldi dokumenteeritud). Firmware'i enda ADC→kPa teisendus ei ole sõltumatu kalibratsioon. Arvuta korduste keskmiste standardhälve ADC ühikutes, kalibratsioonisamm Pa/ADC ning korrutis; erista kordustevahelist müra ja aknasisest müra. Mudelrõhuga on tulemus hinnang, mitte sõltumatu absoluutne täpsus. Ära kasuta konsultatsiooni näidisnumbreid pärisandmetena.
- L2 kolme rõhupunkti samaaegne sisend/väljund, võimendus ja sondi skaalad, toitepinge; [varasem arvutus](Data-Aq/lab2/docs/gain_review_2026-12-05.md). Täpsustatud gain 1,341 on mudel; 05.12 ostsilloskoobi ulatuste suhe u 1,362 on katseline hinnang. Võrdle pumba kolme hoidmisolukorda ja pooliku haarde eristamisaega toor- ning võimendatud signaaliga.

## 3. Nutikad lahendused

- L1 [10/10 katse](Nutilahendused/lab1/docs/pick_test.csv) on tehtud, 20% kiirust ei saa tagantjärele kinnitada. Lisa mõõdetud R, Z ja kiirus järgmises kontrollitud katses, kui vajalik. Kolm tähe demot ja mõõtmed, captive portal, pildi saatmine ja üleslaadimisaeg.
- [L1 latency.csv](Nutilahendused/lab1/docs/latency.csv): 30 nuppu; Atom saatis, jaam sai, esimene roboti käsk. Ühise kella puhul `clock_basis=common`, muidu `station_only` ning ainult jaama enda vahe usaldusväärne. Üks video annab eraldi vajutusest nähtava liikumiseni koguaja.
- L2 kõigepealt serveri testid ja firmware compile/flash; kohalik operaator valideerib päris tähe/preset töö lõpetamise enne remote lubamist. Ärge tagastage done ilma kinnitatud tegevuseta. L2 veeb ja Atom eraldi, kaamerad labori kohalikul jaamal.
- [L2 latency](Nutilahendused/lab2/docs/remote_latency.csv): 30 sõnumit 1 s ja 30 sõnumit 5 s küsimisvahega (õpetaja 04.12 täpsustus), fikseeri poll ja kaamerate olek (none/usb/tool/both); võrdle sama tööd eri kaamerakoormusega. Sama video SEND ja esimene nähtav liikumine; ms = (motion_frame − send_frame) × 1000 / tegelik FPS. Videokaader mõõdab kogu viidet, mitte eraldi võrguhüpet. Katse tulemus success/refused/failed; puuduvat liikumist ei loeta nullviiteks. Arvuta keskmine ja max, arvutuslik poll/h = 3600/T (päris poll count eraldi).
- [Kaamera mõõtmised](Nutilahendused/lab2/docs/camera_measurements.csv): kummagi pildi resolutsioon, kaadrid ja vastuvõetud baidid tegeliku mõõteaja jooksul; FPS = frames / seconds, Mbit/s = bytes × 8 / seconds / 1e6. Viide sama video sündmuse ja kuvatud sündmuse kaadrivahega. Pane mõlema sama hetke pildid juurde.
- [Katkestuskatse](Nutilahendused/lab2/docs/disconnect_tests.csv): 3 korda alles pärast kohaliku ohutu töö valideerimist, WAN katkeb, kohalik töö lõpetab, vastus saadetakse uuesti ühenduse taastumisel, liikumist ei dubleerita. Lisaks aegunud/lubamatu töö ja Atom unplug; taastamise aeg eraldi. Füüsiline hädastopp ja üks operaator; tarkvaraline stop ei asenda seda.

## 4. Esitamine

Iga mõõtmata arvu juurde õpetaja kolm rida: miks, mida näitaks, mida teame selle asemel (arvutus märgitud). README, CSV, pilt, päevik ja checklist viitavad samale tõendile. Ära märgi mallide loomist füüsilise katsena. Kuus tagi kontrollida pärast parandusi ning teavitada õppejõudu. 

## 5. Andmeanalüüs arvutis (ilma riistvarata)

[tools/lab12_metrics.py](tools/lab12_metrics.py) loeb CSV-d, ei ühendu robotiga ega muuda algandmeid. Python 3 standardteek. Käivita repo juurkaustas pärast päris andmete kogumist:

```powershell
python tools/lab12_metrics.py timing Data-Aq/lab2/data/raw_10s.csv
python tools/lab12_metrics.py pulse Data-Aq/lab2/data/paired_pulses.csv --windows Data-Aq/lab2/data/pulse_windows.csv
python tools/lab12_metrics.py resolution Data-Aq/lab2/data/resolution_5hz.csv --windows Data-Aq/lab2/data/resolution_windows.csv
python tools/lab12_metrics.py pump Data-Aq/lab1/data/smart_box_01.csv
python tools/lab12_metrics.py latency Nutilahendused/lab1/docs/latency.csv
python tools/lab12_metrics.py remote Nutilahendused/lab2/docs/remote_latency.csv
python tools/lab12_metrics.py refit 3d-printing/lab2/docs/refit_test.csv --rounds 10 --glasses-per-round 2
```

Näidisfailinimed raw_10s, paired_pulses, resolution_5hz ja smart_box_01 **ei ole veel olemasolevad mõõtmised**. Kopeeri mall vajadusel uue katsenime alla. Pulse vajab `capture_100hz.py` CSV formaati, unikaalset trial_id iga füüsilise impulsi kohta ja sama seq/t_ms mõlemal kanalil. Akna lõpuaeg ei kuulu aknasse. Resolutsioon vajab 5 Hz mõõtmisi veergudega `trial_id,config,t_ms,adc`; 100 Hz püsivara ei ole siin muudetud 5 Hz püsivaraks. Vajadusel eraldi logija või dokumenteeritud tegelike proovide valik; skript ei genereeri aegu. Kogu katseseeria ühes CSV-s sama päise all. Võrdle ainult ühesuguse rõhureferentsi (gauge/absolute) ja kindla katseseadistusega andmeid.

Tulemused JSON kujul stdout-i; `null` tähendab arvutamata väärtust, mitte 0. Tühjast failist ei arvutata statistikat. `refit` annab ka pooleli oleva 20-realise malli puhul lõpetatud/mõõtmata katsete arvu. Kontrolli arvutus ja sisend graafikul enne hindamise tõendina kasutamist. 100 Hz ajastuse 9–11 ms piir on skripti konservatiivne kvaliteedikontroll, mitte täiendav õpetaja hindamiskriteerium. Spektrid/FFT, müratippude allikakontroll, osalise haarde eristamiskriteerium ja kaamera füüsiline viide vajavad jätkuvalt tegelikke katseid ning eraldi analüüsi.

Offline testid: `python -m unittest discover -s tools -p test_lab12_metrics.py -v`. 05.12.2026 käivitati 7 sünteetilist unit-testi, kõik läbisid; lähtekoodi Git blob kontrolliti testitud koopia vastu. Need ei ole laboritulemused, Flask testid ega MG400/Atom riistvaratest.


06.12: refit CSV kajastab tegelikku 10 × 2 katset. Analüüsija vaikimisi protokoll jääb 5 × 4; kasuta tegeliku faili jaoks ülal toodud argumente. Lisatud uus unit-test; selle muudatuse järel testikomplekti ei käivitatud.


06.12 sõltumatu E3 mõõtmine: [CSV](3d-printing/lab2/docs/grid_verification.csv), XY viga 1,51 mm. See oli varasema mudeli kontroll; 08.12 lõplik 8 referentsi kalibreerimine, XY kontrollid ja pinna Z on [uuemas protokollis](3d-printing/lab2/docs/grid_reconciliation.md).
