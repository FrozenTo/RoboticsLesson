# Nutikad Lahendused — Labor 4 Kontrollnimekiri (`CHECKLIST.md`)

> Reegel: linnuke `[x]` on ainult ridadel, mille kohta on repos konkreetne tõend (fail, number või ekraanipilt).

- [ ] Kirje kuju kokku lepitud Andmehõivega ja kõigi meeskondadega, kirjas failis `docs/record.md`. Iga välja nimi, ühik, päritolu, silt vs väli, lukustamise kuupäev ja allkiri.
- [ ] Andmebaas ja MQTT vahendaja dropletis (`Narva-VPN3`), kättesaadav ainult WireGuard tunneli kaudu (`10.66.66.1`). Igal meeskonnal oma kasutaja ja õigus kirjutada ainult oma teemasse/siltidega.
- [ ] Jaam saadab iga tsükli kirje; droplet kirjutab ta andmebaasi meeskonna sildiga (skeem draw.io-s + seadistus ilma paroolideta + QoS põhjendus).
- [ ] 500 kirjet saadetud ja üle loetud: mitu saadeti, mitu jõudis, mitu oli topelt. Kadunud kirjeid **0**.
- [ ] Puhver ja katkestuskatsed: tunnel võetud maha 10 minutiks keset jooksu ja Atom tõmmatud vooluta keset tsüklit — kirjed ootasid (jaama puhver + Atomi välkmälu) ja jõudsid hiljem kohale, ükski kaks korda.
- [ ] Töövoo salvestaja jaama lehel: punkt, tegevus (`move`, `suction_on`, `suction_off`, `dispense`, `cure`, `blow`, `wait`), ulatuse ja ohutuspiiride kontroll, salvesta, mängi (esimene kord 20 % kiirusel). Töövoog JSON-failina kaustas `workflows/` + `docs/workflow.md`.
- [ ] Üks töövoog mängitud läbi 20 korda järjest, iga kord sama tulemusega.
- [ ] Operaatori lukk: teine kasutaja näeb, aga ei juhi; luku vabastamine ("loobun" + jõudeaja timeout) on kirjas ja proovitud.
- [ ] MCP uks jaamas (üks Flaski marsruut ilma lisateegita): `guide`, `status`, `look` ja lubatud marsruutidega `api` ainult lugemiseks. Vaikimisi kinni, salajane link (ainult tunnelis), läheb ise kinni, iga kutse logis (`docs/mcp.md`).
- [ ] Keelatud kutse ja kinnine uks vastavad arusaadava lausega, mitte veakoodiga. Proovitud ja logitud.
- [ ] Agent vastas ainult salajase lingi kaudu kolmele küsimusele (tsüklite arv + kinnine otsik, kas klaas on sisendhoidikus, viimase kirje kellaaeg). Vastused, õiged vastused ja kutsete arv kirjas.
- [ ] Vastuvõtukatse: teine meeskond salvestas sinu jaamas töötava töövoo (klaas ühest hoidikust teise) alla viie minutiga ilma sinu abita. Aeg, tegijad, kinnijäämise kohad ja parandused kirjas.
- [x] Labori 3 ohutuskokkulepe täiendatud kaugelt käivitatava töövoo, operaatori luku, UV LED-i ja MCP ukse jaoks: [`docs/safety_agreement.md`](docs/safety_agreement.md) (ja [`../../lab3/docs/safety_agreement.md`](../../lab3/docs/safety_agreement.md)).
- [ ] Tellimus failis `docs/bom.md` (iga rea juures põhjendus).
- [ ] Repo (`src/`, `server/`, `firmware/`, `workflows/`, `docs/`, `README.md`, arenduspäevik, uuendatud `AGENTS.md`) täidetud ja tag `smart-solutions-lab4` loodud.
