# L2 latentsus ja kaamerad — seis 05.12.2026

Arvutuslik postilkäigu ooteaeg ühtlaselt saabuvatel töödel: T/2, ülempiir T (ilma võrguta ja täitmiseta). 1 s → keskmine 0,5 s, max 1 s, 3600 poll/h; 5 s → 2,5 s / 5 s / 720 poll/h; 10 s → 5 s / 10 s / 360 poll/h. HTTPS RTT, töötlus, USB ja roboti reaktsioon lisanduvad. Need ei ole mõõdetud latentsused. L1 23.11 mõõdetud 30 täieliku katse keskmine 22,682 ms ja maksimum 41,732 ms; [tulemused](../../lab1/docs/latency.md). L2 arvutuslik polli viide ei ole otse sama mõõtmismeetod.

- Miks mõõtmata: päris kaugjoonistaja ja preset pole sillaga valideeritud; 30+30, kaamera kombinatsioonid ja 3 katkestust puuduvad.
- Mida näitaks: tegelik kasutaja→robot latentsus, keskmine/maksimum, kaamerate koormus ning taastumine.
- Mida teame: 04.12 HTTPS ja Atomi poll, dry-run K/P; L3 tunneli ~29 ms RTT ja ~223 MiB on teise katse näidud, mitte L2 kaamera mõõtmised.

Kaamerad: USB laua kaamera ja WiFi XIAO ESP32S3 Sense tööriista kaamera → kohalik jaam. Pilte ei avaldata dropletis. [Kaameravaated ja C920 stabiilsuskatse](../../../3d-printing/lab2/docs/camera_holder.md) on lisatud. C920 tegelik ekraanipilt 1280 × 720, eraldi katsevideo 1920 × 1080; videofaili kaadrisagedus ei ole jaama võrgukaamera voo FPS. Voo viide, FPS ja ribalaius kuuluvad eraldi võrgumõõtmise juurde.

Kui labori katse jätkub: kohalolev operaator hädastopi juures, ainult eelnevalt kontrollitud tööd, registreeri ajad ja ühikud. Esmalt testida võrku/HTTP-d ilma liikumiseta. Ei tohi käivitada uut jada ainuüksi dokumendis oleva arvutuse põhjal.


## Mõõtmise mallid (05.12)

- [remote_latency.csv](remote_latency.csv): 30 tööd 1 s ning 30 tööd 5 s intervalliga; lisaks kaamerakoormuse võrreldavad katsed. Ühe video kaadrinumbrid ja video tegelik FPS, mitte eri arvutite sünkroniseerimata kellad. Ebaõnnestunud töö märgitakse, mitte ei eemaldata.
- [camera_measurements.csv](camera_measurements.csv): tegelikud kaadrid, baitide arv, mõõdetud kestus ja viide. Baitide mõõtmise koht (JPEG payload või võrguliiklus) kirja märkuses.
- [disconnect_tests.csv](disconnect_tests.csv): 3 katkestust, kohalik lõpetamine, vastus pärast taastumist, kordusliikumise puudumine.

Kõik kolm on tühjad mõõtemallid, mitte katsetulemused. [Ühine katseplaan](../../../LAB12_MEASUREMENTS.md).
