# Routing Tables & NAT Analysis (`docs/routing.md`)

## 1. Droplet (`Narva-VPN3`) Routing Table (`ip route`, 05.12.2026)

```text
default via 174.138.0.1 dev eth0 proto static
10.18.0.0/16 dev eth0 proto kernel scope link src 10.18.0.7
10.66.66.0/24 dev wg0 proto kernel scope link src 10.66.66.1
10.110.0.0/20 dev eth1 proto kernel scope link src 10.110.0.4
174.138.0.0/20 dev eth0 proto kernel scope link src 174.138.3.104
192.168.1.0/24 dev wg0 scope link
```

| Route | Explanation |
| :--- | :--- |
| `default via 174.138.0.1 dev eth0` | Any destination without a more specific match goes out `eth0` to DigitalOcean's gateway (`174.138.0.1`) toward the public internet. |
| `10.18.0.0/16 dev eth0 src 10.18.0.7` | DigitalOcean internal anchor subnet on `eth0` (used for Reserved IP `143.198.250.135` routing). |
| `10.66.66.0/24 dev wg0 src 10.66.66.1` | WireGuard VPN subnet: packets for `NK-009` (`10.66.66.2`) and Phone (`10.66.66.3`) are encrypted and sent over `wg0`. |
| `10.110.0.0/20 dev eth1 src 10.110.0.4` | DigitalOcean private VPC interface (`eth1`), unused by Lab 3. |
| `174.138.0.0/20 dev eth0 src 174.138.3.104` | Droplet's directly attached public IPv4 subnet on `eth0`. |
| `192.168.1.0/24 dev wg0` | Lab LAN subnet routed into `wg0` toward the `NK-009`/router peer (added automatically by `wg-quick` from `AllowedIPs`). |

---

## 1.5. ASUS RT-BE58U Lab Router Routing Table (`System Log → Routing Table`, 06.12.2026)

Screenshot: [`screenshots/asus_routing_table.jpg`](screenshots/asus_routing_table.jpg)

```text
Destination     Gateway         Genmask         Flags Metric Ref    Use Type Iface
default         172.26.0.1      0.0.0.0         UG    0      0        0 WAN0 eth0
10.66.66.0      *               255.255.255.0   U     0      0        0      wgc5
172.17.0.34     172.26.0.1      255.255.255.255 UGH   0      0        0 WAN0 eth0
172.26.0.0      *               255.255.254.0   U     0      0        0 WAN0 eth0
172.26.0.1      *               255.255.255.255 UH    0      0        0 WAN0 eth0
192.168.1.0     *               255.255.255.0   U     0      0        0 LAN  br0
193.40.5.99     172.26.0.1      255.255.255.255 UGH   1      0        0 WAN0 eth0
```

| Row | Explanation |
| :--- | :--- |
| `default via 172.26.0.1 (WAN0 eth0)` | All general internet traffic leaves the router's WAN port (`eth0`) to the campus gateway `172.26.0.1`. |
| `10.66.66.0/24 (wgc5)` | WireGuard VPN subnet: packets for the droplet (`10.66.66.1`) and remote phone (`10.66.66.3`) go directly into the WireGuard client interface `wgc5`. |
| `172.17.0.34/32 via 172.26.0.1 (WAN0 eth0)` | Host route to the campus internal DNS/network server via the WAN gateway. |
| `172.26.0.0/23 (WAN0 eth0)` | Directly connected campus WAN subnet (`172.26.0.0–172.26.1.255`, where the router holds `172.26.0.183`). |
| `172.26.0.1/32 (WAN0 eth0)` | Direct host route to the upstream campus gateway on `eth0`. |
| `192.168.1.0/24 (LAN br0)` | Directly connected lab LAN bridge (`br0`, Ethernet LAN1–4 + 2.4/5 GHz WiFi) where MG400 (`.6`), `NK-009` (`.10`), AtomS3R (`.20`), and XIAO camera (`.21`) live. |
| `193.40.5.99/32 via 172.26.0.1 (WAN0 eth0)` | Host route to the University of Tartu / EENet DNS server via the WAN gateway. |

---

## 2. NAT Observation on `Narva-VPN3`

