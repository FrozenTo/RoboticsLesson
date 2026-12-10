# Lab 3 WireGuard VPN & 48h Tunnel Logger (`docs/vpn_setup.md`)

> **Security rule:** Private keys were generated directly on each device and never copied into git, email, or chat. Only public keys were exchanged.

## 1. Address Plan & Peers (WireGuard Subnet `10.66.66.0/24`)

| Device | Role | WireGuard IP | Public Key | Observed Endpoint (NAT) |
| :--- | :--- | :--- | :--- | :--- |
| **Narva-VPN3** (Droplet) | WireGuard hub/server | `10.66.66.1/24` | `MTaWHng7ZD/DaRVm+sR8ySFFpQ0mDwW7XMyGQbxy4BA=` | `narva3.roboarena.org:51820` (`UDP 51820`) |
| **ASUS RT-BE58U** (Lab Router, 06.12) | Lab router peer (24/7 outbound + keepalive) | `10.66.66.2/32` | `GS+IsPklZ7U2MpbJXmb0JK6TMYW3jLr6I3JalWwkumw=` | `193.40.211.66:47198` (campus NAT; WAN `172.26.0.183`) |
| **Phone** (Mobile Data) | Remote client peer | `10.66.66.3/32` | `ZmIetrzA8eY4gUmkiVNMimHajp7t+WjxjIG9wQ+vMmE=` | `46.131.66.120:3331` (4G+ mobile carrier) |

- **Diagram:** [`network_tunnel.drawio`](network_tunnel.drawio)
- **Lab 2 Post Office (`postkontor.service`):** Remains completely separate on HTTPS (`443/tcp`) and cannot send traffic into `wg0`.
- **Firewall (`ufw` on `Narva-VPN3`):** Default deny incoming & routed; allowed inbound: `22/tcp`, `80/tcp`, `443/tcp`, `51820/udp`; forwarding allowed strictly `in on wg0 out on wg0`.

---

## 2. Where the Tunnel Terminates & Why (Updated 06.12.2026)

- **05.12.2026 (initial test):** Terminated on `NK-009` (`10.66.66.2`). When `NK-009` went to sleep, the tunnel dropped (`10200 s` outage), confirming why a workstation is unsuitable for 24/7 VPN availability.
- **06.12.2026 (production Lab 3 router):** Moved the `10.66.66.2` WireGuard peer onto the dedicated **ASUS RT-BE58U** lab router (Firmware `3.0.0.6.102_40338`, LAN `192.168.1.1/24`, DHCP pool `192.168.1.100–200`, AtomS3R static reservation `192.168.1.20`, Firewall ON, default admin password changed, WAN `172.26.0.183`).
- **Verification on router:** From `Narva-VPN3`, both `ping 10.66.66.2` (`28.4 ms`) and `ping 192.168.1.1` (`28.3 ms`) succeed with `0%` packet loss. Screenshot: [`screenshots/asus_vpn_fusion.jpg`](screenshots/asus_vpn_fusion.jpg).
- **Reboot auto-reconnect test (06.12.2026):** Rebooted ASUS RT-BE58U without manual intervention; `tunnel_48h.csv` dropped from `07:54:07Z` to `07:55:37Z` and automatically reconnected at `07:55:47Z` (**`100 s`** total recovery time, new NAT port `47198`, RTT `27.5 ms`).
- **Clean 24/7 48-hour log start (after reboot test):** `2026-12-06T07:57:06Z` (`ok=1`, `27.5 ms`, completes `2026-12-08T07:57Z`).

---

## 3. `AllowedIPs` Decisions (Route + Access Policy)

| Peer / Config | `AllowedIPs` | Why |
| :--- | :--- | :--- |
| **Droplet → `NK-009` peer** | `10.66.66.2/32, 192.168.1.0/24` | Routes tunnel traffic for the station (`10.66.66.2`) and prepares the lab subnet (`192.168.1.0/24`) for when the tunnel moves to the lab router. |
| **Droplet → Phone peer** | `10.66.66.3/32` | Restricts the phone to its single WireGuard IP; the phone cannot spoof or route any other subnet. |
| **`NK-009` → Droplet peer** | `10.66.66.0/24` | Split-tunnel: only VPN traffic (`10.66.66.x`) goes through WireGuard; normal lab LAN (`192.168.1.6`) and internet traffic stay on `NK-009`'s local interfaces. |
| **Phone → Droplet peer** | `10.66.66.0/24, 192.168.1.0/24` | Split-tunnel: only VPN (`10.66.66.2:8765`) and lab LAN traffic enter the tunnel; regular mobile internet does not transit the droplet. |

