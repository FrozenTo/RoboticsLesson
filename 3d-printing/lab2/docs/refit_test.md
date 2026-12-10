# Labor 2 — klaasi läbijooksu ja korduvpaigutuse katse

## 06.12.2026 — tegelik tulemus: 20/20

Kasutada oli kaks füüsilist klaasi. Seetõttu tehti kümme ringi × kaks klaasi (20 tsüklit), mitte algse tööjuhendi viis ringi × neli klaasi. Toomas kinnitas esimese viie ringi ja seejärel veel viie ringi õnnestumist. [Tegelik katsetabel](refit_test.csv) sisaldab 20 edukat tsüklit; algne tühi 5 × 4 mall on säilinud Git ajaloos.

| Ring | Kiirus | Edukad tsüklid |
| --- | --- | --- |
| 1 | 10% | 2/2 |
| 2 | 10% | 2/2 |
| 3 | 50% | 2/2 |
| 4–5 | eraldi kinnitamata (viimane teatatud seadistus 50%) | 4/4 |
| 6–10 | eraldi kinnitamata | 10/10 |
| **Kokku** | eri kiirused | **20/20 (100%)** |

Katse protseduur: klaas sisendist Atomi mannekeenile, sealt ainult klaas väljundisse; hoidikud ringide vahel välja ja samasse ruutu tagasi ilma punktide ümberõpetamiseta. Pärast esimest ringi robot taaskäivitati; edasi oli juhis robot keelata ja uuesti lubada. Operaator kinnitas, et kolmanda ringi kiiruse muutmisel muid muudatusi ei olnud. Iga vahepealset hoidiku eemaldamist, tegelikku kiirust, koordinaate ja etappide ajatempleid eraldi ei logitud. CSV etappide jah-vastused põhinevad operaatori kinnitatud terviktsüklite õnnestumisel, mitte automaatsel logil.

Kõik 20 tehtud tsüklit õnnestusid. Nelja klaasiga ühes ringis töötamist ei ole tõendatud; muudetud 10 × 2 protokolli sobivus hindamiseks jääb õppejõu kinnitada. Kiiruse erinevus ja taaskäivitus on dokumenteeritud kõrvalekalded; tulemus ei tõenda võrdsete tingimustega kiiruse mõju ega mõõdetud positsioneerimistäpsust. Hiljem mõõdetud sõltumatud XY kontrollid ja pinna Z: [kalibreerimine](grid_reconciliation.md). 05.12 10/10 I3/J3 lihtsad üleviimised on eraldi L1 katse, neid ei liideta siinse 20 tsükliga.

## Varasem seis (05.12.2026)


Algne 5 ringi × 4 klaasi mall (20 plaanitud katset) oli 05.12 täitmata; praegune [refit_test.csv](refit_test.csv) sisaldab 06.12 tehtud katset. Ei arvutata 0% ega 100% edukust. Miks: tulemusi ja mõõteaegu ei salvestatud, tööjaama/väljundi valmimine pole tõendatud. Mida näitaks: korduv haaramine, asetamine, paigutuse vahetatavus. Mida teame: [nihikumõõdud](layout.md), klaasi CAD-pesa arvutuslik 0,45 mm/külg ja [tarkvara konfiguratsioon](grid_reconciliation.md); ükski neist ei anna 20 katse tulemust.

Kalibreerimisristi, B-2/tegeliku ruudu nihet, kaugema ruudu viga ja Z-d ei salvestatud. Need on vajalikud korratavuse ja ohutute kõrguste kontrolliks; olemas on teoreetiline B-2 arvutus ja eraldi tarkvara ruudustik (vt võrdlus). Tööriista kaal, kaamera kõrgus, vibratsioon: [camera_holder.md](camera_holder.md). 24 mm klaas oli vana eeldus, mitte põhjus 29,7 mm klaasi hoidiku asendamiseks. Algne tühi CSV mall on säilinud Git ajaloos.


**05.12.2026 uuendus:** prinditud klaasipesa ligikaudu 30,4 mm, sobib ja klaasil on väike külgsuunaline liikumisruum. Nelja punkti kalibreerimine tehtud: [andmed](grid_reconciliation.md#tegelik-nelja-punkti-kalibreerimine--05122026); jäägid 0,58 mm; klaasi Z −151,1 mm; 10/10 üleviimist I3/J3 vahel. 20 klaasi refit-katse, sõltumatu kauge ruudu viga ja ruudustiku pinna Z eraldi veel mõõtmata.


## 06.12.2026 — ühe ruudu nihutamiskatse

Pärast 20 refit-tsüklit tehti eraldi katse: sisendhoidik I2 → I3, tööjaam H2 ja väljund E2 jäid samaks. Jada I2 → H2 → E2 asendati jadaga I3 → H2 → E2. Operaator kinnitas õnnestumist pärast juhist kasutada olemasolevat kalibreerimist ilma I3 punkti uuesti õpetamata. **Üks lisatsükkel õnnestus.** Nominaalne samm 42 mm; 05.12 afiinse mudeli järgi ΔX = −41,689333 mm, ΔY = +0,070000 mm, pikkus ≈ 41,689 mm. Need on arvutatud, mitte eraldi nihikuga mõõdetud väärtused. Tegelik nihkevea suurus, kiirus ja sõltumatu XY/Z kontroll ei ole mõõdetud. [Katsetabel](moved_holder_test.csv). Ei liideta 20 refit-tsüklile.


**06.12.2026 — täpsuse ja mehaanilise joondamise selgitus:** operaatori kinnitusel on Atomi ja täiskomplekti hoidikutel suunavad lehtrid. E3 sõltumatu käsitsi joondamise kontrollis oli XY erinevus 1,51 mm, üle 1 mm sihi. Edukad tsüklid ei tõenda väiksemat XY viga; lehtrid aitavad väikseid nihkeid kompenseerida, nende tegelik kompensatsioonivahemik pole mõõdetud. [Mõõtmine](grid_verification.csv).
