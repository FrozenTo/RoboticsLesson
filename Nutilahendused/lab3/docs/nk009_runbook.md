# NK-009 Lab 3 Step-by-Step Runbook (`docs/nk009_runbook.md`)

Run these steps on **`NK-009`** (PowerShell, inside your `RoboticsLesson` repo folder) while **MG400 Studio (`:8765`)** and **WireGuard (`10.66.66.2`)** are active.

---

## 0. Pull Latest Code
```powershell
git pull origin main
pip install requests
```

*(Make sure `MG400 Studio` is running with a password set so it binds to `0.0.0.0:8765`, e.g. `$env:MG400_LAN_PASSWORD="yourpassword"; python server.py`, and TCP `8765` is allowed in Windows Firewall.)*

---

## 1. Routing Table & 3 Traceroutes (for `docs/routing.md`)
Write your **predictions first** (how many hops and through which router), then run:

```powershell
# 1) Save NK-009 routing table
route print > Nutilahendused\lab3\docs\nk009_route_print.txt

# 2) Three required traceroutes (station -> robot, droplet, internet)
tracert -d -h 15 192.168.1.6
tracert -d -h 20 narva3.roboarena.org
tracert -d -h 20 1.1.1.1
```
Paste the results + a 1-sentence explanation per routing table row into `Nutilahendused/lab3/docs/routing.md`.

---

## 2. Latency Test — 30 LAN vs 30 VPN
- **LAN baseline** (run on `NK-009` directly against `127.0.0.1` or `192.168.1.10`):
  ```powershell
  python Nutilahendused\lab3\src\measure_latency.py --url http://127.0.0.1:8765/api/state --count 30 --label lan --output Nutilahendused\lab3\data\latency_lan.csv
  ```
- **Over WireGuard VPN** (run from another PC/phone inside the WireGuard tunnel, or via `10.66.66.2:8765` from a second VPN peer):
  ```powershell
  python Nutilahendused\lab3\src\measure_latency.py --url http://10.66.66.2:8765/api/state --count 30 --label vpn --output Nutilahendused\lab3\data\latency_vpn.csv
  ```
Record the printed `min / avg / max` (ms) in `Nutilahendused/lab3/README.md`.

---

## 3. Camera FPS & Bandwidth Test (LAN vs VPN)
Run for 15 seconds on each camera stream (first on LAN `127.0.0.1`, then over VPN `10.66.66.2` from a VPN client):

```powershell
# Overhead USB table camera
python Nutilahendused\lab3\src\measure_cameras.py --url http://127.0.0.1:8765/camera/usb/stream --duration 15

# Tool ESP32 WiFi camera
python Nutilahendused\lab3\src\measure_cameras.py --url http://127.0.0.1:8765/camera/stream --duration 15
```
Record `FPS` and `kbps` for both cameras in `Nutilahendused/lab3/README.md`.

---

## 4. Mid-Move Disconnect Safety Test (3× Required — Someone Must Be at E-Stop!)
1. Start the safety watchdog in a second PowerShell window on `NK-009`:
   ```powershell
   python Nutilahendused\lab3\src\disconnect_watchdog.py --peer 10.66.66.3 --station-url http://127.0.0.1:8765 --timeout-ms 1000
   ```
   *(To test the stop trigger first without moving the robot, add `--always-stop`.)*
2. With **someone physically at the MG400 E-stop** and the overhead camera visible on the phone (4G+, WiFi OFF, WireGuard ON):
   - Start a slow (20 % speed) move from `http://10.66.66.2:8765` on the phone.
   - Mid-move, toggle **WireGuard OFF** on the phone.
   - Verify the watchdog prints `SAFETY STOP triggered ... reaction=... ms` and the robot stops immediately.
3. Repeat **3 times** and log all 3 reaction times in `Nutilahendused/lab3/README.md`.

---

## 5. Auto-Reconnect & Broken-Route Tests
- **Auto-reconnect after reboot:** Reboot `NK-009` (or your lab router once WireGuard is on it) without touching WireGuard manually. Measure how many seconds until `wg show` on `Narva-VPN3` shows a fresh handshake and `10.66.66.2` responds to ping.
- **Break one route on purpose:** Write down your prediction first (which of `{robot, droplet, internet}` will break), temporarily disable/remove one route (e.g. pause WireGuard or remove the `192.168.1.0/24` route), test all three, restore it, and record prediction vs actual in `docs/routing.md`.

---

## 6. After 48 Hours (`2026-12-07 09:05 UTC`)
1. On a machine with SSH access to `Narva-VPN3` (`daniel` or `toomas` via `sudo`), copy `/home/daniel/tunnel_logger/tunnel_48h.csv` from `Narva-VPN3` into `Nutilahendused\lab3\data\tunnel_48h.csv` (and commit/push it so `NK-009` gets it via `git pull`).
2. Run the summary script directly from this repo (no droplet access needed):
   ```powershell
   python Nutilahendused\lab3\src\summarize_tunnel.py Nutilahendused\lab3\data\tunnel_48h.csv
   ```
3. Paste the printed uptime %, RTT min/avg/max, outage count, and longest outage (seconds) into `Nutilahendused/lab3/README.md`.
