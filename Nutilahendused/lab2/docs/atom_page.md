# AtomS3R Settings & Test Page (`docs/atom_page.md`)

Single unified web page served by AtomS3R on port `80` (reachable at its lab WiFi IP, or via setup AP `AtomS3R-Setup` at `http://192.168.4.1`). Protected with HTTP Basic Auth (username `atom`, password stored in NVS — initial per-device password derived from eFuse MAC, never hardcoded in git). All settings are stored in ESP32 NVS (`Preferences`) — no secrets are stored in git.

## 1. Pressure Sensor (Data-Aq Lab 2)
- **Settings:** Mode (`raw` vs `opamp`), `Vs` (default `5.06 V`), `Rf` (`37.0 kΩ`), `Rg` (`100.0 kΩ`), `Vref` (`0.467 V`), ambient zero baseline.
- **Test button (`GET /api/sensor/test`):** Displays **Raw ADC**, **Voltage (mV)**, and **Pressure (gauge & absolute kPa)** side by side so sensor vs formula errors can be separated immediately.
- **Calibrate button (`POST /api/sensor/calibrate`):** Samples ambient pressure (pump off) to zero gauge pressure.

## 2. Post Office (Postkontor HTTPS)
- **Settings:** Server URL (`https://narva3.roboarena.org`), Device Name (`team-atom`), Atom API Key (`X-Atom-Key`), Poll Interval (`1–60 s`).
- **Test button (`POST /api/post/test`):** Performs one HTTPS poll (verified against ISRG Root X1) and prints the server's JSON response.

## 3. WiFi Settings
- **Settings:** Lab WiFi SSID, Lab WiFi Password, Setup AP Password (change from default before leaving lab).

## 4. USB Serial Commands (`115200 baud`)
- `GET_CHAR` → `CHAR=<c>` (Lab 1 compatibility)
- `STATUS` → WiFi IP, server URL, API key status, poll interval, live sensor reading
- `SET_WIFI=<ssid>|<password>` → save WiFi credentials & reconnect
- `SET_POST=<url>|<api_key>|<interval_sec>` → save Post Office settings
- `POLL_NOW` → trigger an immediate HTTPS poll
- `ROBOT_STATE=<state>` → update robot status reported to Post Office
- `JOB_RESULT=<id>,<done|refused>,<why>` → report completed/refused job back to Post Office

## 05.12 lähtekood (veel flash'imata)

Lisatud veebiparooli vahetuse väli (vähemalt 12 märki; tühi jätab vana). Esialgne MAC-põhine parool pole tugev saladus; muuda see ja AP parool kohapeal, ära avalda lehte internetis. Kohalik HTTP ei krüpteeri Basic Authi. Serveri HTTPS ja X-Atom-Key jäävad eraldi. Olemasolev NVS võib sisaldada vana parooli. Uus lähtekood kontrollib ttl_left ning ei väljasta kaugkirja korral PRINT=; kohalik pikk vajutus jääb samaks. Puhverdatud tulemus tuleb saata enne järgmist polli. Seadme kompileerimine/flash ja füüsiline kontroll jäid lahti.
