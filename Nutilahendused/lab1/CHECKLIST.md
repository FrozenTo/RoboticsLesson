# Nutikad Lahendused — Labor 1 checklist

## 1. Repo ja ettevalmistus

- [ ] Loo kaust `smart-solutions/lab1/`
- [x] Kopeeri labori ülesanne faili `README.md`
- [ ] Loo kaust `src/`
- [ ] Loo kaust `firmware/`
- [x] Loo kaust `data/`
- [x] Loo kaust `docs/`
- [ ] Kontrolli ja uuenda repo juurkaustas `AGENTS.md`
- [x] Loo `CHECKLIST.md`
- [/] Alusta arenduspäevikut
- [x] Pane kirja meeskonnaliikmed
- [x] Tee esialgne draw.io skeem kogu süsteemist

---

## 2. Tellimus — `docs/bom.md`

**Tähtaeg: 22.09.2026**

- [ ] Vaata üle, millised vajalikud osad on juba olemas
- [ ] Kontrolli, kas sülearvutil on Ethernet-port
- [ ] Vajadusel lisa USB-C → Ethernet adapter
- [ ] Kontrolli LAN-kaabli olemasolu
- [ ] Kontrolli USB-C kaablite olemasolu
- [ ] Kontrolli markeri/pastaka olemasolu
- [ ] Kontrolli paberi olemasolu
- [ ] Kontrolli maalriteibi olemasolu
- [ ] Kontrolli AtomS3 jaoks vajalikke lisatarvikuid
- [ ] Pane puuduvad komponendid faili `docs/bom.md`
- [ ] Lisa iga komponendi juurde põhjendus, miks seda vaja on

---

# ROBOT

## 3. MG400 võrguühendus

- [ ] Ühenda MG400 LAN-kaabliga arvutiga
- [ ] Kontrolli roboti aadressi: `192.168.1.6`
- [ ] Seadista arvuti Ethernet-adapter:
  - [ ] IP: `192.168.1.50`
  - [ ] Mask: `255.255.255.0`
  - [ ] Gateway: tühi
- [ ] Testi ühendust käsuga `ping 192.168.1.6`
- [ ] Pane aadressiplaan dokumentatsiooni
- [ ] Pane kirja kasutatud Ethernet-liides

---

## 4. MG400 baaspakett

- [ ] Laadi/klooni `KKallas/mg400-base`
- [ ] Kontrolli baaspaketi README-d
- [ ] Loo Python virtual environment
- [ ] Installi vajalikud Python paketid
- [ ] Käivita `mg400 status`
- [ ] Kontrolli, et roboti režiim kuvatakse
- [ ] Kontrolli, et roboti praegune asend kuvatakse
- [ ] Käivita `mg400 serve`
- [ ] Ava MG400 veebiliides
- [ ] Ühenda robot veebiliidesest
- [ ] Luba robot veebiliidesest
- [ ] Testi X liikumist
- [ ] Testi Y liikumist
- [ ] Testi Z liikumist
- [ ] Testi R liikumist
- [ ] Testi salvestatud asendeid
- [ ] Esimesed liikumised tee 20% kiirusega

---

## 5. MG400 pordid

- [ ] Kontrolli porti `29999`
- [ ] Kontrolli porti `30003`
- [ ] Kontrolli porti `30004`
- [ ] Pane dokumentatsiooni:
  - [ ] `29999` — käsud / dashboard
  - [ ] `30003` — liikumiskäsud
  - [ ] `30004` — tagasiside
- [ ] Kontrolli, et robotile saadab liikumiskäske korraga ainult üks programm

---

## 6. Pump

Baaspaketi eeldus:

- `DO2` — imemine
- `DO1` — puhumine

Kontrollida enne kasutamist.

- [ ] Leia pumbakasti dokumentatsioon
- [ ] Kontrolli pumbakasti ühendusi
- [ ] Kontrolli DO1 multimeetriga
- [ ] Kontrolli DO2 multimeetriga
- [x] Tuvasta, milline DO juhib imemist
- [x] Tuvasta, milline DO juhib puhumist
- [ ] Testi imemist käsurealt
- [ ] Testi puhumist käsurealt
- [x] Pane õiged DO-numbrid dokumentatsiooni
- [x] Kirjelda, kuidas DO-numbrid üle kontrolliti
- [ ] Märgi üles, kui baaspaketi eeldus oli vale

