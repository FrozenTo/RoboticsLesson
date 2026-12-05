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

## 2. NAT Observation on `Narva-VPN3`

- **What the droplet sees:** Both WireGuard (`wg show`) and SSH/HTTP connections from the lab arrive with source IP **`193.40.211.66`** (e.g., `NK-009` WireGuard endpoint `193.40.211.66:25511`), **not** `NK-009`'s private LAN IP (`192.168.1.10`) or Atom's hotspot IP (`192.168.137.72`).
- **Why:** `192.168.1.10` and `192.168.137.72` are RFC 1918 private addresses that cannot be routed on the public internet. As outbound packets leave the university/lab network, the campus edge router performs **SNAT/Masquerade**, replacing the private source IP and ephemeral port with its own public IP (`193.40.211.66`) and a tracked port (`25511`).
- **How many times the address is translated:**
  - For `NK-009` → droplet: at least **once** (lab/campus NAT router → `193.40.211.66`).
  - For AtomS3R (`192.168.137.72` on `NK-009`'s Mobile Hotspot) → droplet: **twice** (double NAT: `192.168.137.72` → `NK-009` NAT → campus NAT → `193.40.211.66`).
- **Why replies still return to the right device:** The NAT router stores a stateful translation entry (`private_ip:port ↔ 193.40.211.66:25511`) in its connection-tracking table. When `Narva-VPN3` sends a reply back to `193.40.211.66:25511`, the NAT router looks up the mapping and rewrites the destination back to the original private IP and port. Because NAT entries expire when idle, `NK-009` sends `PersistentKeepalive = 25` so the mapping stays open.

---

## 3. Station (`NK-009`) & Router Routing Tables + 3 Traceroutes (To Fill On Lab Station)

- [ ] Paste `route print` from `NK-009` and routing table from the lab router with a one-sentence explanation per row.
- [ ] Record prediction vs measured `tracert` output for:
  1. `NK-009` → Robot (`192.168.1.6`)
  2. `NK-009` → Droplet (`narva3.roboarena.org`)
  3. `NK-009` → Public internet (`1.1.1.1`)
