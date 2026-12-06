# Andmehõive Labor 3 — katseandmed

Tilga ja paigutuse jaoks on siin **päistega CSV mallid**, mitte doseerimise katsetulemused:

- [`drops.csv`](drops.csv) — iga tilga ID, plaadi asukoht, otsik, rõhk, impulss, mõõtkava, pindala ja ruumala ning seos päris rõhukõvera failiga.
- [`placement.csv`](placement.csv) — ekraanimudelile asetatud klaasi all olev laigu pindala, nihe x/y ning serva puudutamise info.
- [`../docs/latency.csv`](../docs/latency.csv) — IRQ/polling reageerimisaja katsed; ainult siis, kui reaalne ostsilloskoobi mõõtmine olemas.

Õppejõu nõue: vähemalt 5 impulsi pikkust, **10 tilka iga pikkuse kohta**; lisaks teine otsik või rõhk 3 pikkusega. Ülesanne nõuab ka iga tilga päris 100 Hz rõhukõverat ning pildilt mõõdetud pindalat ja vastava plaadi vahetüki kõrgust.

Kuni päris tilgaandmeid pole, **ära lisa täidetud näidisridu** ega märgi vaatlusandmeid kinnitatuks.

## 05.12.2026 — uued päris 100 Hz failid

Uus mõõteseeria, mitte arhiivifailide teisendus: [raw_atm_01.csv](raw_atm_01.csv), [raw_vacuum_01.csv](raw_vacuum_01.csv), [raw_blow_01.csv](raw_blow_01.csv), [opamp_atm_02.csv](opamp_atm_02.csv), [opamp_vacuum_01.csv](opamp_vacuum_01.csv), [opamp_blow_01.csv](opamp_blow_01.csv). Kokku 18 007 rida, 0 seq lünka, keskmine t_ms samm 10 ms; kolmes failis jitter 2–17 ms. Ainult OPAMP atmosfäär ja vaakum on cal_ok=1 (6002 rida), ülejäänud 12005 rea rõhuveerud on tühjad. Pump_state tühi. Ühe GPIO5 tõttu katsed järjestikused, mitte samaaegsed. [Täielik kontroll ja katsekäik](../docs/session_2026-12-05.md), [analüüsi notebook](../notebooks/session_2026-12-05.ipynb). 30+30 ja lõplik kalibreeritud SNR veel puuduvad. Need on rõhusignaali pilootkatsed, mitte tilgakatse tulemused. Algandmed on Lab 3 kaustas; Lab 2 viitab neile.

**06.12.2026 — kalibratsiooni täpsustus:** Sergei kinnitas, et enne `raw_atm_01.csv`, `raw_vacuum_01.csv`, `raw_blow_01.csv` ja `opamp_blow_01.csv` salvestamise automaatkalibratsiooni ei lastud jääkrõhku välja ega viidud andurit atmosfäärirõhule. Seetõttu ei ole nende failide rõhu nullpunkt usaldusväärne (`cal_ok=0`); pinge, ADC ja ajatemplid jäävad kasutatavaks pilootanalüüsis. Algseid CSV-sid ei muudeta ega puuduvaid kPa väärtusi oletata. Üksnes pingeanalüüsi jaoks pole kordussalvestus vajalik.

## 06.12.2026 — relee impulsside koondandmed

[relay_pulse_summary_2026-12-06.csv](relay_pulse_summary_2026-12-06.csv): viis kestust × 10 kordust, kõik nominaalile vastavad kasutaja kinnitusel. See on koondtabel, mitte individuaalsed mõõtelugemid ega tilgaandmed. [Päeva protokoll](../docs/session_2026-12-06.md).
