# Labor 1 — pumbajuhtimine (taastatud dokumentatsioon 05.12.2026)

Allikas: [suck_until_pressure.py](../../../Nutilahendused/lab1/sketch_sep12a/tools/suck_until_pressure.py), [originaalmonitor](../../../Nutilahendused/lab1/sketch_sep12a/src/main.cpp), [Lab 2 pumba ülevaade](../../lab2/docs/pump_control.md), [vanad logid](../../lab2/data/).

Tegelik prototüüp: Atom loeb MPX5700AP rõhku, saadab USB serial teksti; Python arvutab imemise otsuse, MG400 DO2 on imemine, DO1 puhumine. See erineb ülesande soovitud Atom-poolsest otsustamisest ja JSON-protokollist. Olemasolev skript on imemisjuhtimine, mitte tõend mõlemas suunas autonoomsest juhtimisest.

| Koodiparameeter | Vaikimisi, mitte mõõdetud |
| --- | --- |
| Seiskamine | −20 kPa gauge |
| Hoidmisriba | 2 kPa; taaskäivitus üle −18 kPa (ainult hoidmisrežiimis) |
| Algne timeout | 20 s |
| Hoidmise kestus | 0 s (vaikimisi ei hoia) |
| Impulsi paus | 0,8 s ainult valikulises impulsirežiimis |
| Minimaalne seisuaeg / maksimaalne käivitusarv | eraldi üldine kaitse puudub |

Skript proovib vea, katkestuse või lõpu korral pumba välja lülitada (finally). Jadaport timeout=1 s, tühja rea puhul jätkab tsüklit kuni tähtajani: nõutud 500 ms watchdog puudub. USB eemaldamise ohutu seiskumise aega ei ole tõendatud. Ärge kasutage seda tõendamata turvafunktsioonina.

## Mõõtmata nõuded
| Nõue | Miks mõõtmata / tõend puudub | Mida näitaks | Mida teame selle asemel |
| --- | --- | --- | --- |
| Tehase tark kast: ON/OFF rõhud, tööaeg, seisuaeg, käivitused/min | Puudub eraldi 5 min märgistatud logi | Võrdlussiht enda kastile | Vanad rõhulogid ei sisalda pumba olekut, viis numbrit ei ole tuletatavad |
| Riba, napp klaasil/õhus ja suletud voolik: rõhud, seisuaeg, käivitused/min | Katseolukord ja DO ajalugu pole säilinud | Lekke ja lühitsükli risk, ohutu riba | Koodis −20/−18 kPa arvutuslik piir, mitte mõõdetud; vanad vaakuminäidud olemas |
| 10 klaasihaaret, töötsükkel | 05.12 meeskond kinnitas [10/10 üleviimist](../../../Nutilahendused/lab1/docs/pick_test.csv); pumba DO ajalugu ja töötsükkel puuduvad | Korratavus, töötsükkel | I3/J3, Z −151,1 mm; 10/10 selles katses. Ei tõenda ON/OFF aega ega käivitusi minutis |
| USB eemaldamine / 500 ms | Ajatempliga katse puudub | Tõrke korral seiskumine | finally on tarkvaras, 500 ms watchdog puudub |
| Puhumine automaatselt rõhupiirini | Imemisskript ei rakenda seda, märgistatud katse puudub | Mõlema suuna juhtimine | DO1 ja DO2 tuvastatud; puhumise mõõdetud rõhud README-s |

Järgmine katse: kinnitada pumba tegelik ohutu väljalülitus enne automatiseerimist; logida kinnitatud rõhuga ka DO olek, katseolukord ja ajatempel. Ärge kasutage märgistamata kõverat pumba tsüklite arvutamiseks.
