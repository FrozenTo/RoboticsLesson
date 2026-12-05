# Lab 3 WireGuard VPN & 48h Tunnel Logger (`docs/vpn_setup.md`)

> **Security rule:** Private keys were generated directly on each device and never copied into git, email, or chat. Only public keys were exchanged.

## 1. Address Plan & Peers (WireGuard Subnet `10.66.66.0/24`)

| Device | Role | WireGuard IP | Public Key | Observed Endpoint (NAT) |
| :--- | :--- | :--- | :--- | :--- |
| **Narva-VPN3** (Droplet) | WireGuard hub/server | `10.66.66.1/24` | `MTaWHng7ZD/DaRVm+sR8ySFFpQ0mDwW7XMyGQbxy4BA=` | `narva3.roboarena.org:51820` (`UDP 51820`) |
| **NK-009** (Lab Station) | Lab peer (outbound + keepalive) | `10.66.66.2/32` | `9eHCsRIrGH8XwfV3cilnf7p6CsmiGvSEwxrQoz8/pAQ=` | `193.40.211.66:25511` (lab NAT) |
| **Phone** (Mobile Data) | Remote client peer | `10.66.66.3/32` | `ZmIetrzA8eY4gUmkiVNMimHajp7t+WjxjIG9wQ+vMmE=` | `46.131.66.120:3331` (4G+ mobile carrier) |

- **Diagram:** [`network_tunnel.drawio`](network_tunnel.drawio)
- **Lab 2 Post Office (`postkontor.service`):** Remains completely separate on HTTPS (`443/tcp`) and cannot send traffic into `wg0`.
- **Firewall (`ufw` on `Narva-VPN3`):** Default deny incoming & routed; allowed inbound: `22/tcp`, `80/tcp`, `443/tcp`, `51820/udp`; forwarding allowed strictly `in on wg0 out on wg0`.

---

## 2. Where the Tunnel Terminates & Why

Currently, the lab end of the WireGuard tunnel terminates directly on the **lab workstation `NK-009` (`10.66.66.2`)** rather than on a dedicated router, because the lab router has not been deployed into the subnet yet.

**What this changes for remote access:**
- Because Windows on `NK-009` does **not** forward IPv4 packets between its WireGuard adapter (`10.66.66.2`) and its Ethernet/LAN adapter (`192.168.1.10`) by default, **only services running on `NK-009` itself** (specifically `MG400 Studio v1.9.4` on `10.66.66.2:8765`, which proxies the cameras and robot UI) are reachable from the phone.
- Neither the MG400 robot (`192.168.1.6`) nor the AtomS3R or tool camera can be reached directly from the phone over raw IP — which intentionally limits the remote attack surface to `NK-009`'s web interface.
- Once the dedicated lab router is configured with WireGuard, moving the `10.66.66.2` peer onto the router will allow routed access to `192.168.1.0/24` according to `AllowedIPs`.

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
- **Clean 48h log start:** `2026-12-05T09:05:31Z` (first sample: `ok=1`, `28.1 ms`).
- Output on droplet: `/home/daniel/tunnel_logger/tunnel_48h.csv` (to be exported to `data/tunnel_48h.csv` after 48 h).
