### Enne kui paned printima - vaata, kas piisavalt palju pinda puutub mudeliga. Kui mudeli seinad on liiga õhukesed, siis lisa brim 5mm (5mm prob normaalne) mudelile. 

### Kui teed gridfinity jaoks ruutude paigutamiseks mudeli, siis see peab kinnituma nurgade peale (45 kraadi). Kui all on jalad olemas ja üleval pind ilma nurgata - siis tuleb halvasti välja. 

### Kui tahad lisada supporti (puud), ava prusa sliceris print settings -> support material -> style -> organic. Aga pane enne seda paremalt ülevalt Normal mode peale.

# Labor 2 — protsess ja paigutus

See fail on labori 2 analüüsi alus: sisendid, töökohad, väljundid ja iga hoidiku ruut.
Allikas: [`../Readme.md`](../Readme.md), [`../MG 400 rakis.md`](../MG%20400%20rakis.md).

> Tabelis on varasem nominaal (tööjuhend / eeldus) ja tegelikud nihikumõõdud 05.12.2026. Varasem nominaal on säilitatud võrdluseks; edasises projekteerimises lähtume tegelikest mõõtudest.

## 1. Mõõdud

Mõõdetud nihikuga, ühikud mm. AtomS3 ja Atomi mannekeen on kursuse standard
(24 × 24 × 13 mm). Akumoodul on ruudukujuline, sama põhi kui AtomS3, aga 18 mm kõrge.

| Detail | Nominaal (L × W × H, mm) | Mõõdetud nihikuga (mm) | Märkus |
| :--- | :--- | :--- | :--- |
| AtomS3R | 24 × 24 × 13 | 24,10 × 24,10 × 13,05 | ekraan ülespoole igas pesas |
| Polükarbonaatklaas 1 | 24 × 24 × 2 | 29,67 × 29,67 | paksus mõõdetud klaasil: 1,55 mm (mõlema klaasi paksust eraldi ei fikseeritud) |
| Polükarbonaatklaas 2 | 24 × 24 × 2 | 29,58 × 29,67 | paksus vt eelmist rida |
| Akumoodul | 24 × 24 × 18 | 24,10 × 24,06 × 18,00 | ruudukujuline |

**Parandus 05.12.2026 (õppejõu tagasiside järel):** varasem 24 × 24 × 2 mm klaasi mõõt ei vasta meie kasutuses olevatele klaasidele. Kahe klaasi mõõtmise põhjal on töömõõt 29,7 × 29,7 × 1,55 mm (29,7 mm on ümardatud projekteerimismõõt, mitte tootja kinnitatud standard). Atomi ja aku mõõdud on samuti mõõdetud. Klaasi mõõtmise tegi Toomas; teiste kohalolijate kohta andmed puuduvad.

### Pesade lõtk (Labor 1 põhjal)

Labor 1 kuubi tulemus: **0,1 mm külje kohta** oli kinni / liikus suure jõuga. Meeskonna päeviku meenutuse järgi 0,2 mm/külg liikus pärast lahtimurdmist ja 0,3 mm/külg vabalt; kuubikatse tegemine kinnitatud 05.12, kuid konkreetsete mudelite/parameetrite ja mõõtetulemuste seos ei ole kinnitatud. Vt [kuubid](../../lab1/cubes/readme.md).
Lõtk ei pea olema kõigil pesadel sama — mida täpsem koht, seda väiksem lõtk ja seda suurem kaldserv.

| Pesa | Kasutatud lõtk (mm) | Labor 1 number, millelt tuli | Põhjendus |
| :--- | :--- | :--- | :--- |
| Klaasi sisend | 0,45 (arvutuslik külje kohta) | 0,1 mm katse; 0,2 mm soovitus | õppejõu kontrollitud CAD-pesa 30,6 mm, töömõõt 29,7 mm; prinditud pesa ligikaudu 30,4 mm (05.12.2026) |
| Atomi / aku sisend | mõõtmata | 0,1 mm katse; 0,2 mm soovitus | kontrollida tegelikku pesa ja sobivust |
| Töökoht | | 0,1 / 0,2 | detail peab paigal seisma; väike lõtk, suur kaldserv |
| Väljund | | 0,1 / 0,2 | robot paneb ebatäpsemalt; suurem kaldserv |

Pesa mõõt = detail + 2 × lõtk külje kohta. Klaasi olemasoleva CAD-mudeli 30,6 mm pesa annab 29,7 mm töömõõdu korral kogulõtkuks 0,9 mm ehk **0,45 mm külje kohta**. Mõõdetud klaaside puhul on arvutuslik külglõtk 0,465–0,51 mm (eeldusel, et pesa vastab CAD-mõõdule). 05.12.2026 mõõdetud prinditud pesa sisemõõt on ligikaudu 30,4 mm; madala pesa tõttu oli nihikuga raske saada ühtlasi näite. Erinevus CAD-ist ligikaudu −0,2 mm; 29,7 mm töömõõduga arvutuslik kogulõtk ≈0,7 mm ja külglõtk ≈0,35 mm. Klaas sobib pessa ja liigub veidi külgsuunas. 24,1 mm Atomi / aku maksimaalse laiuse puhul oleks 0,2 mm külglõtkuga arvutuslik pesa 24,5 mm; see ei ole mõõdetud ega kinnitatud mudelimõõt. Väljundpesa peab arvestama ka 29,7 mm klaasi üleulatusega.

