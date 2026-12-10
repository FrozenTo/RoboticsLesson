# Rakise plaan vs MG400 Studio v1.9.4 (05.12.2026)

[Teoreetiline 7×10 plaan](layout.md) / [rakis](../MG%20400%20rakis.md) kasutab nimesid B-2, E+3 jne. [Tarkvara](../../../MG400%20python%20apps/mg400_grid_website_v19_3/workspace/grid.py) kasutab 10 veergu A…J ja 5 rida (A1…J5). Need ei ole sama koordinaatide süsteem. Vana töökoha B-2 nimest ei saa automaatselt tuletada tarkvara B2 või F2. B-2 on plaan, mitte tõend tegelikust paigutusest.

[config.json](../../../MG400%20python%20apps/mg400_grid_website_v19_3/config.json): samm 42 mm, X rea 1 lähteväärtus 401,19125 mm, Y veeru A −191,1925 mm; grid_calibration=null. Rakise valemi 391,5 mm suhtes X erinevus **9,691 mm**. See on lähteväärtuste erinevus, mitte mõõdetud kalibreerimisviga. XY allpool arvutatud koodi valemist, mitte uued roboti mõõtmised. Z on salvestatud seadistus, mitte siin kontrollitud kõrgus.

| Tarkvara ruut | X (mm) | Y (mm) | pick Z (mm) | place Z (mm) | roll |
| --- | ---: | ---: | ---: | ---: | --- |
| H2 | 359,191 | 102,808 | -140.59 | -140.59 | määramata |
| F2 | 359,191 | 18,808 | -122.92 | -125.52 | määramata |
| I2 | 359,191 | 144,808 | -150.21 | — | määramata |
| I3 | 317,191 | 144,808 | -150.21 | -150.21 | määramata |
| I4 | 275,191 | 144,808 | — | -150.21 | määramata |
| J2 | 359,191 | 186,808 | -150.21 | — | Glass input |
| A2 | 359,191 | -191,192 | -150.21 | — | määramata |
| A5 | 233,191 | -191,192 | -150.21 | — | määramata |
| J5 | 233,191 | 186,808 | -150.21 | — | määramata |
| G2 | 359,191 | 60,808 | -140.59 | — | määramata |
| E2 | 359,191 | -23,192 | — | -125.52 | määramata |
| D2 | 359,191 | -65,192 | -126.5 | -125.52 | määramata |
| B4 | 275,191 | -149,192 | -122.92 | -125.52 | määramata |
| C4 | 275,191 | -107,192 | -122.92 | -125.52 | määramata |
| H3 | 317,191 | 102,808 | -140.59 | -140.59 | määramata |
| G3 | 317,191 | 60,808 | -140.59 | -140.59 | määramata |
| F3 | 317,191 | 18,808 | -122.92 | -125.52 | määramata |

Blokeeritud: A1, B1, I1, J1. Ainult J2 on rolliga Glass input. [Salvestatud jadad](../../../MG400%20python%20apps/mg400_grid_website_v19_3/data/sequences.json): Full: G2→H2, H2→F2; Full sequence: I2→H3, H2→F2, F2→F3. Jada Full sequence teise sammu lähtelahter H2 ei ole esimese sammu siht H3: kas vajalik osa oli juba H2-s, ei ole kinnitatud. Jadasid ega koordinaate ei muudetud; neid ei lubata selle dokumendi põhjal automaatselt käivitada.

Varasem seis enne 05.12 nelja punkti katset: päris laua rist-/referentsmõõte ei olnud logitud; vt allpool uuemat tulemust. Mida näitaks: füüsilise rakise ja tarkvara vastavust, korratavust. Mida teame: eeltoodud arvutus, plaan ja salvestatud seadistus. Enne liikumist tuleb laual määrata üheselt ühised viitepunktid, kontrollida telgi ja piiranguid ning mõõta Z. Ärge kandke plaani koordinaate otse robotisse.


## Tegelik nelja punkti kalibreerimine — 05.12.2026

Operaatori edastatud MG400 Studio kalibreerimisvaate andmed (XY roboti koordinaatides):

| Ruut (rakenduse tähistus) | X (mm) | Y (mm) | Fit residual (mm, ekraanilt) |
| --- | ---: | ---: | ---: |
| A2 | 356,046 | −189,863 | 0,58 |
| J2 | 354,724 | 188,651 | 0,58 |
| A5 | 231,083 | −190,808 | 0,58 |
| J5 | 229,551 | 190,016 | 0,58 |

