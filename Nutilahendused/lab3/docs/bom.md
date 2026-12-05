# Nutikad Lahendused — Labor 3: Komponentide nimekiri (`docs/bom.md`)

Ruuteri ja dropleti annab õppejõud; võrgupoole jaoks lisakomponente ei tellitud.

| Komponent | Kogus | Päritolu | Põhjendus |
| :--- | :---: | :--- | :--- |
| DigitalOcean Droplet (`Narva-VPN3`, `narva3.roboarena.org`) | 1 | Laborist 2 (õppejõult) | WireGuard VPN keskjaam (`wg0`, UDP `51820`) ja 48 h tunneli logija |
| Labori ruuter + LAN kaablid | 1 + 2 | Õppejõult / laborist | Eraldi laborivõrk robotile, jaamale, Atomile ja kaameramoodulile |
| M5Stack Mini 3A Relay Unit + 3/2 solenoidklapp + kaitsediood | 1 | Andmehõive L3 (õppejõult) | Klapi riistvarataimeriga juhtimine Atomi lehelt (`VALVE_PIN`) |
| 405 nm UV LED + draiver | 1 | Andmehõive / 3D L3 tellimus | Liimi kõvendamine Atomi riistvarataimeri ja automaatse väljalülitusega (`UV_LED_PIN`) |
