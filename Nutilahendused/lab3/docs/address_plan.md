# Lab 3 Address Plan (`docs/address_plan.md`)

## 1. Decision on MG400 IP (`192.168.1.6`)
The Dobot MG400 arrives pre-configured with static IP **`192.168.1.6`** on LAN1.
- **Decision:** Build the lab router subnet around **`192.168.1.0/24`** instead of changing the MG400's internal IP.
- **Trade-off / cost:** Avoids reconfiguring the shared robot controller (which could break Lab 1/2 scripts or other sessions), at the cost of ensuring our router's WAN side uses a different subnet from `192.168.1.0/24` (campus Ethernet/WiFi is on `10.x` / `172.x` / `193.40.x`, so there is no overlap).

---

## 2. Deployed Device Address Table (`06–10.12.2026`)

| Device | Interface / Network | IP Address | Subnet Mask | Assigned By | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Narva-VPN3** (Droplet) | Public `eth0` | `174.138.3.104` | `/20` (`255.255.240.0`) | DigitalOcean (static) | DNS A record for `narva3.roboarena.org` |
| **Narva-VPN3** (Droplet) | Reserved IP | `143.198.250.135` | `/32` | DigitalOcean (Reserved) | Stable SSH/management IP |
| **Narva-VPN3** (Droplet) | WireGuard `wg0` | `10.66.66.1` | `/24` (`255.255.255.0`) | Static (`wg0.conf`) | WireGuard hub listening on `UDP 51820` |
| **Campus / Lab NAT** | Edge WAN | `193.40.211.66` | Public | University network | Observed NAT source IP on droplet |
| **ASUS RT-BE58U** (Lab Router) | LAN (`br0`, SSID `asus_28`) | `192.168.1.1` | `/24` (`255.255.255.0`) | Static (router admin) | Default gateway + DHCP pool `192.168.1.100–200`, Firewall ON |
| **ASUS RT-BE58U** (Lab Router) | WireGuard (`wgc5`) | `10.66.66.2` | `/32` | Static (VPN Fusion) | `narva3-wg`, routes `192.168.1.0/24`; reboot auto-reconnect = `100 s` |
| **Dobot MG400 Robot** | Ethernet (ASUS LAN1) | `192.168.1.6` | `/24` (`255.255.255.0`) | Static (robot firmware) | Ports `29999`, `30003`, `30004`/`30005` (`tracert` = 1 hop, `2 ms`) |
| **Lab Station PC** (`MG400 Studio`) | WiFi (`asus_28`) | `192.168.1.146` *(NK-009: `.10`)* | `/24` (`255.255.255.0`) | DHCP (`asus_28`) | Runs `mg400_grid_website_v20 (:8765)` with Basic Auth + USB webcam |
| **Lab Station PC** | WireGuard tunnel | `10.66.66.4` | `/32` | Static (WireGuard) | `AllowedIPs = 10.66.66.0/24`; exposes `:8765` to VPN peers (`10.66.66.1`, `.3`) |
| **Second LAN PC** (Client) | WiFi (`asus_28`) | `192.168.1.158` | `/24` (`255.255.255.0`) | DHCP (`asus_28`) | Verified LAN access to `http://192.168.1.146:8765` (UI + USB + XIAO cameras) |
| **M5Stack AtomS3R** | WiFi (`asus_28`) | `192.168.1.20` | `/24` (`255.255.255.0`) | Static DHCP (MAC `98:88:E0:0E:EA:EC`) | Polls HTTPS Postkontor (`server_ok: true`); local page on `:80` |
| **XIAO ESP32S3 Camera** | WiFi (`asus_28`, STA mode) | `192.168.1.194` *(planned static: `.21`)* | `/24` (`255.255.255.0`) | DHCP (MAC `1C:DB:D4:44:AD:D8`) | Migrated from AP `192.168.4.1` to `asus_28` STA (`10.12.2026`); `:81/stream`, `/capture` |
| **Phone** (Remote Client) | 4G+ Mobile Data | `46.131.66.120` (dynamic) | Carrier NAT | Mobile carrier | WiFi OFF during remote tests |
| **Phone** (Remote Client) | WireGuard tunnel | `10.66.66.3` | `/32` | Static (WireGuard) | Reaches `http://10.66.66.4:8765` through `wg0`; tested 3/3 watchdog stops |

## 3. Topology Diagram
![Lab 3 WireGuard & Network Topology](network_tunnel.png)

Editable source: [`network_tunnel.drawio`](network_tunnel.drawio)
