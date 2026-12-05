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
