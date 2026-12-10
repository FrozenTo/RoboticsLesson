# Nutikad Lahendused — Labor 3: Ruuter ja VPN

**Meeskond:** Failed Cube  
**Droplet:** `narva3.roboarena.org` (Reserved IP `143.198.250.135`, `eth0` IP `174.138.3.104`, hostname `Narva-VPN3`)  
**Staatus:** Valmis (`10.12.2026`) — ASUS RT-BE58U ruuter + WireGuard VPN (`Narva-VPN3` ↔ ASUS ruuter ↔ jaamaarvuti ↔ telefon) töötab, 48 h tunneli logi (`98,28%` kättesaadavus), 30 LAN vs 30 VPN latentsus, USB kaamera voog üle VPN-i ja 3/3 ühenduse katkemise ohutuspeatused on mõõdetud ja dokumenteeritud.

---

## 1. Mis on tehtud

### WireGuard VPN (`docs/vpn_setup.md`)
- **Droplet (`Narva-VPN3`):** WireGuard liides `wg0` (`10.66.66.1/24`), kuulab pordil `UDP 51820`, `net.ipv4.ip_forward=1`, käivitub automaatselt (`wg-quick@wg0.service`).
- **Tulemüür (`ufw`):** Avatud ainult `22/tcp`, `80/tcp`, `443/tcp`, `51820/udp`; edastamine lubatud ainult `wg0` peer'ide vahel (`ufw route allow in on wg0 out on wg0`). Lab 2 postkontor (`postkontor.service`) jääb täiesti eraldi ega pääse tunnelisse.
- **Peer'id (privaatvõtmed loodud igas seadmes eraldi, reposse ei panda):**
  - `NK-009` (labori jaam): `10.66.66.2/32`, `PersistentKeepalive = 25` (ühendub labori NAT aadressilt `193.40.211.66`).
  - Telefon (mobiilne andmeside): `10.66.66.3/32` (ühendub mobiili IP-lt `46.131.66.120`).
- **Seest test (WiFi väljas, 4G+ mobiilne andmeside, VPN sees):** `http://10.66.66.2:8765` avanes telefonis (`MG400 Studio v1.9.4 — Enabled / idle`). Vt ekraanipilti: ![Telefonis avatud MG400 Studio üle 4G+ ja WireGuardi](docs/screenshots/phone_vpn_mobile_data.jpg)
- **Väljast test (VPN väljas + suletud pordid):** `http://10.66.66.2:8765` ei avane enam; välisel pordikontrollil `narva3.roboarena.org` vastu olid avatud ainult `22/80/443`, samal ajal kui `8765`, `30003` ja `8080` olid tulemüüriga filtreeritud (timeout).
- **Lisadokumendid:**
  - [`docs/address_plan.md`](docs/address_plan.md) — täielik aadressiplaan tabelina (seadmed, IP, mask, määraja) ja `192.168.1.6` alamvõrgu otsus.
  - [`docs/vpn_setup.md`](docs/vpn_setup.md) — WireGuard seadistus (ilma privaatvõtmeteta), `AllowedIPs` põhjendused, tunneli lõpp-punkti analüüs ja välised testid.
  - [`docs/network_tunnel.drawio`](docs/network_tunnel.drawio) — võrgu ja tunneli skeem (muudetav draw.io fail):
    ![Labor 3 võrgu ja WireGuard VPN skeem](docs/network_tunnel.png)
  - [`docs/routing.md`](docs/routing.md) — dropleti ruutimistabel ja NAT analüüs (`193.40.211.66`).
  - [`docs/safety_agreement.md`](docs/safety_agreement.md) — Labor 3 otsejuhtimise ohutuskokkulepe.
  - [`docs/nk009_runbook.md`](docs/nk009_runbook.md) — samm-sammult juhend `NK-009` peal katsete tegemiseks.

### 48-tunni tunneli logi (`data/tunnel_48h.csv`, `src/tunnel_logger.py`, `src/summarize_tunnel.py`)
- Teenus `tunnel-logger.service` jooksis dropletis `Narva-VPN3` ja pingis ASUS RT-BE58U tunneli IP-d (`10.66.66.2`) iga **10 sekundi** tagant.
- **Esimesed 48 tundi (`2026-12-06T07:57:06Z` → `2026-12-08T07:56:58Z`):** `17 280` näitu, **`98,28%` kättesaadavus** (`16 982 / 17 280`), RTT `min=27,0 / avg=29,1 / max=114,0 ms`, `36` katkestust, pikim katkestus `2570 s` (`42,8 min`, automaatne taastumine).
- **Kogu logi (`98,56 h`, `35 482` näitu kuni `2026-12-10T10:30:46Z`):** sisaldab ka hilisemat `47,99 h` ruuteri väljalülituse/teisalduse akent (`2026-12-08T10:19:58Z` → `2026-12-10T10:19:06Z`), mille järel tunnel taastus automaatselt (`10:19:16Z`).