---

## 7. MG400 neli asendit

Õpeta robotile:

- [ ] `above_source`
- [ ] `source`
- [ ] `above_finished`
- [ ] `finished`

Seejärel:

- [ ] Kontrolli iga positsiooni X
- [ ] Kontrolli iga positsiooni Y
- [ ] Kontrolli iga positsiooni Z
- [ ] Kontrolli iga positsiooni R
- [x] Salvesta positsioonid faili `data/positions.json`
- [ ] Kontrolli, et positsioonid laaditakse failist õigesti

---

## 8. Pick-and-place test

Robot peab tõstma detaili allikast valmis pessa 10 korda järjest.

- [x] Test 1
- [x] Test 2
- [x] Test 3
- [x] Test 4
- [x] Test 5
- [x] Test 6
- [x] Test 7
- [x] Test 8
- [x] Test 9
- [x] Test 10
- [x] Salvesta tulemused faili `docs/pick_test.csv`
- [x] Märgi iga testi juurde, kas detail tõsteti
- [x] Märgi iga testi juurde, kas detail asetati õigesti
- [x] Lisa vajadusel märkus

---

## 9. MG400 baaspaketi kontroll

- [ ] Kontrolli, kas README juhised töötasid
- [ ] Kontrolli, kas IP-aadressid olid õiged
- [ ] Kontrolli, kas pumba DO-numbrid olid õiged
- [ ] Kontrolli, kas midagi oli puudu
- [ ] Pane leitud probleemid arenduspäevikusse
- [ ] Paranda vajadusel baaspaketti
- [ ] Tee vajadusel Pull Request õppejõu repole

---

# EKRAAN / ATOMS3

## 10. AtomS3 PlatformIO projekt

- [ ] Ava `ESP32-Image-Server`
- [ ] Ava projekt VS Code'is
- [ ] Ava PlatformIO
- [ ] Kontrolli board: `m5stack-atoms3`
- [ ] Kontrolli M5Unified kasutamist
- [ ] Ühenda AtomS3 USB-C-ga
- [x] Buildi projekt
- [x] Laadi firmware AtomS3-le
- [ ] Ava Serial Monitor
- [ ] Sea Serial Monitor kiiruseks `115200`
- [ ] Kontrolli, et AtomS3 käivitub õigesti
- [ ] Pane kirja firmware laadimise sammud
- [ ] Mõõda firmware laadimise aeg

---

## 11. AtomS3 WiFi

- [ ] Kontrolli, et AtomS3 teeb oma WiFi võrgu
- [ ] Pane kirja WiFi võrgu nimi
- [ ] Pane kirja WiFi parool
- [ ] Ühenda telefon AtomS3 WiFi-ga
- [ ] Kontrolli Atomi aadressi `192.168.4.1`
- [ ] Ava Atomi veebileht
- [ ] Pane lehe URL dokumentatsiooni
- [ ] Kontrolli, et veebileht töötab telefonist

---

## 12. Pildi saatmine ekraanile

- [ ] Ava AtomS3 veebileht
- [ ] Vali testpilt
- [ ] Crop'i pilt 128 × 128 suuruseks
- [ ] Saada pilt AtomS3-le
- [ ] Kontrolli, et pilt ilmub AtomS3 ekraanile
- [ ] Mõõda ühe 128 × 128 pildi saatmise aeg
- [ ] Pane mõõdetud aeg dokumentatsiooni

---

## 13. Captive portal

Eesmärk: pärast Atomi WiFi-ga liitumist peab veebileht avanema automaatselt.

- [ ] Lisa DNS-server
- [ ] Suuna DNS-päringud Atomi aadressile
- [ ] Kontrolli captive portalit Androidiga
- [ ] Logi Androidi kontrollaadressid
- [ ] Kontrolli captive portalit iPhone'iga, kui võimalik
- [ ] Logi iPhone'i kontrollaadressid
- [ ] Kontrolli, et telefon avab lehe ise
- [ ] Kontrolli, et kasutaja ei pea sisestama `192.168.4.1`
- [ ] Pane kontrollaadressid dokumentatsiooni

---

## 14. AtomS3 seadete ja testide leht

Lisa samale olemasolevale veebilehele seadete/testide osa.

