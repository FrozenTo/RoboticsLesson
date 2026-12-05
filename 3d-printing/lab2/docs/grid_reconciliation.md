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

Miks kalibreerimisnihe, kauge ruudu viga ja Z mõõtmata: päris laua rist-/referentsmõõte ei ole logitud. Mida näitaks: füüsilise rakise ja tarkvara vastavust, korratavust. Mida teame: eeltoodud arvutus, plaan ja salvestatud seadistus. Enne liikumist tuleb laual määrata üheselt ühised viitepunktid, kontrollida telgi ja piiranguid ning mõõta Z. Ärge kandke plaani koordinaate otse robotisse.