### Mõõtmistulemused (`10.12.2026`)
| Katse | Tulemus | Tõend |
|---|---|---|
| **LAN latentsus (30× HTTP 200)** | `min=3,2 / avg=10,5 / max=29,6 ms` | [`data/latency_lan.csv`](data/latency_lan.csv) |
| **VPN latentsus (30× HTTP 200)** | `min=62,1 / avg=113,9 / max=1131,9 ms` | [`data/latency_vpn.csv`](data/latency_vpn.csv) |
| **USB kaamera (`1280×720` MJPEG)** | LAN `6,54 FPS / 4879 kbps` vs VPN `6,47 FPS / 4846 kbps` (viide `145,6 ms`) | [`src/measure_cameras.py`](src/measure_cameras.py) |
| **XIAO kaamera (`320×240` MJPEG)** | LAN `27,66 FPS / 1264 kbps` vs VPN `27,09 FPS / 1618 kbps` (viide `99,2 ms`) | [`src/measure_cameras.py`](src/measure_cameras.py) |
| **Katkemise ohutuspeatus (3/3)** | `1343 ms`, `1906 ms`, `1860 ms` (kõik `busy=True` → `HTTP 200 /api/robot/stop`) | [`src/disconnect_watchdog.py`](src/disconnect_watchdog.py) |
| **Ruuteri taaskäivitus** | Automaatne WireGuard taastumine **`100 s`** | [`docs/vpn_setup.md`](docs/vpn_setup.md) |
| **Katkise marsruudi test** | `narva3-wg` OFF → LAN & Internet töötasid, VPN `100%` kadu, ON → kohene taastumine | [`docs/routing.md`](docs/routing.md) |

### Labor 3 tööriistad ja püsivara (valmis ja kompileeritud)
- **AtomS3R Labor 3 püsivara (`firmware/`, [`docs/atom_page.md`](docs/atom_page.md)):**
  - Ühtne Basic Auth parooliga veebileht + ESP32 riistvarataimerid (`esp_timer`) nii **solenoidklapile** (`VALVE_PIN=2`, impulss `10..5000 ms`) kui ka **405 nm UV LED-ile** (`UV_LED_PIN=1`, põlemisaeg `50..30000 ms`, automaatne väljalülitus sõltumata brauserist/WiFi-st).
  - Toetab Andmehõive L3 JSON serial-käske (`{"cmd":"dispense","ms":200}`, `{"cmd":"uv","ms":5000}`, `{"cmd":"clear"}`).
- **Ühenduse katkemise ohutusvalvur (`src/disconnect_watchdog.py`):** jälgib `NK-009` peal kaug-peer'i (`10.66.66.3`) ja saadab roboti liikumise ajal ühenduse katkemisel (`>1000 ms`) automaatselt `POST /api/robot/stop`.
- **Mõõteskriptid:** `src/measure_latency.py` (30 LAN vs 30 VPN latentsuse CSV) ja `src/measure_cameras.py` (MJPEG FPS + ribalaius kbps).
- **BOM:** [`docs/bom.md`](docs/bom.md).

---

## 2. Kontrollnimekiri
Vt detailset tõenditega kontrollnimekirja failis [`CHECKLIST.md`](CHECKLIST.md) (kõik põhinõuded täidetud, tag `smart-solutions-lab3`).

---

## 3. Arenduspäevik

**05.12.2026 — kohal: Daniel**
* **Tegime:** Paigaldasime `Narva-VPN3` dropletile WireGuardi (`wg0`, `10.66.66.1/24`, UDP `51820`), avasime UFW-s pordi `51820/udp` ja lubasime `wg0 -> wg0` edastamise. Seadistasime WireGuardi kliendid `NK-009`-s (`10.66.66.2`) ja telefonis (`10.66.66.3`), avasime `NK-009` tulemüüris TCP pordi `8765`, tegime seest (4G+ + VPN) ja väljast (VPN väljas) testid ning käivitasime 48 h ping-logija (`tunnel-logger.service`).
* **Juhtus (numbrid):** Mõlemad peer'id tegid handshake'i. `NK-009` paistab dropletile labori NAT aadressilt `193.40.211.66`, telefon mobiili IP-lt `46.131.66.120`. Tunneli RTT `Narva-VPN3` → `10.66.66.2` oli `28.1–31.3 ms`. Telefonis (4G+, WiFi väljas, VPN sees) avanes `http://10.66.66.2:8765` (`MG400 Studio v1.9.4`); VPN-i väljalülitamisel leht enam ei avanenud. Puhas 48 h logi algas `2026-12-05T09:05:31Z`.
* **Otsustasime, ja miks:** Kasutasime `download.wireguard.com` ülikooli võrgu bloki tõttu dropleti kaudu alla laetud ametlikku offline MSI paigaldajat (`wireguard-amd64-1.1.1.msi`). Privaatvõtmeid ei kopeeritud kordagi ühestki seadmest välja.
* **Lahti järgmiseks korraks:** Lisada `MG400_LAN_PASSWORD` parool `NK-009` serverile, mõõta latentsused ja kaamerad üle VPN-i, teha ruutimistabeli/traceroute analüüs (`docs/routing.md`), testida ühenduse katkemist keset liigutust, lisada Atomile klapi ja UV LED-i juhtimine ning eksportida 48 h `tunnel_48h.csv`.

