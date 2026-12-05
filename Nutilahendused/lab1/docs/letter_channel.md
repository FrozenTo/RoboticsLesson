# Tähe kanal — L1 tegelik lahendus

AtomS3R ↔ jaam: USB CDC, 115200 baud, Windowsis 03.10.2026 COM4. COM-number sõltub arvutist. Jaam → MG400: Ethernet/TCP, robot 192.168.1.6, jaama planeeritud aadress 192.168.1.50/24, gateway puudub. Tegelik IP tuleb jaamas kontrollida.

| Suund | Sõnum | Tähendus |
|---|---|---|
| Jaam → Atom | `GET_CHAR\n` | Küsi valitud märki |
| Atom → jaam | `CHAR=K\n` | Vastus (A–Z või 0–9) |
| Atom → jaam | `PRINT=M\n` | Kohalik pikk vajutus, printimissündmus |

Jaam valideerib märgi, loob 5×7 SVG, teeb IK- ja pen-up eelkontrolli ning alles seejärel võib robotile liigutuse anda. Üks programm korraga; hädastopp ja kohalolev operaator. USB ei ole WiFi/HTTP ega JSON. L2 postkontori `JOB=` / `JOB_RESULT=` on eraldi protokoll, mitte L1 `PRINT=`.

Allikad: [atom_letter.py](../../../MG400%20python%20apps/atom_letter.py), [arenduspäevik](../../development-log.md), [skeem](../First%20diagram.drawio).