## 2. Protsess

Sildi kokkupanek on tootmisliin: sisend → töökohad → väljund.
Kirjuta sammud ja otsusta iga sammu kohta, kas ta vajab oma töökohta.

| # | Samm | Vajab oma töökohta? | Miks |
| :--- | :--- | :--- | :--- |
| 1 | Võta klaas sisendist | ei | algab sisendist |
| 2 | Aseta klaas Atomi peale (töökoht) | jah | siin toimub operatsioon (klaasi asetamine) |
| 3 | Võta valmis ese töökohalt | ei | sama töökoht |
| 4 | Viit väljundisse | ei | lõpeb väljundis |

**Töökohad:** selle labori testi jaoks piisab **ühest** töökohast (B-2).
Paigutus jätab ruumi, kuhu järgmiste laborite töökohad (nt liimimine, pressimine) tulevad:
vaata jaotist „Paigutus" ja vabu ruute.

**Väljundid:** kaks — **põhiväljund** (vähemalt 4 detailile) ja **praak**.
Praak ei ole erand: kui praagil kohta ei ole, jääb ta töökohale ja liin seisab.

## 3. Paigutus — iga hoidiku ruut

Reegel: sisend ühel pool (numbrid −5…−3), töökoht keskel (tähed A–C, −2…+2),
väljund teisel pool (numbrid +3…+5). Käsi liigub protsessis ühes suunas.

| Hoidev osa | Ruut / ruudud | Suurus ruutudes | Tsoon | r J1-st (mm) |
| :--- | :--- | :--- | :--- | :--- |
| Klaasi sisendhoidik | A-3, B-3, A-4, B-4 | 2 × 2 | sisend | 175–234 |
| AtomS3 sisendhoidik | C-3, D-3, C-4, D-4 | 2 × 2 | sisend | 247–303 |
| Akumooduli sisendhoidik | E-3, F-3, E-4, F-4 | 2 × 2 | sisend | 325–379 |
| Töökoha hoidik | B-2 | 1 × 1 | töökoht | 192 |
| Kalibreerimishoidik (1 × 1) | B-2 | 1 × 1 | kalibreerimine | 192 |
| Põhiväljundi hoidik (4-le) | E+3, E+4 | 2 × 1 | väljund | 325 / 341 |
| Praagi hoidik | F+5 | 1 × 1 | väljund | 397 |

Kõik sisendhoidikud hoiavad **vähemalt 4 ühikut**; 24,1–29,7 mm detailide puhul ei mahu 4 pesa
1 × 1 ruutu, seega on need **2 × 2** (välismõõt 83,5 × 83,5 mm). Töökoht ja praak on 1 × 1
(41,5 × 41,5 mm), põhiväljund 2 × 1 (83,5 × 41,5 mm).

Vabad ruudud järgmisteks laboriteks (nt kaks kaamerat, lisatöökohad): number −5 veerg
(A-5…F-5) ja +poolel keskmised ruudud (D+1…F+1). Jäta roboti liikumistee (kahe hoidiku
vaheline otsetee) vabaks: kaks hoidikut, mille vahel käsi risti üle kolmanda käib, ei ole hea paigutus.

### Roboti ulatuse kontroll

| Kontroll | Reegel | Tulemus |
| :--- | :--- | :--- |
| Kõik ruudud ≤ 400 mm | jah | sisend 175–379, töökoht 192, väljund 325–397 |
| Väldi G-5, G-4, G-3, G+3, G+4, G+5 | jah | ühtki hoidikut neis ei ole (ainult F+5 = 397, OK) |
| J1 ±160° pööre | jah | kõik ruudud esiküljel |
| Kõrged osad (> 60 mm) eemale käe teelt | jah | hoidikud madalad; kaamerapost eraldi (osa 5) |

## 4. Ülaltvaade

Skeem on mudeli koordinaatides (J1 = 0,0). A on robotile kõige lähemal, G kõige kaugemal.
Pluss on operaatori vasakul, kui seista näoga roboti poole.

```mermaid
flowchart TB
    subgraph RIG[Laud 7 x 10 ruutu 42 mm]
        direction TB
        NEST[Roboti alus - süvend 20 kraadi]
        subgraph GRID[Gridfinity ruudustik]
            direction TB
            ROWA[A rida - labim]
            ROWB[B rida]
            ROWC[C rida]
            ROWD[D rida]
            ROWE[E rida]
            ROWF[F rida]
            ROWG[G rida - kaugel]
        end
    end
    NEST --> GRID
    ATOM[AtomS3 sisend 2x2 C-3 D-3 C-4 D-4]
    GLASS[Klaasi sisend 2x2 A-3 B-3 A-4 B-4]
    BATT[Aku sisend 2x2 E-3 F-3 E-4 F-4]
    WS[Tookoht ja kalibr. B-2]
    MAIN[Poohivaljund 2x1 E+3 E+4]
    SCRAP[Praak F+5]
    ATOM --> WS
    GLASS --> WS
    BATT --> WS
    WS --> MAIN
    WS --> SCRAP
```