- **What the droplet sees:** Both WireGuard (`wg show`) and SSH/HTTP connections from the lab arrive with source IP **`193.40.211.66`** (e.g., `NK-009` WireGuard endpoint `193.40.211.66:25511`), **not** `NK-009`'s private LAN IP (`192.168.1.10`) or Atom's hotspot IP (`192.168.137.72`).
- **Why:** `192.168.1.10` and `192.168.137.72` are RFC 1918 private addresses that cannot be routed on the public internet. As outbound packets leave the university/lab network, the campus edge router performs **SNAT/Masquerade**, replacing the private source IP and ephemeral port with its own public IP (`193.40.211.66`) and a tracked port (`25511`).
- **How many times the address is translated:**
  - For `NK-009` → droplet: at least **once** (lab/campus NAT router → `193.40.211.66`).
  - For AtomS3R (`192.168.137.72` on `NK-009`'s Mobile Hotspot) → droplet: **twice** (double NAT: `192.168.137.72` → `NK-009` NAT → campus NAT → `193.40.211.66`).
- **Why replies still return to the right device:** The NAT router stores a stateful translation entry (`private_ip:port ↔ 193.40.211.66:25511`) in its connection-tracking table. When `Narva-VPN3` sends a reply back to `193.40.211.66:25511`, the NAT router looks up the mapping and rewrites the destination back to the original private IP and port. Because NAT entries expire when idle, `NK-009` sends `PersistentKeepalive = 25` so the mapping stays open.

---

## 3. Traceroute Measurements (Campus Network — 05.12.2026)

Measured from a laptop on the Narva College campus network (`172.26.4.x`, behind the same `193.40.211.65` / `.66` edge router as `NK-009`).

### Route A: Campus PC → Droplet (`narva3.roboarena.org` / `174.138.3.104`)
- **Prediction:** ~8–12 hops via local campus gateway → UT/EENet → European transit → DigitalOcean (~30 ms).
- **Measured (`tracert -d -h 15 -w 1000 narva3.roboarena.org`):** **12 hops, 28–29 ms** (matches prediction; hops 9–11 are DigitalOcean internal routers that drop ICMP TTL-exceeded):
  ```text
   1     1 ms     1 ms     1 ms  172.26.4.1       (local campus gateway)
   2     2 ms     2 ms     2 ms  193.40.211.65    (Narva College / UT edge gateway)
   3     5 ms     5 ms     5 ms  193.40.133.101   (EENet / UT backbone)
   4     8 ms     7 ms     7 ms  216.66.93.141    (transit)
   5    32 ms    31 ms    32 ms  184.105.80.36    (transit)
   6    30 ms    30 ms    30 ms  184.104.198.146  (transit)
   7    31 ms    30 ms    28 ms  184.104.198.56   (transit)
   8    28 ms    27 ms    27 ms  185.1.240.126    (IXP / DigitalOcean edge)
   9     *        *        *     Request timed out.
  10     *        *        *     Request timed out.
  11     *        *        *     Request timed out.
  12    29 ms    29 ms    28 ms  174.138.3.104    (Narva-VPN3 droplet)
  ```

### Route B: Campus PC → Public Internet (`1.1.1.1`)
- **Prediction:** ~6–10 hops via campus gateway → EENet → ISP → Cloudflare (~10–20 ms).
- **Measured (`tracert -d -h 15 -w 1000 1.1.1.1`):** **5 hops, 4–5 ms** (shorter and faster than predicted because Cloudflare `1.1.1.1` is anycast-peered locally near EENet):
  ```text
   1     1 ms     1 ms     1 ms  172.26.4.1
   2     2 ms     2 ms     2 ms  193.40.211.65
   3     5 ms     5 ms     5 ms  193.40.133.101
   4    23 ms     5 ms     4 ms  213.184.52.32
   5     5 ms     4 ms     4 ms  1.1.1.1
  ```

### Route C: Station PC (`192.168.1.146`) → Robot (`192.168.1.6`) + Station Routing Table (`10.12.2026`)
- **Prediction:** **1 hop** (`~1–2 ms`), directly on the `192.168.1.0/24` LAN without routing through any external gateway.
- **Measured (`tracert -d -h 5 -w 1000 192.168.1.6`):** **1 hop, `2 ms`** (exact match):
  ```text
   1     2 ms     2 ms     2 ms  192.168.1.6
  ```
- **Station IPv4 Routing Table (`route print -4`, key active routes):**
  ```text
  Network Destination        Netmask          Gateway       Interface  Metric
            0.0.0.0          0.0.0.0      192.168.1.1    192.168.1.146     35
        192.168.1.0    255.255.255.0         On-link     192.168.1.146    291
      192.168.1.146  255.255.255.255         On-link     192.168.1.146    291
  ```
  - `192.168.1.0/24 On-link` → MG400 (`192.168.1.6`) and AtomS3R (`192.168.1.20`) are reached directly on the ASUS RT-BE58U LAN segment (`1 hop`).
  - `0.0.0.0/0 -> 192.168.1.1` → All non-LAN traffic (Internet / Droplet) exits via the ASUS RT-BE58U gateway (`192.168.1.1`).

---

## 5. Intentional Broken-Route Test (`06.12.2026`, ASUS RT-BE58U)

**Action:** Temporarily toggled WireGuard VPN Fusion profile `narva3-wg` **OFF** on the ASUS RT-BE58U router (`192.168.1.1`), removing the `10.66.66.0/24 -> wgc5` tunnel route, while keeping LAN (`br0`) and WAN (`eth0`) up.

| Target | Prediction (before) | Measured (with `narva3-wg` OFF) | After restoring `narva3-wg` ON | Match? |
|---|---|---|---|---|
| **LAN / AtomS3R (`192.168.1.20`)** | Still works (`192.168.1.0/24` on `br0`) | **Works** (`2/2` replies, `0%` loss, avg `97 ms`) | Works | Yes |
| **Public Internet (`1.1.1.1` & `narva3.roboarena.org`)** | Still works (`0.0.0.0/0` via `172.26.0.1` on `eth0` WAN0) | **Works** (`1.1.1.1`: `2/2`, `4 ms`; HTTPS `401` in `0.160 s`) | Works | Yes |
| **VPN Tunnel (`Narva-VPN3` → `10.66.66.2`)** | Stops working (`100%` loss, `wgc5` route gone) | **Down** (`0/2` replies, `100%` packet loss) | **Restored** (`2/2`, `27.9 ms` avg) | Yes |
| **VPN → Lab Router (`Narva-VPN3` → `192.168.1.1`)** | Stops working (`100%` loss) | **Down** (`0/2` replies, `100%` packet loss) | **Restored** (`2/2`, `27.3 ms` avg) | Yes |

**Takeaway:** Because `Internet Connection` (`eth0`) is the default route and `192.168.1.0/24` is directly connected on `br0`, tearing down the WireGuard tunnel (`wgc5`) cleanly isolates only the remote VPN path without disrupting local lab devices (AtomS3R/robot LAN) or normal WAN Internet access. Restoration was immediate (`tunnel_48h.csv` recorded a single 10 s dip at `2026-12-06T08:25:36Z` and returned `ok=1, 27.5 ms` at `08:25:46Z`).
