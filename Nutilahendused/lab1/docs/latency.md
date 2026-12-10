# L1 latentsus — 23.11.2026

[Algne CSV](latency.csv) taastati 10.12 kohaliku Git'i varukoopiast muutmata kujul (Git blob SHA-1 ae99482bd28665254e8942f1dff9a9781a5cdc56).

Katse: 23.11.2026 kell 14:36–14:37 (UTC+2), Atom valis R, USB-jadaühendus ja MG400 esimese liikumiskäsu ajatempel. Režiim `pen_up` (tõstetud pliiats). CSV-s on 32 vajutust; read 1–2 on `received_only` ning read 3–32 on `completed`. Arvutused allpool kasutavad samu 30 täielikku katset mõlema hüppe jaoks.

| Mõõdetav vahe | n | Keskmine (ms) | Maksimum (ms) |
| --- | ---: | ---: | ---: |
| Atom → jaam | 30 | 4,566 | 5,118 |
| Jaam → esimene robotikäsk | 30 | 18,116 | 37,342 |
| Atom → esimene robotikäsk | 30 | 22,682 | 41,732 |

Atomi saatmisaeg on teisendatud jaama ajabaasi CSV-s salvestatud nihkega 6848228605550 ns. Sünkroniseerimise RTT 1,312 ms; hinnanguline määramatus ±0,656 ms. Kõigi 32 vastuvõetud sündmuse Atom→jaam keskmine 4,547 ms. Tulemused mõõdavad sõnumi saatmisest esimese robotikäsu saatmiseni kulunud aega, mitte füüsilise liikumise algust ega tähe joonistamise kestust. Kaht esimest rida ei loeta täielikeks katseteks.

[Võrdlus L2-ga](../../lab2/docs/latency_and_cameras.md).
