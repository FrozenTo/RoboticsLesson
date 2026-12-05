# Nutikad Lahendused — Labor 2: Ohutuskokkulepe (`docs/safety_agreement.md`)

Kehtib kõigile meeskonnaliikmetele (Daniel, Toomas, Sergei) enne Postkontori (`https://narva3.roboarena.org`) kaudu roboti tööde käivitamist.

1. **Kes tohib sõnumeid jätta:** Ainult meeskonnaliikmed, kellel on Postkontori veebilehe parool (hoitakse väljaspool git-i).
2. **Inimene ruumis ja hädastopp:** Robot võtab Postkontori töid vastu ainult siis, kui laboriruumis on inimene, kes ulatub MG400 alusel oleva hädastopi nupuni ja on roboti lokaalselt lubanud. Kui ruumis ei ole kedagi, on robot välja lülitatud (mitte ainult tarkvaraliselt keelatud).
3. **Ainult lubatud tööde nimekiri:** Postkontori kaudu ei saadeta tooreid koordinaate, kiirust ega pumba otsekäske — ainult valideeritud tööd (`letter`, `preset`, `image`). Iga uus töö proovitakse enne laboris kohapeal 20 % kiirusel.
4. **Aegunud sõnum ei liiguta robotit:** Ootel sõnumid aeguvad 120 s pärast (`JOB_TTL_SECONDS=120`) ega saadeta Atomile.
5. **Avaliku serveri ja saladuste kaitse:** Postkontor töötab ainult HTTPS-i peal (Basic Auth + `X-Atom-Key`), tulemüüris on avatud ainult pordid `22/80/443`. Privaatsed SSH-võtmed, `.env` ja Atomi API-võti ei lähe kunagi reposse.
6. **Kaamerad jäävad labori võrku:** Laua- ja tööriistakaamera vooge ei suunata avalikule dropletile.
7. **Postkontor ei helista robotile:** Dropletil puudub tee labori võrku; ainult Atom küsib ise sõnumeid.
