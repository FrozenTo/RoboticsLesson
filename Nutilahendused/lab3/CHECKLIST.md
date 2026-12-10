# Nutikad Lahendused — Labor 3 Kontrollnimekiri (`CHECKLIST.md`)

> Reegel: linnuke `[x]` on ainult ridadel, mille kohta on repos konkreetne tõend (fail, number või ekraanipilt).

- [x] Aadressiplaan tabelina ja `draw.io` skeemina (+ PNG pilt): [`docs/address_plan.md`](docs/address_plan.md), [`docs/network_tunnel.drawio`](docs/network_tunnel.drawio), [`docs/network_tunnel.png`](docs/network_tunnel.png).
- [x] Ruuter seadistatud (**ASUS RT-BE58U**, `06–10.12.2026`): LAN `192.168.1.1/24`, DHCP `100–200`, AtomS3R staatiline broneering `.20`, MG400 (`.6`) LAN1 pordis, tulemüür sees, vaikimisi parool vahetatud ([`docs/vpn_setup.md`](docs/vpn_setup.md), [`docs/screenshots/asus_vpn_fusion.jpg`](docs/screenshots/asus_vpn_fusion.jpg)).
- [x] Labori 1 ja 2 asjad kontrollitud uues ruuterivõrgus (`06–10.12.2026`): AtomS3R Lab 1 (`GET_CHAR` `COM4`) + Lab 2 HTTPS Postkontor (`server_ok: true`, `http://192.168.1.20`) + MG400 Studio (`http://localhost:8765`, robot `192.168.1.6` pordid `29999/30003/30005`, liikumine ja iminapp).
- [x] Ruutimistabel loetud jaamas ja ruuteris: dropleti tabel, ASUS RT-BE58U tabel, jaamaarvuti `route print -4` ja kõik 3/3 `tracert` mõõtmist (sh MG400 `192.168.1.6` = 1 hop `2 ms`) failis [`docs/routing.md`](docs/routing.md).
- [x] NAT nähtud ja selgitatud (`193.40.211.66` / topelt-NAT Atomile): [`docs/routing.md`](docs/routing.md).
- [x] WireGuard tunnel üleval dropleti (`10.66.66.1`), **ASUS RT-BE58U** ruuteri (`10.66.66.2`, RTT `27,5–28,4 ms`), telefoni (`10.66.66.3`) ja jaamaarvuti (`10.66.66.4`) vahel; ruuteri taaskäivituse automaatne taastumine mõõdetud (**`100 s`**): [`docs/vpn_setup.md`](docs/vpn_setup.md).
- [x] Telefon tunnelis (`10.66.66.3`, WiFi väljas, 4G+ sees): jaama leht (`http://10.66.66.2:8765` / `http://10.66.66.4:8765`) avanes, MG400 liigutati üle VPN-i (`POST /api/move/transfer`, `POST /api/tool/suction`) ja ohutuspeatus testiti 3× — tõend [`docs/screenshots/phone_vpn_mobile_data.jpg`](docs/screenshots/phone_vpn_mobile_data.jpg).
- [x] Väljast test (VPN väljas + suletud pordid `8765/30003/8080` dropletil filtreeritud): [`docs/vpn_setup.md`](docs/vpn_setup.md).
- [x] Üks marsruut meelega katki tehtud (ennustus vs tulemus — `narva3-wg` välja lülitatud `06.12.2026`, LAN ja internet töötasid, VPN tunnel langes `100%` kaoga ja taastus kohe): [`docs/routing.md`](docs/routing.md).
- [x] Latentsus mõõdetud (`10.12.2026`): 30 päringut LAN-is (`min=3,2 / avg=10,5 / max=29,6 ms`, [`data/latency_lan.csv`](data/latency_lan.csv)) vs 30 läbi WireGuard VPN-i (`min=62,1 / avg=113,9 / max=1131,9 ms`, [`data/latency_vpn.csv`](data/latency_vpn.csv)).
- [x] Mõlemad kaamerad läbi tunneli (`10.12.2026`, [`src/measure_cameras.py`](src/measure_cameras.py)):
  - **USB veebikaamera (`1280×720` MJPEG):** LAN `6,54 FPS / 4879 kbps` vs WireGuard VPN `6,47 FPS / 4846 kbps`, kaadri viide VPN-is `145,6 ms` (`85 KB`).
  - **XIAO WiFi kaamera (`320×240` QVGA MJPEG, `asus_28`):** LAN `27,66 FPS / 1264 kbps` vs WireGuard VPN `27,09 FPS / 1618 kbps`, kaadri viide VPN-is `99,2 ms` (`7,4 KB`).
- [x] Ühenduse katkemine keset liigutust (`10.12.2026`): [`src/disconnect_watchdog.py`](src/disconnect_watchdog.py) testitud **3/3 korda** päris MG400 `transfer`-liikumise ajal (`busy=True`), telefonist VPN välja → automaatne `POST /api/robot/stop` (`HTTP 200`): reaktsiooniajad **`1343 ms`**, **`1906 ms`**, **`1860 ms`** (keskmine `1703 ms`).
- [x] Tunneli logi 48 tundi dropleti poolt: [`data/tunnel_48h.csv`](data/tunnel_48h.csv) (`35 482` näitu / `98,56 h` kokku; esimesed 48 h `2026-12-06T07:57Z` → `2026-12-08T07:57Z`: **`98,28%`** kättesaadavus, RTT `27,0 / 29,1 / 114,0 ms`, `36` katkestust, pikim `42,8 min` automaatse taastumisega).
- [x] Labori 2 ohutuskokkulepe otsejuhtimise jaoks täiendatud: [`docs/safety_agreement.md`](docs/safety_agreement.md).
- [x] Klapi ja UV LED-i seaded ja testinupud Atomi lehel: püsivara [`firmware/`](firmware/) üles laetud AtomS3R-ile (`05.12.2026`), riistvarataimeri automaatne väljalülitus (`uv=1 → uv=0`), ülempiiri keeld (`99999 ms`) ja `clear` kiirpeatus päris Atomil testitud ([`docs/atom_page.md`](docs/atom_page.md)). *(Andmehõive L3 relee-impulsi ostsilloskoobimõõtmised tehtud `Data-Aq/lab3/docs/relay_pulse_test_2026-12-06.md`.)*
- [x] `docs/bom.md` olemas: [`docs/bom.md`](docs/bom.md).
- [x] `AGENTS.md` uuendatud (`Nutilahendused/AGENTS.md`).
- [x] Repo täielikult täidetud ja tag `smart-solutions-lab3` loodud.
