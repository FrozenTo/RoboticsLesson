# Labor 2 — prinditavate osade to-do

Tööjärjekord, milles iga prinditud osa valmib. Järjekord ei ole juhuslik: väikseim
print tuleb esimesena, sest ta kontrollib Gridfinity jalga **ja** kalibreerib roboti
enne, kui suured hoidikud filamentidele kulutavad.

Viited: [`layout.md`](layout.md) (paigutus ja ruudud), [`../MG 400 rakis.md`](../MG%20400%20rakis.md)
(jala mõõdud, koordinaadid, kalibreerimine §7), [`bom.md`](bom.md) (materjal).

> **Reegel iga printi kohta:** lähtefail + STL + `.3mf` repos, print tehtud, sobivus
> päris detailiga üle kontrollitud, pesa nominaal vs nihikuga mõõdetud ja kasutatud
> lõtk (Labor 1 number) kirjas.

**Staatus:** `[ ]` tegemata · `[-]` pooleli · `[x]` valmis

**Gridfinity põhimõõdud (kõigile hoidikutele):** samm 42 mm; välismõõt = `42 · n − 0,5 mm`
(1 × 1 = 41,5 mm, 2 × 1 = 83,5 × 41,5 mm, 2 × 2 = 83,5 × 83,5 mm); nurga raadius 3,75 mm;
jalg 4,75 mm (profiil 0,8 / 1,8 / 2,15 mm); pesa lõtk ≥ 0,2 mm külje kohta (Labor 1) + 45° kaldserv.
Üks prinditud tükk ≤ 250 × 250 mm.

## Kokkuvõte

| # | Print | Ruut | Suurus | Välismõõt (mm) | Sõltuvus | Staatus |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Kalibreerimishoidik (ristiga) | B-2 | 1 × 1 | 41,5 × 41,5 | — | [ ] |
| 2 | Klaasi sisendhoidik | A-3, B-3, A-4, B-4 | 2 × 2 | 83,5 × 83,5 | kalibreerimine | [ ] |
| 3 | Töökoha hoidik | B-2 | 1 × 1 | 41,5 × 41,5 | klaas + mannekeen | [ ] |
| 4 | AtomS3 sisendhoidik | C-3, D-3, C-4, D-4 | 2 × 2 | 83,5 × 83,5 | mõõdud | [ ] |
| 5 | Akumooduli sisendhoidik | E-3, F-3, E-4, F-4 | 2 × 2 | 83,5 × 83,5 | — | [ ] |
| 6 | Põhiväljundi hoidik | E+3, E+4 | 2 × 1 | 83,5 × 41,5 | — | [ ] |
| 7 | Praagi hoidik | F+5 | 1 × 1 | 41,5 × 41,5 | — | [ ] |
| 8 | Tööriista kaamera kinnitus | flantsi küljes | — | mõõta | mooduli mõõdud | [-] füüsiline kinnitus valmis (meeskonna kinnitus); mõõtmised ja failide lisamine lahti |
| 9 | Laua kohal oleva kaamera kinnitus | serv / G-nurk | — | ≤ 250 pikkus | käe max kõrgus | [ ] |

---

## 0. Kontroll enne edasi printimist

- [ ] Äsja prinditud Gridfinity kast istub ruutu ja **ei loksu**.
- [ ] Kui loksub: paranda jala lõtk enne suuri printe (iga hoidik pärineb sellest jalast).
- [ ] Kui prinditud kastil ei ole teravat keskpunkti/risti, prindi osa 1.

## 1. Kalibreerimishoidik — 1 × 1

> **Sees ei hoia miski.** Kalibreerimishoidik ei ole sisendhoidik: temasse ei panda
> AtomS3-t, klaasi ega akut. Ta on tühi 1 × 1 viitepesa, mille ainus tähtis osa on
> pealispinnal olev terav keskpunkt/rist. Kaks tööd: (1) näitab, kas Gridfinity jalg
> istub päris ruudustikku ega loksu; (2) annab täpse puutepunkti roboti kalibreerimiseks.