Numbrite külg: − vasakul (operaatori parem), + paremal (operaatori vasak).
Ruudul 0 ei ole — nulljoon jookseb kahe ruudu vahelt.

## 5. Kalibreerimine

Vt protseduur [`../MG 400 rakis.md`](../MG%20400%20rakis.md) §7.

| Samm | Väärtus |
| :--- | :--- |
| Kalibreerimishoidik ruudus | B-2 |
| Arvutatud keskpunkt (valem §4) | x = −181,5 mm, y = −63,0 mm |
| Mõõdetud roboti koordinaadid | |
| **Nihe = mõõdetud − arvutatud** | |
| Kaugele ruudu (E+3) viga | |
| Z referents (ruudustiku pealispind) | |

Kui kauge ruudu viga > 1 mm, on telgede suund valesti eeldatud (X_robot = −x, Y_robot = −y),
mitte hoidik vale. Kõik hilisemad õpetused kirjuta kujul **ruut + nihe**, mitte toored koordinaadid.

## 6. Viited

- Gridfinity ruudustik ja koordinaadid: [`../MG 400 rakis.md`](../MG%20400%20rakis.md) §4–§5
- Kalibreerimise protseduur: [`../MG 400 rakis.md`](../MG%20400%20rakis.md) §7
- Labor 1 lõtk ja painde numbrid: [`../../lab1/README.md`](../../lab1/README.md)

## 7. Tarkvara tegelik konfiguratsioon ja plaani piirang (05.12.2026)

Ülal olev B-2 jt on algne projekteerimisplaan, mitte tõend lõplikust füüsilisest asukohast. MG400 Studio v1.9.4 kasutab A1…J5; selle salvestatud XY lähteväärtused, Z ja jadad on tabelis [grid_reconciliation.md](grid_reconciliation.md). X lähteväärtuste vahe 401,19125−391,5 = 9,69125 mm. Õpetaja ja rakenduse ruutude vastavus on veel kinnitamata; ühtlustamine ei tähenda roboti seadistuse muutmist arvutuse põhjal. Mõõtmata väljade põhjus/eesmärk/asendusteave: [refit_test.md](refit_test.md).


## 8. 05.12.2026 kalibreerimise tulemus

Nelja punkti kalibreerimine tehtud: A2 (356,046; −189,863), J2 (354,724; 188,651), A5 (231,083; −190,808), J5 (229,551; 190,016) mm. Sobitusjääk 0,58 mm igas punktis, samm 42,19 × 41,69 mm. Arvutuslik alguspunkti nihe vana rakenduse suhtes ΔX −3,403 mm, ΔY +0,682 mm. Klaasi Z tööseadistus −151,1 mm. Kõik 10 üleviimist I3/J3 vahel õnnestusid. Täielik arvutus ning eraldi mõõtmata B-2/E+3 ja Z referents: [grid_reconciliation.md](grid_reconciliation.md). Ülejäänud paigutus ja 20 klaasi katse veel kinnitamata.


**08.12.2026 — hoidikute fotod:** täiskomplekti, Atomi ja klaasi hoidikud on pildistatud koos detailidega kald- ja pealtvaates, viimases on joonlaud kõrval. Kalibreerimishoidikust on pealt- ja kaldkülgvaade. Fotod kinnitavad prinditud detailide olemasolu ning näitavad suunavaid pindu, mitte mõõdetud lõtku ega täpseid mõõtmeid. [Hoidikute kaldvaade](images/holders_angle_2026-12-08.webp), [pealtvaade](images/holders_top_2026-12-08.webp), [kalibreerimishoidiku pealtvaade](images/calibration_holder_top_2026-12-08.webp) ja [külgvaade](images/calibration_holder_side_2026-12-08.webp).


## 10.12.2026 — salvestatud paigutus (v20)

[Hoidikute konfiguratsioon](../../../MG400%20python%20apps/mg400_grid_website_v20/data/holders.json) sisaldab klaasihoidikut ankruga I2, Atomi hoidikut G2 ja aku/täiskomplekti hoidikut E2. Kalibreerimishoidikute kirjed: A2, A5, J5, C2, H4, H1, C4. Need on tarkvaras salvestatud asukohad; varasem B-2 paigutus oli õpetaja koordinaatides tehtud plaan. [Jadad](../../../MG400%20python%20apps/mg400_grid_website_v20/data/sequences.json) sisaldavad muu hulgas klaasi läbiviimise ja montaaži jadasid. [Lõplik kalibreerimine](grid_reconciliation.md).
