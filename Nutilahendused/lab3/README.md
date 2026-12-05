# Nutikad Lahendused — Labor 3: Ruuter ja VPN

**Meeskond:** Failed Cube  
**Droplet:** `narva3.roboarena.org` (Reserved IP `143.198.250.135`, `eth0` IP `174.138.3.104`, hostname `Narva-VPN3`)  
**Staatus:** WireGuard VPN tunnel (`Narva-VPN3` ↔ `NK-009` ↔ telefon) töötab ja testitud; 48 h tunneli logija käivitatud (`2026-12-05T09:05:31Z`).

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

### 48-tunni tunneli logija (`src/tunnel_logger.py`, `src/summarize_tunnel.py`)
- Teenus `tunnel-logger.service` jookseb dropletis `Narva-VPN3` ja pingib `10.66.66.2` iga **10 sekundi** tagant.
- Puhas 48 h mõõtmine käivitati **`2026-12-05T09:05:31Z`**; vahekontroll `2026-12-05T10:00Z`: **`331/331` (`100,00 %` kättesaadavus), `0` katkestust, RTT `min=28,1 / avg=29,8 / max=116,0 ms`**.
- Pärast 48 h täitumist (`2026-12-07T09:05Z`) kopeeritakse `/home/daniel/tunnel_logger/tunnel_48h.csv` failiks `data/tunnel_48h.csv`.

### Labor 3 tööriistad ja püsivara (valmis ja kompileeritud)
- **AtomS3R Labor 3 püsivara (`firmware/`, [`docs/atom_page.md`](docs/atom_page.md)):**
  - Ühtne Basic Auth parooliga veebileht + ESP32 riistvarataimerid (`esp_timer`) nii **solenoidklapile** (`VALVE_PIN=2`, impulss `10..5000 ms`) kui ka **405 nm UV LED-ile** (`UV_LED_PIN=1`, põlemisaeg `50..30000 ms`, automaatne väljalülitus sõltumata brauserist/WiFi-st).
  - Toetab Andmehõive L3 JSON serial-käske (`{"cmd":"dispense","ms":200}`, `{"cmd":"uv","ms":5000}`, `{"cmd":"clear"}`).
- **Ühenduse katkemise ohutusvalvur (`src/disconnect_watchdog.py`):** jälgib `NK-009` peal kaug-peer'i (`10.66.66.3`) ja saadab roboti liikumise ajal ühenduse katkemisel (`>1000 ms`) automaatselt `POST /api/robot/stop`.
- **Mõõteskriptid:** `src/measure_latency.py` (30 LAN vs 30 VPN latentsuse CSV) ja `src/measure_cameras.py` (MJPEG FPS + ribalaius kbps).
- **BOM:** [`docs/bom.md`](docs/bom.md).

---

## 2. Veel teha (Labor 3 kontrollnimekiri)

- [ ] Aadressiplaan tabelina ja `draw.io` skeemina + ruuteri seadistus (kui tunnel liigutatakse jaamalt ruuterisse)
- [ ] `docs/routing.md`: jaama ja ruuteri ruutimistabelid, 3 teekonna ennustused vs `traceroute` tulemused, NAT selgitus (`193.40.211.66`)
- [ ] Ruuteri/jaama taaskäivituse automaatse taastumise aja mõõtmine + ühe marsruudi meelega katki tegemine
- [ ] Latentsuse mõõtmine: 30 vajutust labori võrgus vs 30 läbi VPN-i (`data/`)
- [ ] Mõlema kaamera viide, FPS ja ribalaius läbi VPN-i (mobiilse andmesidega)
- [ ] Ühenduse katkemise ohutuspeatus keset liigutust (implementeeritud ja 3 korda testitud)
- [ ] 48 h logi eksport `data/tunnel_48h.csv` + kättesaadavus % ja pikim katkestus
- [ ] Ohutuskokkuleppe täiendamine otsejuhtimise jaoks
- [ ] AtomS3R lehe täiendamine: solenoidklapi ja UV LED-i seaded ja testinupud (`docs/atom_page.md`, `firmware/`)
- [ ] `docs/bom.md` + `AGENTS.md` + tag `smart-solutions-lab3`

---

## 3. Arenduspäevik

**05.12.2026 — kohal: Daniel**
* **Tegime:** Paigaldasime `Narva-VPN3` dropletile WireGuardi (`wg0`, `10.66.66.1/24`, UDP `51820`), avasime UFW-s pordi `51820/udp` ja lubasime `wg0 -> wg0` edastamise. Seadistasime WireGuardi kliendid `NK-009`-s (`10.66.66.2`) ja telefonis (`10.66.66.3`), avasime `NK-009` tulemüüris TCP pordi `8765`, tegime seest (4G+ + VPN) ja väljast (VPN väljas) testid ning käivitasime 48 h ping-logija (`tunnel-logger.service`).
* **Juhtus (numbrid):** Mõlemad peer'id tegid handshake'i. `NK-009` paistab dropletile labori NAT aadressilt `193.40.211.66`, telefon mobiili IP-lt `46.131.66.120`. Tunneli RTT `Narva-VPN3` → `10.66.66.2` oli `28.1–31.3 ms`. Telefonis (4G+, WiFi väljas, VPN sees) avanes `http://10.66.66.2:8765` (`MG400 Studio v1.9.4`); VPN-i väljalülitamisel leht enam ei avanenud. Puhas 48 h logi algas `2026-12-05T09:05:31Z`.
* **Otsustasime, ja miks:** Kasutasime `download.wireguard.com` ülikooli võrgu bloki tõttu dropleti kaudu alla laetud ametlikku offline MSI paigaldajat (`wireguard-amd64-1.1.1.msi`). Privaatvõtmeid ei kopeeritud kordagi ühestki seadmest välja.
* **Lahti järgmiseks korraks:** Lisada `MG400_LAN_PASSWORD` parool `NK-009` serverile, mõõta latentsused ja kaamerad üle VPN-i, teha ruutimistabeli/traceroute analüüs (`docs/routing.md`), testida ühenduse katkemist keset liigutust, lisada Atomile klapi ja UV LED-i juhtimine ning eksportida 48 h `tunnel_48h.csv`.