- [ ] Modelleeri ristiga keskpunkt (või terav tipp).
- [ ] Prindi.
- [ ] Kontrolli, et jalg istub ruudustikku ega loksu.
- [ ] **Värav:** pane B-2 ruutu, vii tööriista tipp keskpunkti, kirjuta koordinaadid.
- [ ] Arvuta nihe = mõõdetud − arvutatud (§4 valem).
- [ ] Kontrolli kauget ruutu E+3; kui viga > 1 mm, on telgede suund valesti.
- [ ] Kalibreeri Z ruudustiku pinnalt.
- [ ] Dokumenteeri nihe `layout.md`-s.

> Ilma selle sammuta ei tohi suuri mitme ruudu hoidikuid printida — õpetatud punktid
> oleksid valed ja prindid läheksid raisku.

## 2. Klaasi sisendhoidik — 2 × 2

- [ ] Välismõõt 83,5 × 83,5 mm (2 × 2 ruut), nurga raadius 3,75 mm, jalg 4,75 mm.
- [ ] 4 pesa; olemasoleva CAD-pesa mõõt õppejõu tagasiside järgi 30,6 mm, klaasi töömõõt 29,7 × 29,7 × 1,55 mm. Arvutuslik lõtk 0,45 mm külje kohta; kontrolli prinditud pesa tegelikku mõõtu, sügavust ja 45° kaldserva.
- [ ] Vähemalt 4 ühikut (4 klaasi).
- [ ] Inimene saab ligi: väljalõige servas või väljalükkeauk põhjas (1,55 mm paksune klaas võib vajada väljavõtmiseks abikohta).
- [ ] Prindi ja kontrolli sobivust päris klaasiga.
- [ ] Paranda lõtku/kaldserva ja prindi uuesti, kui vaja.
- [ ] Kirjuta nominaal vs mõõdetud ja kasutatud lõtk.

## 3. Töökoha hoidik — 1 × 1

- [ ] Välismõõt 41,5 × 41,5 mm (1 × 1 ruut), nurga raadius 3,75 mm, jalg 4,75 mm.
- [ ] Atomi pesa 24,5 × 24,5 mm (arvutuslik siht 24,1 + 2 × 0,2 mm; kontrolli tegelikku sobivust), 45° kaldserv, sügavus ja ekraani ligipääs kontrollida 13,05 mm kõrguse Atomi järgi (ekraan üles).
- [ ] Atom/mannekeen istub ainult ühte moodi, ekraan ülespoole.
- [ ] Klaasil on tema peal kindel koht.
- [ ] Peab vastu roboti survele (paar njuutonit), ülalt vaba tee.
- [ ] USB-C ja nupp jäävad ligipääsetavaks; miski ei jää iminapa teele.
- [ ] Prindi ja kontrolli istumist päris mannekeeni + klaasiga.

## 4. AtomS3 sisendhoidik — 2 × 2

- [ ] Välismõõt 83,5 × 83,5 mm (2 × 2 ruutu), nurga raadius 3,75 mm, jalg 4,75 mm.
- [ ] 4 pesa, iga pesa 24,5 × 24,5 mm (arvutuslik siht 24,1 + 2 × 0,2 mm; kontrolli tegelikku sobivust), 45° kaldserv ülal, sügavus ja ekraani ligipääs kontrollida 13,05 mm kõrguse Atomi järgi (ekraan üles).
- [ ] Vähemalt 4 ühikut (4 AtomS3 pesa).
- [ ] Prindi ja kontrolli sobivust.

## 5. Akumooduli sisendhoidik — 2 × 2

- [ ] Aku mõõdud 05.12.2026: 24,10 × 24,06 × 18,00 mm ([layout.md](layout.md)).
- [ ] Välismõõt 83,5 × 83,5 mm (2 × 2), nurk 3,75 mm, jalg 4,75 mm.
- [ ] 4 pesa; arvutuslik siht 24,5 mm (24,1 + 2 × 0,2 mm lõtk), tegelik sobivus kontrollida; sügavus ≥ 18 mm (kogu aku sisse), 45° kaldserv ülal.
- [ ] Hoidiku sisemine sügavus ≥ 18 mm; kogukõrgus ≈ 4,75 + põhi + 18 ≈ 24 mm (kõrgus ei pea olema täpselt 7 mm ühikutes). Jääb alla 60 mm piiri.
- [ ] Vähemalt 4 ühikut.
- [ ] Prindi ja kontrolli sobivust.

## 6. Põhiväljundi hoidik — 2 × 1

