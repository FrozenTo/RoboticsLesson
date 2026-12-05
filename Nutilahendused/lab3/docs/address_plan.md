# Lab 3 Address Plan (`docs/address_plan.md`)

## 1. Decision on MG400 IP (`192.168.1.6`)
The Dobot MG400 arrives pre-configured with static IP **`192.168.1.6`** on LAN1.
- **Decision:** Build the lab router subnet around **`192.168.1.0/24`** instead of changing the MG400's internal IP.
- **Trade-off / cost:** Avoids reconfiguring the shared robot controller (which could break Lab 1/2 scripts or other sessions), at the cost of ensuring our router's WAN side uses a different subnet from `192.168.1.0/24` (campus Ethernet/WiFi is on `10.x` / `172.x` / `193.40.x`, so there is no overlap).

---

## 2. Current & Planned Device Address Table

| Device | Interface / Network | IP Address | Subnet Mask | Assigned By | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Narva-VPN3** (Droplet) | Public `eth0` | `174.138.3.104` | `/20` (`255.255.240.0`) | DigitalOcean (static) | DNS A record for `narva3.roboarena.org` |
| **Narva-VPN3** (Droplet) | Reserved IP | `143.198.250.135` | `/32` | DigitalOcean (Reserved) | Stable SSH/management IP |
| **Narva-VPN3** (Droplet) | WireGuard `wg0` | `10.66.66.1` | `/24` (`255.255.255.0`) | Static (`wg0.conf`) | WireGuard hub listening on `UDP 51820` |
| **Campus / Lab NAT** | Edge WAN | `193.40.211.66` | Public | University network | Observed NAT source IP on droplet |
| **Lab Router** *(planned)* | LAN side | `192.168.1.1` | `/24` (`255.255.255.0`) | Static (router admin) | Default gateway + DHCP server for `192.168.1.0/24` |
| **Dobot MG400 Robot** | Ethernet (LAN1) | `192.168.1.6` | `/24` (`255.255.255.0`) | Static (robot firmware) | Ports `29999`, `30003`, `30004` |
| **NK-009** (Lab Station) | Ethernet (Lab LAN) | `192.168.1.10` *(L1: `.50`)* | `/24` (`255.255.255.0`) | Static / DHCP reservation | Runs `MG400 Studio v1.9.4 (:8765)` + `atom_bridge.py` |
| **NK-009** (Lab Station) | WireGuard tunnel | `10.66.66.2` | `/24` (`255.255.255.0`) | Static (WireGuard) | `PersistentKeepalive = 25`; moves to router when deployed |
| **NK-009** (Lab Station) | Windows Mobile Hotspot | `192.168.137.1` | `/24` (`255.255.255.0`) | Windows ICS (temporary) | Temporary WiFi uplink for AtomS3R until lab router is active |
| **M5Stack AtomS3R** | Lab WiFi *(current: hotspot)* | `192.168.137.72` *(planned: `192.168.1.20`)* | `/24` (`255.255.255.0`) | DHCP reservation (MAC `98:88:e0:0e:ea:ec`) | Polls HTTPS Postkontor; serves local Atom page on `:80` |
| **XIAO ESP32S3 Camera** | Lab WiFi *(planned)* | `192.168.1.21` *(current AP: `192.168.4.1`)* | `/24` (`255.255.255.0`) | DHCP reservation (router) | Tool-tip MJPEG stream, stays inside lab LAN |
| **Phone** (Remote Client) | 4G+ Mobile Data | `46.131.66.120` (dynamic) | Carrier NAT | Mobile carrier | WiFi OFF during remote tests |
| **Phone** (Remote Client) | WireGuard tunnel | `10.66.66.3` | `/24` (`255.255.255.0`) | Static (WireGuard) | Reaches `http://10.66.66.2:8765` through `wg0` |

## 3. Topology Diagram
![Lab 3 WireGuard & Network Topology](network_tunnel.png)

Editable source: [`network_tunnel.drawio`](network_tunnel.drawio)
