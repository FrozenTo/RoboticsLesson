# Tähetrajektoorid ja katse

Allikas: [atom_letter.py](../../../MG400%20python%20apps/atom_letter.py), GLYPH_STROKES (SVG viewBox 0 0 5 7). Koordinaadid on glüüfi ühikutes, mitte roboti millimeetrid. Eraldi read tähendavad eraldi jooni.

| Täht | Punktid koodis | Füüsiline tõend |
|---|---|---|
| K | (0,0)→(0,6); (4,0)→(0,3)→(4,6) | 03.10: joonistas, 20 mm nimisuurus |
| M | (0,6)→(0,0)→(2,3)→(4,0)→(4,6) | 03.10: joonistas, 20 mm nimisuurus |
| A | (0,6)→(2,0)→(4,6); (1,4)→(3,4) | koodis olemas; füüsilist katset ei kinnitata |

K katsel tõsteti pliiats Z=-188 mm-ni; see on pen-up kõrgus, mitte mõõdetud pastakahoidiku paindumine või universaalne paberi kõrgus. Paberi töö-Z sõltub õpetatud asendist ja seadistusest. 20 mm oli kavandatud glüüfi suurus, mitte joonlauaga mõõdetud tulemus.

- Miks mõõtmata: kolmanda tähe füüsilist tulemust ja joonlaua mõõte ei salvestatud.
- Mida näitaks: trajektoori korratavus, tegelik mõõt ja kõrvalekalle nimisuurusest.
- Mida teame: K ja M õnnestusid [03.10 päevikus](../../development-log.md); kolmanda tähe punktid on koodis olemas.