---

## 4. Redacted Configs (No Private Keys)

### Droplet (`/etc/wireguard/wg0.conf`)
```ini
[Interface]
Address = 10.66.66.1/24
ListenPort = 51820
PrivateKey = <PRIVATE_KEY_ON_DROPLET_ONLY>

# NK-009 (Lab Station)
[Peer]
PublicKey = 9eHCsRIrGH8XwfV3cilnf7p6CsmiGvSEwxrQoz8/pAQ=
AllowedIPs = 10.66.66.2/32, 192.168.1.0/24

# Phone (Mobile Data Client)
[Peer]
PublicKey = ZmIetrzA8eY4gUmkiVNMimHajp7t+WjxjIG9wQ+vMmE=
AllowedIPs = 10.66.66.3/32
```

### Lab Station (`NK-009`)
```ini
[Interface]
PrivateKey = <PRIVATE_KEY_ON_NK009_ONLY>
Address = 10.66.66.2/24

[Peer]
PublicKey = MTaWHng7ZD/DaRVm+sR8ySFFpQ0mDwW7XMyGQbxy4BA=
Endpoint = narva3.roboarena.org:51820
AllowedIPs = 10.66.66.0/24
PersistentKeepalive = 25
```

### Phone (WireGuard Android App)
```ini
[Interface]
PrivateKey = <PRIVATE_KEY_ON_PHONE_ONLY>
Address = 10.66.66.3/24

[Peer]
PublicKey = MTaWHng7ZD/DaRVm+sR8ySFFpQ0mDwW7XMyGQbxy4BA=
Endpoint = narva3.roboarena.org:51820
AllowedIPs = 10.66.66.0/24, 192.168.1.0/24
PersistentKeepalive = 25
```

---

## 5. Verification Tests (05.12.2026)

### Inside Test (Phone on 4G+ mobile data, WiFi OFF, WireGuard ON)
- Opened `http://10.66.66.2:8765` on phone → `MG400 Studio v1.9.4 (Enabled / idle)` loaded cleanly.
- Screenshot: [`screenshots/phone_vpn_mobile_data.jpg`](screenshots/phone_vpn_mobile_data.jpg)

### Outside Test (WireGuard OFF + Closed-Port Scan on `narva3.roboarena.org`)
- With WireGuard toggled **OFF** on the phone, `http://10.66.66.2:8765` no longer loads.
- External TCP port check against `narva3.roboarena.org` (`174.138.3.104`):

| Port | Expected | Measured Result | Service Behind Port |
| :--- | :--- | :--- | :--- |
| `TCP 22` | Open | **OPEN** | OpenSSH (key-only, root login disabled) |
| `TCP 80` | Open | **OPEN** | Nginx (301 redirect to HTTPS) |
| `TCP 443` | Open | **OPEN** | Nginx HTTPS (Lab 2 Post Office, Basic Auth) |
| `TCP 8765` | Closed | **CLOSED/FILTERED** (timeout 2 s) | Dropped by UFW (`postkontor` bound to `127.0.0.1` only) |
| `TCP 30003` | Closed | **CLOSED/FILTERED** (timeout 2 s) | Dropped by UFW (MG400 motion port never exposed) |
| `TCP 8080` | Closed | **CLOSED/FILTERED** (timeout 2 s) | Dropped by UFW |

- **RTT (`Narva-VPN3` → `10.66.66.2`):** `28.1–31.3 ms`.

---

## 6. 48-Hour Tunnel Logger (`tunnel-logger.service`)