- [ ] WiFi võrgu nime seadistus
- [ ] WiFi parooli seadistus
- [ ] Jaama aadressi seadistus
- [ ] Testinupp
- [ ] Testinupp kuvab AtomS3 ekraanil oleku
- [ ] Kontrolli, et seadete osa töötab
- [ ] Kontrolli, et hiljem saab samale lehele lisada uusi seadmeid
- [ ] Dokumenteeri leht failis `docs/atom_page.md`

Tulevaste laborite jaoks peab leht võimaldama juurde lisada:

- [ ] rõhuanduri
- [ ] UART-i
- [ ] klapi
- [ ] LED-i

---

# TÄHT

## 15. Tähe kommunikatsioonikanal

Lepi Andmehõive osaga kokku, kuidas täht AtomS3-st jaama jõuab.

- [ ] Vali kommunikatsioonimeetod
- [ ] Otsusta, kas jaam küsib Atomilt uut tähte
- [ ] Või otsusta, kas Atom saadab tähe ise jaamale
- [ ] Pane paika jaama IP-aadress
- [ ] Pane paika kasutatav port
- [ ] Pane paika HTTP endpoint, kui kasutatakse HTTP-d
- [ ] Pane paika JSON formaat

Näide:

```json
{"letter":"A"}
```

- [ ] Dokumenteeri lahendus failis `docs/letter_channel.md`

---

## 16. Jaama Python programm

Jaam = sülearvuti, mis ühendab AtomS3 ja MG400.

- [ ] Loo jaama kood kausta `src/`
- [ ] Jaam saab AtomS3-st tähe
- [ ] Jaam loeb JSON-ist välja `letter`
- [x] Jaam lisab vastuvõtmisele ajatempli
- [ ] Kontrolli, kas robot on ühendatud
- [ ] Kontrolli, kas robot on lubatud
- [ ] Kui robot ei ole valmis, ära liiguta robotit
- [ ] Näita kasutajale põhjust, miks robot ei liigu
- [ ] Leia saadud tähele vastav punktide nimekiri
- [ ] Teisenda punktid MG400 liikumiskäskudeks
- [ ] Saada esimene liikumiskäsk robotile

---

## 17. Tähtede trajektoorid

Valmista vähemalt kolm tähte.

- [ ] Täht 1: __________
- [ ] Täht 2: __________
- [ ] Täht 3: __________
- [ ] Defineeri iga täht punktide nimekirjana
- [ ] Määra, millal pliiats on üleval
- [ ] Määra, millal pliiats on all
- [ ] Määra pliiatsi kirjutamise Z
- [ ] Pane tähepunktid faili `docs/letters.md`
- [ ] Pane pliiatsi Z faili `docs/letters.md`
- [ ] Pane kavandatud tähe suurus faili `docs/letters.md`

---

## 18. Esimesed joonistamistestid

Iga uue tähe esimene test:

- [ ] Robot 20% kiirusel
- [ ] Hädastopp käeulatuses
- [ ] Pliiats vähemalt 20 mm paberist kõrgemal
- [ ] Robot teeb trajektoori õhus
- [ ] Kontrolli X-suunalist liikumist
- [ ] Kontrolli Y-suunalist liikumist
- [ ] Kontrolli joonte järjekorda
- [ ] Kontrolli pliiatsi üles/alla loogikat
- [ ] Alles pärast õhutesti vii pliiats paberile

---

## 19. Markeri/pastakahoidiku test

Enne 3D-prinditud hoidiku valmimist:

- [ ] Kinnita marker turvaliselt flantsi külge
- [ ] Leia sobiv kirjutamise Z
- [ ] Testi joonistamist

Kui 3D-printimise hoidik on valmis:

- [ ] Paigalda 3D-prinditud pastakahoidik
- [ ] Kontrolli kinnitust
- [ ] Leia uus kirjutamise Z
- [ ] Kontrolli hoidiku järeleandmist
- [ ] Testi trajektoor õhus
- [ ] Testi trajektoor paberil

---

## 20. Tähtede mõõtmine

Iga valmis tähe puhul:

- [ ] Joonista täht paberile
- [ ] Mõõda tähe laius joonlauaga
- [ ] Mõõda tähe kõrgus joonlauaga
- [ ] Võrdle kavandatud mõõtmetega
- [ ] Pane tulemused faili `docs/letters.md`

