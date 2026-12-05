# Andmehõive Labor 3 — arenduspäevik

## 14.11.2026 — Labori 3 ülesandega tutvumine ja repo ettevalmistus

- **Tegime:** lugesime 28.10.2026 ülesande ning vaatasime üle GitHubi senise Andmehõive Labor 2 dokumendid, logid ja 100 Hz püsivara staatuse. Koostasime Labor 3 eraldi kaustastruktuuri ja mõõtmismallid.
- **Juhtus (numbrid):** Labor 3 **0 uut füüsilist mõõtmist**. Varasemas Labor 2-s on 145 ajatemplita rõhumõõtmist ja Labor 1-s 129 + 983 hosti ajatemplit sisaldavat `raw` kirjet; neist ei saa veel arvutada Labor 3 täpset dP/dt, kinnise otsiku IRQ läve ega klapi viivitust. 100 Hz püsivara on koodina olemas, kuid päris seadmel kontrollimata.
- **Otsustasime, ja miks:** algne ülesanne salvestati eraldi muutmata kujul. Me ei märgi ostutellimust, prototüüpi, doseerimist, reaktsiooniaega ega mõõdetud SNR-i tehtuks ilma tõenduseta. Ei muuda teisi aineid ega laboreid.
- **Lahti järgmiseks korraks:** klapi täpne tähis, toide ja vool; relee NO/NC vooluta asend; kaitsediood; LED ja draiver; anduri asukoht ning selle mõõtmise nõuded. Need tuleb kinnitada enne juhtmete ühendamist.

*Järgmised sissekanded lisada uute kuupäevadega. Varasemaid katseid ei ole siia tagantjärele välja mõeldud.*


## 05.12.2026 — Lab 3 lähteandmete ettevalmistus

- **Tegime:** Lab 2 võimendi ja anduri korduskontroll FNIRSI-1013D-ga, 100 Hz püsivara upload ning kuue RAW/OPAMP CSV salvestus. Täielik samm-sammuline sissekanne: [Lab 2 katsepäevik](../../lab2/docs/session_2026-12-05.md).
- **Juhtus:** 18 007 rida, 0 seq lünka, 6002 kehtiva kalibratsiooniga rida. Pingeandmed on nüüd olemas filtri/dP/dt prototüübiks. [Notebook](../../lab2/notebooks/session_2026-12-05.ipynb).
- **Otsustasime:** mitte dubleerida CSV-sid Lab 3 kaustas; kasutada Lab 2 algandmeid viitena. Kalibreerimata rõhku ei esitata kPa-na.
- **Lahti:** ühesugused kalibreeritud katsed, filtri viivitus ja tuletis; klapi, doseerimise, UV LED/Mean Well LDD-350LW, komparaatori ja IRQ katsed. Täna neid ei tehtud.