- Script: [`../src/tunnel_logger.py`](../src/tunnel_logger.py) (pings `10.66.66.2` every `10 s`, writes UTC timestamp, `ok`, and `rtt_ms`).
- Summary script: [`../src/summarize_tunnel.py`](../src/summarize_tunnel.py).
- **ASUS RT-BE58U 48h run (`../data/tunnel_48h.csv`):**
  - Started `2026-12-06T07:57:06Z` after measuring the **`100 s`** router reboot auto-reconnect (`07:54:07Z` → `07:55:47Z`).
  - **First 48 hours (`2026-12-06T07:57:06Z` → `2026-12-08T07:56:58Z`):** `17,280` samples, **`98.28%` uptime** (`16,982 / 17,280`), RTT `min=27.0 / avg=29.1 / max=114.0 ms`, `36` outages, longest outage `2,570 s` (`42.8 min`, auto-recovered).
  - **Full exported log (`98.56 h`, `35,482` samples through `2026-12-10T10:30:46Z`):** includes a `47.99 h` router power-off/relocation window (`2026-12-08T10:19:58Z` → `2026-12-10T10:19:06Z`), followed by automatic reconnection at `10:19:16Z`.

---

## 7. ASUS RT-BE58U Deployment & Live Remote Tests (`06–10.12.2026`)

- **Router VPN Fusion (`06.12.2026`):** Moved peer `10.66.66.2/32` (`AllowedIPs = 10.66.66.2/32, 192.168.1.0/24`) onto the **ASUS RT-BE58U** (`wgc5`, `narva3-wg`), with `Internet Connection` (`eth0`) kept as Default Connection so LAN/Internet traffic does not detour through the droplet. Screenshot: [`screenshots/asus_vpn_fusion.jpg`](screenshots/asus_vpn_fusion.jpg).
- **Lab Station PC Peer (`10.66.66.4/32`, `10.12.2026`):** Because stock ASUS VPN Fusion blocks unsolicited inbound `wgc5 → br0` traffic to LAN clients, the station PC running `mg400_grid_website_v20` (`:8765`, protected by `MG400_LAN_PASSWORD` Basic Auth) was added as WireGuard peer `10.66.66.4/32` (`AllowedIPs = 10.66.66.0/24`, keeping LAN `192.168.1.0/24` and Internet direct).
- **Control Latency (`30/30` HTTP 200 each):**
  - LAN (`192.168.1.146:8765/api/state`, [`../data/latency_lan.csv`](../data/latency_lan.csv)): `min=3.2 ms | avg=10.5 ms | max=29.6 ms`.
  - WireGuard VPN (`10.66.66.1` → `10.66.66.4:8765/api/state`, [`../data/latency_vpn.csv`](../data/latency_vpn.csv)): `min=62.1 ms | avg=113.9 ms | max=1131.9 ms`.
- **Both Cameras Over LAN vs WireGuard VPN (`10 s` MJPEG streams + `3×` snapshot delay):**
  - **USB Webcam (`1280×720`):** LAN `6.54 FPS / 4,879 kbps` vs VPN `6.47 FPS / 4,846 kbps`, VPN snapshot delay `145.6 ms` (`85 KB`).
  - **XIAO ESP32S3 WiFi (`320×240` QVGA, migrated to `asus_28` STA, MAC `1C:DB:D4:44:AD:D8`, IP `192.168.1.194`):** LAN `27.66 FPS / 1,264 kbps` vs VPN `27.09 FPS / 1,618 kbps`, VPN snapshot delay `99.2 ms` (`7.4 KB`). *Note: ESP32 `CameraWebServer` `:81/stream` serves one MJPEG viewer at a time; if a second PC sees `503`, closing the first stream or resetting XIAO frees `:81/stream` immediately.*
- **Mid-Move Disconnect Watchdog (`../src/disconnect_watchdog.py`, 3/3 PASS):** Phone (`10.66.66.3`, 4G+ + WireGuard) triggered live MG400 `POST /api/move/transfer` moves; toggling WireGuard OFF mid-move triggered automatic `POST /api/robot/stop` (`HTTP 200`, `busy=True`) in **`1,343 ms`**, **`1,906 ms`**, and **`1,860 ms`** (avg `1,703 ms`).
- **Multi-PC LAN Check:** Second PC (`192.168.1.158`) on `asus_28` opened `http://192.168.1.146:8765` with Basic Auth and viewed both the USB webcam and XIAO camera streams.