- [ ] Välismõõt 83,5 × 41,5 mm (2 × 1 ruut), nurk 3,75 mm, jalg 4,75 mm.
- [ ] 4 pesa valmis sildile (Atom + klaas): arvestada klaasi 29,7 mm töömõõdu ja üleulatusega; kui pesa ümbritseb klaasi, on arvutuslik siht 30,1–30,7 mm (lõtk 0,2–0,5 mm külje kohta). Tegelik lahendus ja sobivus kontrollida.
- [ ] Suuremad kaldservad kui sisendil: 2–3 mm, 45° (robot paneb ebatäpsemalt).
- [ ] Inimene saab detailid välja võtta (väljalõige servas või väljalükkeauk põhjas).
- [ ] Prindi ja kontrolli.

## 7. Praagi hoidik — 1 × 1

- [ ] Välismõõt 41,5 × 41,5 mm (1 × 1), nurk 3,75 mm, jalg 4,75 mm; kui praak on suurem, võta 2 × 1 (83,5 × 41,5 mm).
- [ ] Lihtne lahtine kast või renn, kuhu detail kukub (kaldservad või funnel).
- [ ] Prindi ja paiguta F+5.

## 8. Tööriista kaamera kinnitus

- [ ] Mõõda XIAO ESP32S3 Sense moodul (plaat + kaameralaiend + objektiiv + USB-C + antenn) ja olemasolev iminapa hoidik. XIAO vormitegur on nominaalselt ~21 × 17,5 mm, aga Sense laiendiga mõõda tegelik.
- [ ] Kinnitus olemasoleva hoidiku külge: moodul eemaldatav, ei ole PLA sisse ehitatud.
- [ ] Iminapp jääb vabaks (kaamera ja kinnitus ei ulatu napa otsast allapoole), kaamera näeb töökohta, USB-C ligipääsetav.
- [ ] Kaamera on iga kord samas kohas (kuju, mitte hõõrdumine).
- [ ] Prindi; kaalu tööriist enne ja pärast (piir 500 g koos tööriista ja detailiga).
- [ ] Lahenda toide (vt `bom.md`) koos prinditud juhtmekinnituse ja tõmbetõkkega.

## 9. Laua kohal oleva kaamera kinnitus

- [ ] Mõõda käe suurim kõrgus ja ulatus (kaamera ja kandur jäävad sellest välja).
- [ ] Leia kõrgus, millega kogu laud (ruudustik 294 × 420 mm + robot) jääb kaadrisse.
- [ ] Posti jäikus kujust (lai jalg, ribid, kolmnurk). Üks prinditud tükk ≤ 250 × 250 mm, seega pikem post tükkidena — ühendus ei tohi olla nõrgim koht.
- [ ] Ei ole roboti alusel ega liikumistee peal (nt nurgaruudud G-5/G+5 või laua serv); tuleb alati samasse kohta tagasi.
- [ ] USB juhe mööda posti alla ja kinni (ei ripu üle laua).
- [ ] Prindi; testi täiskiirusel, mõõda pildi värisemine (pikslites või mm laual).

---

## Järeltegevused pärast printi

- [ ] Ülaltvaate foto kõigist hoidikutest ruudustikus (joonlaud kaadris).
- [ ] Iga prindi esimese korra probleem ja parandus kirjas.
- [ ] `README.md` ja arenduspäevik uuendatud (numbrid + ühikud).

## 05.12.2026 — mudelid vs füüsiline print

[Mudelite register](models.md) näitab olemasolevaid CAD/STL/3MF faile; [grid reconciliation](grid_reconciliation.md) selgitab koordinaatide vastuolu. Klaasi 30,6 mm CAD-pesa ei muudeta 24 mm klaasile, sest tegelikud klaasid on ~29,7 mm. Klaasipesa sobivus kontrollitud 05.12.2026: ligikaudu 30,4 mm, klaas liigub veidi külgsuunas, arvutuslik külglõtk ≈0,35 mm. Muude pesade, kaamerakinnituse ja trükiproovide seis vajab eraldi kinnitust. [Kaamerakinnitus](camera_holder.md), [refit](refit_test.md).

05.12 täpsustus: XIAO kinnitus on tehtud; meeskonnalt saadud täiendavad Fusioni arhiivid on [registris](../../received_models_2026-12-05.md). Prindi kordamist ei nõuta üksnes vana märkuse tõttu. Kaal, toide, foto ja mõõtmised pole tõendatud.