**06.12.2026 — kohal: Daniel**
* **Tegime:** Seadistasime labori ruuteri **ASUS RT-BE58U** (`192.168.1.1/24`, DHCP `100–200`, AtomS3R staatiline broneering `192.168.1.20`), ühendasime ruuteri WireGuard VPN Fusion profiiliga (`narva3-wg` → `10.66.66.2`), tegime taaskäivituse taastumise katse, ruutimistabeli analüüsi ja tahtliku katkise marsruudi katse, ning kinnitasime AtomS3R Lab 3 püsivara + HTTPS Postkontori töö uues võrgus.
* **Juhtus (numbrid):** Ruuteri taaskäivituse automaatne WireGuard taastumine kestis **`100 s`** (RTT `27,5 ms`). Katkise marsruudi testis (`narva3-wg` OFF) töötasid LAN (`192.168.1.20`) ja internet (`1.1.1.1`, `4 ms`) edasi, VPN langes `100%` kaoga ja taastus kohe sisselülitamisel. Käivitati puhas 48 h logi ruuteri vastu (`2026-12-06T07:57:06Z`).

**10.12.2026 — kohal: Daniel**
* **Tegime:** Ühendasime MG400 (`192.168.1.6`) ASUS RT-BE58U LAN1 porti ja USB veebikaamera jaamaarvutisse, käivitasime `mg400_grid_website_v20` (`MG400_LAN_PASSWORD` autentimisega pordil `8765`), lisasime jaamaarvuti WireGuard peer'iks (`10.66.66.4`), eksportisime 48 h tunneli logi ning tegime LAN vs VPN latentsuse, mõlema kaamera ja 3× ühenduse katkemise ohutuspeatuse katsed. Varundasime XIAO ESP32S3 kaamera (`COM5`, MAC `1C:DB:D4:44:AD:D8`) 8 MB flashi, uuendasime selle `WIFI_STA` režiimi (`asus_28`, `192.168.1.194`) ning kontrollisime ligipääsu teisest LAN-arvutist (`192.168.1.158` → `http://192.168.1.146:8765`).
* **Juhtus (numbrid):** `tracert 192.168.1.6` = 1 hop (`2 ms`), MG400 pordid `29999/30003/30005` töötasid (`online: true`). LAN latentsus (`30/30`): `min=3,2 / avg=10,5 / max=29,6 ms`; VPN latentsus (`30/30`): `min=62,1 / avg=113,9 / max=1131,9 ms`. USB kaamera (`1280×720`): LAN `6,54 FPS / 4879 kbps`, VPN `6,47 FPS / 4846 kbps` (kaadri viide `145,6 ms`). XIAO kaamera (`320×240` QVGA): LAN `27,66 FPS / 1264 kbps`, VPN `27,09 FPS / 1618 kbps` (kaadri viide `99,2 ms`). Telefonist (4G+ + WireGuard) tehtud `transfer`-liikumiste keskel peatas `disconnect_watchdog.py` roboti **3/3 korda** (`1343 ms`, `1906 ms`, `1860 ms`, `HTTP 200 /api/robot/stop`). Esimese 48 h tunneli kättesaadavus oli **`98,28%`** (`16 982 / 17 280`, RTT avg `29,1 ms`).
* **Otsustasime, ja miks:** Kasutasime MG400 tagasisideks porti `30005` (`200 ms`, `1440 B` kaadrid), kuna port `30004` ei saatnud aktiivses olekus kaadreid. XIAO kaamera viisime AP-režiimist (`192.168.4.1`) `asus_28` WiFi kliendiks (`WIFI_STA`), et kõik seadmed oleksid samas `192.168.1.0/24` ruuterivõrgus; täheldasime, et ESP32 `:81/stream` teenindab korraga ühte vaatajat (teise arvuti jaoks tuleb eelmine voog sulgeda või XIAO lähtestada). Kõik testid on tõendatud CSV-de ja logidega; tag `smart-solutions-lab3` loodud.