---

## 21. Latentsuse test

Tee kokku 30 nupuvajutust.

Iga testi puhul salvesta:

- [ ] Atom saatis tähe
- [ ] Jaam sai tähe
- [ ] Jaam saatis robotile esimese käsu

Testid:

- [ ] 1
- [ ] 2
- [ ] 3
- [ ] 4
- [ ] 5
- [ ] 6
- [ ] 7
- [ ] 8
- [ ] 9
- [ ] 10
- [ ] 11
- [ ] 12
- [ ] 13
- [ ] 14
- [ ] 15
- [ ] 16
- [ ] 17
- [ ] 18
- [ ] 19
- [ ] 20
- [ ] 21
- [ ] 22
- [ ] 23
- [ ] 24
- [ ] 25
- [ ] 26
- [ ] 27
- [ ] 28
- [ ] 29
- [ ] 30

- [x] Salvesta tulemused faili `docs/latency.csv`
- [x] Arvuta Atom → jaam keskmine latentsus
- [x] Arvuta Atom → jaam maksimaalne latentsus
- [x] Arvuta jaam → robot keskmine latentsus
- [x] Arvuta jaam → robot maksimaalne latentsus

---

# DOKUMENTATSIOON

## 22. Draw.io skeem

- [ ] Tee skeem kogu süsteemist
- [ ] Lisa AtomS3
- [ ] Lisa AtomS3 WiFi
- [ ] Lisa sülearvuti / jaam
- [ ] Lisa kasutatav protokoll
- [ ] Lisa Ethernet-ühendus
- [ ] Lisa MG400
- [ ] Lisa pump
- [ ] Lisa pastakahoidik
- [ ] Lisa paber
- [ ] Salvesta muudetav draw.io fail
- [ ] Lisa skeemist pilt dokumentatsiooni
- [ ] Lisa link originaalsele draw.io failile

---

## 23. Vajalikud failid

Kontrolli, et repos on olemas:

- [ ] `README.md`
- [ ] `CHECKLIST.md`
- [ ] `AGENTS.md`
- [ ] `src/`
- [ ] `firmware/`
- [ ] `data/positions.json`
- [ ] `docs/bom.md`
- [ ] `docs/atom_page.md`
- [ ] `docs/letter_channel.md`
- [ ] `docs/letters.md`
- [x] `docs/pick_test.csv`
- [x] `docs/latency.csv`
- [ ] draw.io skeem
- [ ] skeemi pilt
- [ ] vajalikud fotod
- [ ] arenduspäevik

---

## 24. Arenduspäevik

Iga töösessiooni järel lisa uus sissekanne.

- [ ] Kuupäev
- [ ] Kes olid kohal
- [ ] Mida tegime
- [ ] Mis juhtus
- [ ] Mõõdetud numbrid ja ühikud
- [ ] Probleemid
- [ ] Otsused
- [ ] Otsuste põhjendused
- [ ] Mis jäi järgmiseks korraks

Mall:

```md
## PP.KK.AA — kohal: ...

### Tegime
-

### Juhtus
-

### Otsustasime, ja miks
-

### Lahti järgmiseks korraks
-
```

Vale või aegunud mõõtmist ei kustutata. Lisa hiljem uus tulemus koos kuupäeva ja selgitusega.

---

# OHUTUS

## 25. MG400 ohutus

Enne iga uut liikumisjada:

- [ ] Robot töötab 20% kiirusel
- [ ] Hädastopp on käeulatuses
- [ ] Kõigile öeldakse enne liikumist „liigub“
- [ ] Käed on roboti tööalast väljas
- [ ] Roboti 440 mm ulatuses ei ole inimest
- [ ] Robotit juhib ainult üks programm
- [ ] Esimene test tehakse ilma proovitükita
- [ ] Pliiats või iminapp on vähemalt 20 mm pinnast kõrgemal
- [ ] Alles pärast õnnestunud testi kasutatakse päris Z-kõrgust

Pumba juures:

- [ ] Robot on keelatud enne DO juhtmete ühendamist
- [ ] Pumbakast on vooluvõrgust väljas enne juhtmete ühendamist
- [ ] Arvesta, et pumbakast kasutab 24 V

AtomS3:

- [ ] Laborist välja viimisel muuda vaikimisi WiFi parool

---

# LÕPPDEMO

