# Nutikad Lahendused — Labor 3 Kontrollnimekiri (`CHECKLIST.md`)

> Reegel: linnuke `[x]` on ainult ridadel, mille kohta on repos konkreetne tõend (fail, number või ekraanipilt).

- [x] Aadressiplaan tabelina ja `draw.io` skeemina (+ PNG pilt): [`docs/address_plan.md`](docs/address_plan.md), [`docs/network_tunnel.drawio`](docs/network_tunnel.drawio), [`docs/network_tunnel.png`](docs/network_tunnel.png).
- [x] Ruuter seadistatud (**ASUS RT-BE58U**, `06.12.2026`): LAN `192.168.1.1/24`, DHCP `100–200`, AtomS3R staatiline broneering `.20`, tulemüür sees, vaikimisi parool vahetatud ([`docs/vpn_setup.md`](docs/vpn_setup.md), [`docs/screenshots/asus_vpn_fusion.jpg`](docs/screenshots/asus_vpn_fusion.jpg)). *(NK-009, MG400 ja XIAO ühendamine uude ruuterisse ootel.)*
- [ ] Labori 1 ja 2 asjad kontrollitud uues ruuterivõrgus *(AtomS3R Lab 1 `GET_CHAR` + Lab 2 HTTPS Postkontor `server_ok: true` + veebileht `http://192.168.1.20` kontrollitud `06.12.2026`; `NK-009` + MG400 ootel)*.
- [ ] Ruutimistabel loetud jaamas ja ruuteris (dropleti tabel + ASUS RT-BE58U tabel + 2/3 `tracert` mõõtmist olemas failis [`docs/routing.md`](docs/routing.md); `NK-009` `route print` ja roboti `tracert` ootel).
- [x] NAT nähtud ja selgitatud (`193.40.211.66` / topelt-NAT Atomile): [`docs/routing.md`](docs/routing.md).
- [x] WireGuard tunnel üleval dropleti (`10.66.66.1`) ja **ASUS RT-BE58U** ruuteri (`10.66.66.2`, marsruudib `192.168.1.0/24`, RTT `27,5–28,4 ms`) vahel; taaskäivituse automaatne taastumine mõõdetud (**`100 s`**): [`docs/vpn_setup.md`](docs/vpn_setup.md).
- [x] Telefon tunnelis (`10.66.66.3`, WiFi väljas, 4G+ sees): jaama leht `http://10.66.66.2:8765` avanes — tõend [`docs/screenshots/phone_vpn_mobile_data.jpg`](docs/screenshots/phone_vpn_mobile_data.jpg). *(Reaalne roboti liigutamine üle VPN-i ja ohutuspeatus veel testimata.)*
- [x] Väljast test (VPN väljas + suletud pordid `8765/30003/8080` dropletil filtreeritud): [`docs/vpn_setup.md`](docs/vpn_setup.md).
- [x] Üks marsruut meelega katki tehtud (ennustus vs tulemus — `narva3-wg` välja lülitatud `06.12.2026`, LAN ja internet töötasid, VPN tunnel langes `100%` kaoga ja taastus kohe): [`docs/routing.md`](docs/routing.md).
- [ ] Latentsus mõõdetud: 30 vajutust labori võrgus ja 30 läbi tunneli (skript [`src/measure_latency.py`](src/measure_latency.py) valmis).
- [ ] Mõlemad kaamerad läbi tunneli: viide, kaadrisagedus, ribalaius (skript [`src/measure_cameras.py`](src/measure_cameras.py) valmis ja ühiktestitud).
- [ ] Ühenduse katkemine keset liigutust: kood [`src/disconnect_watchdog.py`](src/disconnect_watchdog.py) valmis ja ühiktestitud; 3× päriskatse `NK-009` peal ootel.
- [ ] Tunneli logi 48 tundi dropleti poolt (`tunnel-logger.service` jookseb ASUS RT-BE58U ruuteri vastu alates `2026-12-06T07:57:06Z`, valmib `2026-12-08T07:57Z`).
- [x] Labori 2 ohutuskokkulepe otsejuhtimise jaoks täiendatud: [`docs/safety_agreement.md`](docs/safety_agreement.md).
- [x] Klapi ja UV LED-i seaded ja testinupud Atomi lehel: püsivara [`firmware/`](firmware/) üles laetud AtomS3R-ile (`05.12.2026`), riistvarataimeri automaatne väljalülitus (`uv=1 → uv=0`), ülempiiri keeld (`99999 ms`) ja `clear` kiirpeatus päris Atomil testitud ([`docs/atom_page.md`](docs/atom_page.md)). *(Füüsilise klapi/relee ja UV LED-i ühendamine + ostsilloskoobi mõõtmine veel ootel.)*
- [x] `docs/bom.md` olemas: [`docs/bom.md`](docs/bom.md).
- [x] `AGENTS.md` uuendatud (`Nutilahendused/AGENTS.md`).
- [ ] Repo täielikult täidetud ja tag `smart-solutions-lab3` loodud.
