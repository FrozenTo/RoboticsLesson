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

### Route C: Station (`NK-009`) → Robot (`192.168.1.6`) + Station & Router Routing Tables (Pending `NK-009` Access)
- **Prediction for `NK-009` → `192.168.1.6`:** **1 hop** (`< 1 ms`), directly on the `192.168.1.0/24` Ethernet link without passing through any router.
- [ ] Run `route print` and `tracert -d 192.168.1.6` on `NK-009` (see `docs/nk009_runbook.md`), plus capture the dedicated lab router's routing table once deployed.