## 26. Robot

- [ ] `mg400 status` töötab
- [ ] `mg400 serve` töötab
- [ ] Veebileht liigutab robotit
- [ ] Imemine töötab käsurealt
- [ ] Puhumine töötab käsurealt
- [ ] Neli positsiooni on salvestatud
- [x] 10 järjestikust pick-and-place testi on tehtud

---

## 27. AtomS3

- [ ] Firmware käivitub
- [ ] Atom teeb oma WiFi võrgu
- [ ] Telefon saab WiFi-ga ühenduda
- [ ] Captive portal avaneb automaatselt
- [ ] Pildi saab lehelt AtomS3-le saata
- [ ] Pilt ilmub ekraanile
- [ ] Seadete osa töötab
- [ ] Testinupp töötab

---

## 28. Täht

- [ ] Lühike AtomS3 nupuvajutus valib tähe
- [ ] Pikk nupuvajutus saadab tähe
- [ ] Jaam saab JSON-i kätte
- [x] Jaam lisab ajatempli
- [ ] Jaam leiab õige tähe trajektoori
- [ ] MG400 joonistab esimese tähe
- [ ] MG400 joonistab teise tähe
- [ ] MG400 joonistab kolmanda tähe
- [ ] Tähed on mõõdetud
- [x] 30 latentsuse testi on tehtud

---

# ENNE KAITSMIST

## 29. Repo kontroll

- [ ] Kõik vajalikud failid on GitHubis
- [ ] README on täidetud
- [ ] KAARDISTA ISE osad on täidetud
- [ ] Arenduspäevik on ajakohane
- [ ] Mõõtmistel on ühikud
- [ ] Failinimed dokumentatsioonis vastavad päris failidele
- [ ] Fotod on lisatud
- [ ] Draw.io skeem on lisatud
- [ ] Kood töötab värskelt kloonitud repost
- [ ] Vajalikud commit'id on tehtud
- [ ] Kõik muudatused on pushitud

---

## 30. Git tag

- [ ] Tee tag:

```bash
git tag smart-solutions-lab1
```

- [ ] Push tag:

```bash
git push origin smart-solutions-lab1
```

- [ ] Kontrolli GitHubist, et tag on olemas

---

# Kaitsmiseks valmis

- [ ] Git repo link olemas
- [ ] Tag `smart-solutions-lab1` olemas
- [ ] AtomS3 demo töötab
- [ ] MG400 demo töötab
- [ ] Pump töötab
- [ ] Telefon avab Atomi captive portali
- [ ] Pilt jõuab Atomi ekraanile
- [ ] Atomil valitud täht jõuab jaama
- [ ] MG400 joonistab tähe
- [ ] Vähemalt kolm tähte töötavad
- [ ] Arenduspäevik on näitamiseks valmis
- [ ] Oskame selgitada, kuidas Atom → jaam → MG400 ahel töötab


05.12.2026: 10/10 õnnestunud üleviimist I3 ja J3 vahel. [Tulemused](docs/pick_test.csv). Täpne kiirus (sh 20% nõue) ei ole logitud.

### 05.12 tõendite kontroll
- [x] [Tegelik USB skeem](First%20diagram.drawio)
- [x] [Tähe kanal](docs/letter_channel.md) ja [trajektoorid](docs/letters.md) dokumenteeritud.
- [x] K ja M joonistatud 03.10 (päevik); kolmas füüsiline täht ja joonlaua mõõt lahti.
- [x] [10/10 üleviimist](docs/pick_test.csv) 05.12; kiirust ei logitud.
- [x] [Atomi lehe seis](docs/atom_page.md), [BOM](docs/bom.md) ja [latentsuse mõõtmised](docs/latency.md) kirjas.
Varasemad [O] ei tõenda iseenesest mõõtmist; kinnitamata punktid jäetud lahti.


**23.11 katse (taastatud 10.12):** 23.11.2026: 32 vajutust, neist 30 täielikku kolme ajatempliga tõstetud pliiatsi katset. Atom→jaam keskmine 4,566 ms, max 5,118 ms; jaam→esimene robotikäsk 18,116 ms, max 37,342 ms; kokku 22,682 ms, max 41,732 ms. Kellade sünkroniseerimise hinnanguline määramatus ±0,656 ms. [Tulemused](docs/latency.md).