Rakenduse kuvatud samm: 42,19 × 41,69 mm (nominaal 42 mm). Residuaal näitab sobitatud mudeli ja nelja sisendpunkti erinevust, mitte sõltumatu kauge ruudu mõõteviga.

Koodi `workspace/grid.py` valemiga arvutatud afiinse mudeli parameetrid (mm; veeru indeks A=0, rea indeks 1=0):
- origin = (397,787833; −190,510500)
- column = (−0,158556; 42,185444)
- row = (−41,689333; 0,070000)
- Nihe võrreldes varasema tarkvara ideaalmudeli A1 alguspunktiga (401,19125; −191,1925): **ΔX = −3,403 mm, ΔY = +0,682 mm**. See on arvutatud võrdlus, mitte õpetaja B-2 ruudus eraldi mõõdetud nihe.
- I3 arvutuslik XY = (313,141; 147,113); J3 = (312,982; 189,299). Individuaalseid ruuduparandusi ega tegelikke liikumiste trajektoore pole siin arvestatud.

Esialgne klaasi üleviimine ebaõnnestus sihtimisel. Pärast kalibreerimist ja klaasi Z seadistamist väärtusele **−151,1 mm** õnnestusid kõik 10 üleviimiskatset I3 ja J3 vahel (operaatori kinnitus; [L1 katsetabel](../../../Nutilahendused/lab1/docs/pick_test.csv)). Katse täpset suunda, R-i, liikumiskiirust ja lähenemis-Z ei logitud. Edukas üleviimine ei ole veel 20 klaasi refit-katse ega sõltumatu asendivea mõõtmine.

Veel mõõtmata: sõltumatu kauge ruudu XY viga, ruudustiku pealispinna Z referents ning tegelike ruutude vastavus õpetaja B-2/E+3 tähistusele. Põhjus: neid eraldi mõõtmisi ei edastatud; eesmärk: kontrollida interpoleerimise täpsust ja ühist koordinaatsüsteemi; olemas: neli mõõtepunkti, sobitus ja edukas üleviimine. Klaasi Z −151,1 mm on tööseadistus, mitte ruudustiku Z referents. Roboti konfiguratsioonifaile selle dokumentatsiooniga ei muudetud; kohalik töötav config tuleb operaatoril salvestada.

## Masinloetav mõõtearhiiv ja järgmine kontroll

[grid_calibration_2026-12-05.json](grid_calibration_2026-12-05.json) säilitab ekraanipildilt loetud neli punkti, kuvatud jäägid/sammu ja sama afiinse sobituse täpsemad arvutused. See **ei ole** NK-009 töötava `config.json` varukoopia. [grid_verification_template.csv](grid_verification_template.csv) on tühi sõltumatu kontrolli tabel, [moved_holder_template.csv](moved_holder_template.csv) 42 mm nihutamiskatse jaoks. Kaugema ruudu mõõteviga tuleb arvutada uuest sõltumatust mõõtmisest, mitte sobitusjäägist. Tööriista/pinna Z tuleb kontrollida eraldi klaasi töö-Z-st.

Operaatori 05.12.2026 saadetud tegelik kalibreerimisvaate ekraanipilt (uuesti WebP-vormingusse kodeeritud faili suuruse vähendamiseks; samad 827 × 265 pikslit, sisu ei muudetud):

![MG400 Studio nelja punkti kalibreerimisvaade](images/grid_calibration_2026-12-05.webp)


**06.12.2026 — nihutamiskatse:** I2 → I3, jada I3 → H2 → E2 õnnestus operaatori kinnitusel ilma uue punkti õpetamiseta. Afiinse mudeli rea samm (−41,689333; +0,070000) mm, pikkus 41,689 mm; nominaal 42 mm. [CSV](moved_holder_test.csv). Sõltumatu mõõdetud XY viga ja pinna Z jäävad lahti.


