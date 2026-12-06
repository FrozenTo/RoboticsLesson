# AtomS3R Unified Settings & Test Page — Lab 3 (`docs/atom_page.md`)

Single unified web page served by AtomS3R on port `80` (HTTP Basic Auth: username `atom`, per-device NVS password — no hardcoded secrets in git).

## 1. Solenoid Valve (Lab 3)
- **Pin:** `VALVE_PIN` (default `GPIO2`, M5Stack Mini 3A Relay Unit; configurable in `platformio.ini`).
- **Settings:** Pulse length (`ms`, default `200 ms`), max allowed pulse (`ms`, hard cap `5000 ms`).
- **Test button (`POST /api/valve/test`):** Triggers one hardware-timed pulse via ESP32 `esp_timer_start_once`, closing the valve automatically regardless of main loop/WiFi state.
- **Serial JSON command:** `{"cmd":"dispense","ms":200}` (and `{"cmd":"clear"}` to force both outputs OFF).

## 2. UV LED 405 nm (Lab 3)
- **Pin:** `UV_LED_PIN` (default `GPIO1`, LED driver input; configurable in `platformio.ini`).
- **Settings:** Burn time (`ms`, default `3000 ms`), hard max burn limit (`ms`, hard cap `30000 ms`).
- **Test button (`POST /api/uv/test`):** **In-room only** (405 nm eye protection + light shield).
- **Non-negotiable auto-shutoff:** Timed by ESP32 hardware timer (`esp_timer_start_once`). Even if the browser tab is closed, phone loses WiFi, or serial disconnects mid-burn, the Atom turns `UV_LED_PIN` `LOW` automatically when the timer expires.
- **Serial JSON command:** `{"cmd":"uv","ms":5000}` | `{"cmd":"clear"}`.
- **Emergency OFF (`POST /api/outputs/stop`):** Immediately cancels both timers and drives `VALVE_PIN` and `UV_LED_PIN` `LOW`.

## 3. Pressure Sensor (Lab 2) & Post Office / WiFi (Lab 2)
- Preserved on the same page: live ADC / mV / kPa readout (`GET /api/sensor/test`), ambient zero calibration (`POST /api/sensor/calibrate`), Post Office HTTPS URL + API key + poll test (`POST /api/post/test`), and WiFi settings.
- Post Office (`narva3.roboarena.org`) **never** accepts `uv` or `dispense` commands.

## 4. Real Hardware Verification on AtomS3R (`COM4`, 05.12.2026)
Flashed `Nutilahendused/lab3/firmware` (`esptool v5.7.0`, hash verified, 8 MB Lab 2 backup saved locally) and tested over USB CDC (`115200 baud`, before wiring physical valve/UV load):
- `GET_CHAR` → `CHAR=A` (Lab 1 protocol preserved).
- `{"cmd":"dispense","ms":400}` → `VALVE_PULSE ms=400 pin=2` (`{"ok":true}`), hardware timer returned `valve=0` automatically.
- `{"cmd":"uv","ms":1000}` → `UV_BURN ms=1000 pin=1 (auto-off armed)`: `STATUS` showed `uv=1` during burn and automatically returned to `uv=0` after 1.2 s with **no off command sent** (proving Atom-side auto-shutoff independent of browser/host).
- `{"cmd":"uv","ms":99999}` → rejected (`{"ok":false,"error":"UV burn must be 50..15000 ms"}`).
- `{"cmd":"uv","ms":5000}` followed immediately by `{"cmd":"clear"}` → `{"ok":true,"cmd":"clear"}`, `STATUS` confirmed immediate `uv=0`.
- **ASUS RT-BE58U LAN verification (`06.12.2026`):** Connected to `asus_28`, assigned static DHCP IP **`192.168.1.20`** (MAC `98:88:E0:0E:EA:EC`), verified HTTP Basic Auth login on `http://192.168.1.20/api/config` (`200 OK`, `wifi_connected: true`, `server_ok: true` against `https://narva3.roboarena.org`).
- *Still pending:* oscilloscope pin/coil timing measurement once the M5Stack Mini 3A Relay Unit, 3/2 solenoid valve (with flyback diode), and 405 nm UV LED driver are wired.