**06.12.2026 — sõltumatu E3 kontroll:** rakenduses arvutatud XY (313,77; −21,63) mm; pärast käsitsi joondamist XY (315,28; −21,63) mm. ΔX = +1,51 mm, ΔY = 0,00 mm, eukleidiline XY erinevus 1,51 mm (0,51 mm üle 1 mm sihi). E3 ei olnud nelja punkti sobituse sisend; see on sõltumatu sisemise ruudu kontroll, mitte õpetaja E+3 vastavuse või kaugeima ruudu tõend. Käsitsi joondamise mõõtemääramatus ja korduvus pole hinnatud. Telgede suund, sõltumatu kaugema ruudu kontroll ja pinna Z jäävad lahti; kalibreerimist ei muudeta selle mõõtmise põhjal automaatselt. [CSV](grid_verification.csv). Operaatori sõnul on Atomi ja täiskomplekti hoidikutel suunavad lehtrid, mis kompenseerivad väikseid asendinihkeid mehaaniliselt. 20/20 refit ja edukas nihutamiskatse näitavad funktsionaalset töökindlust, mitte alla 1 mm XY täpsust. Lehtrite kompensatsioonivahemikku ei mõõdetud.


## 08.12.2026 — lõplik nelja plaadi / 8 referentsi kalibreerimine

Ühe afiinse mudeli asemel kalibreeriti neli eraldi prinditud ruudustikuplaati, kaks diagonaalset referentspunkti plaadi kohta. Põhjus: kahtlus, et plaatide ühenduskohad ja lokaalne paigutus põhjustavad ühe mudeli puhul süstemaatilisi kõrvalekaldeid. Põhjus ei ole eraldi füüsiliselt tõendatud. Allpool operaatori viimaselt ekraanipildilt loetud referentsid (XY mm), mitte live-config'i varukoopia.

| Plaat | Referents 1 (X; Y) | Referents 2 (X; Y) | Samm (mm) | Pöördenurk |
| --- | --- | --- | ---: | ---: |
| Near left | A5 (229,765; −190,618) | E4 (272,289; −20,822) | 42,453 | +0,024° |
| Near right | J5 (229,800; 191,299) | F4 (272,622; 21,802) | 42,401 | −0,142° |
| Far left | A2 (355,514; −189,555) | E3 (314,904; −21,268) | 41,987 | +0,469° |
| Far right | J2 (355,356; 190,232) | F3 (314,934; 21,501) | 42,081 | −0,564° |

Kaks punkti plaadi kohta sobituvad konstruktsiooni tõttu täpselt; sõltumatu kontroll on seetõttu vajalik.

| Ruut | Arvutatud XY (mm) | Käsitsi joondatud XY (mm) | XY erinevus (mm) |
| --- | --- | --- | ---: |
| C2 | 356,20; -105,58 | 356,28; -105,40 | 0,197 |
| H1 | 398,26; 106,49 | 397,14; 105,96 | 1,239 |
| C4 | 272,25; -105,73 | 272,42; -105,66 | 0,184 |
| H4 | 272,41; 106,60 | 272,70; 106,35 | 0,383 |
| H3 | 314,27; 105,50 | 314,41; 105,66 | 0,213 |

**Tulemus:** keskmine XY erinevus 0,443 mm, 4/5 kontrollpunkti 1 mm piires, vähemalt üks igal plaadil. H1 (1,239 mm) ületab sihti; asub väljaspool oma plaadi referentsridade vahemikku, mis võib viga suurendada. Tulemus ei tõenda kogu ruudustiku ≤1 mm täpsust. Manuaalse joondamise määramatust ei hinnatud eraldi. Varasem 06.12 E3 kontroll kuulub nelja punkti mudelile. [CSV](grid_verification.csv). Atomi ja täiskomplekti hoidikute suunavad lehtrid kompenseerivad väikseid nihkeid; kompensatsioonivahemik mõõtmata. 10.12 salvestatud [v20 config.json](../../../MG400%20python%20apps/mg400_grid_website_v20/config.json) sisaldab kõiki kaheksat referentsi ja aktiivset nelja plaadi mudelit; pinna Z referents vt allpool. Z tööpresette siin ei käsitleta.


**Ruudustiku Z referents (08.12.2026):** operaator fikseeris roboti Z = −156,86 mm, kui praegune iminapp puudutas ruudustiku pinda ilma kokkusurumiseta. Atomi ja klaasi kombinatsiooni haaramiskõrgus samal esmakontakti põhimõttel oli −140,68 mm; nende vahe on 16,18 mm. See on praeguse tööriista kontaktreferents, mitte sõltumatu detaili kõrgusmõõtmine ega uue tööpreseti seadistus. Mõõtekoha XY, R ja kordusmõõtmise määramatus ei ole logitud.
