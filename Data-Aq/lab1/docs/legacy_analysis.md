# Labor 1 — säilinud andmete järelanalüüs, 05.12.2026

Allikad: [15:43 alglogi](../../../Nutilahendused/lab1/sketch_sep12a/logs/pressure-20260912-154318.csv), [16:47 alglogi](../../../Nutilahendused/lab1/sketch_sep12a/logs/pressure-20260912-164737.csv), [teisendatud CSV-d](../../lab2/data/), [originaalpüsivara](../../../Nutilahendused/lab1/sketch_sep12a/src/main.cpp). Algandmed jäid muutmata.

| Andmestik | n | Kestus hosti järgi (s) | Mediaanvahe (ms) | Hosti sagedus (Hz) | Pinge min–max (mV) | Esimese 30 ADC std (LSB) | Esimese 30 pinge std (mV) |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| lab1_raw_20260912_154318.csv | 129 | 94,719 | 740 | 1,35 | 375–2394 | 12,96 | 12,04 |
| lab1_raw_20260912_164737.csv | 983 | 726,668 | 740 | 1,35 | 338–858 | 9,63 | 7,04 |

Arvutused tehti CSV tegelikest ridadest. Standardhälve on valimi standardhälve (n−1); esimesed 30 kirjet on reprodutseeritav lõik, kuid nende pumbaolek pole teada. Need on kirjeldavad kõikumised, mitte pump ON/OFF müra ega mõõdetud SNR. ADC ja mV on eraldi lugemid; rõhk on 12 lugemi keskmisest, mitte tingimata sama ADC proovi teisendus.

Püsivara 12 × 20 ms keskmistamine + 500 ms väljastuspaus = vähemalt 740 ms, umbes 1,35 Hz. Hosti ajatemplid kinnitavad seda. Nõutud 100 Hz / 1000±5 rida 10 sekundis ei ole nende failidega täidetud. Arvutatud Nyquisti piir 1,35/2 ≈ 0,68 Hz, seega 50 Hz, mootori ja servode spektrit ei saa taastada. 100 Hz puhul on 50 Hz Nyquisti piiril, vajab eraldi sobivat proovivõttu/allikate väljalülitamise kontrolli; kunstlikku ajatelge ei genereerita.

Graafikud: [15:43](../../lab2/notebooks/lab1_raw_154318.svg), [16:47](../../lab2/notebooks/lab1_raw_164737.svg); [Labor 2 analüüsimärkmik](../../lab2/notebooks/pressure_analysis.ipynb). [Lab 1 järelanalüüsi notebook](../notebooks/legacy_review.ipynb) kordab tabeli arvutusi ja joonistab hostiajaga graafikud. 05.12 järelkontrollil käivitati Python/Jupyter analüüs kontrollsummadega kinnitatud CSV veergudel ja väljund salvestati notebooki; hosti intervallid 2–1480 ja 1–1482 ms. Algandmed jäid muutmata.

## Mõõtmata nõuded (miks / mida näitaks / mida teame)
- 100 Hz: vana püsivara oli aeglane; vajalik dünaamika ja müra hindamiseks; 1,35 Hz on logitud, Lab 2 USB transport töötas hiljem, kuid G5 oli lahti.
- Multimeeter vs ADC kolmes punktis: puuduvad samal ajal salvestatud paarid; näitaks ADC teisenduse viga ja 2% kriteeriumi; Lab 1 logis on ADC ja mV, kuid mitte multimeetri paralleelnäit; Lab 2 anduri atmosfäärinäit 0,832–0,836 V ei ole Lab 1 samaaegne kontroll.
- Pump väljas/sees müra ning spekter: logis pole pumbaolekut ja proovivõtt on aeglane; näitaks allikate mõju ja juhtimisriba valikut; tabelis on ainult märgistamata lõikude tegelik kirjeldav std.
- Falstadi müra võrdlus: algne ülesande simulatsioonilink on README-s, meie Lab 1 ekspordi ja vastava mõõtepaari tõend puudub; võrdlus näitaks ADC piiride ja müra mõju; Lab 2 Falstadi simulatsioon on olemas, mitte Lab 1 mõõtmine.


**05.12.2026 täiendavad andmed:** [päris 100 Hz toor- ja võimendatud signaalid](../../lab3/docs/session_2026-12-05.md) on salvestatud Labor 3 kaustas. Eelnev analüüs käsitleb ainult ajaloolisi 1,35 Hz faile. Uue toorsignaali stabiilse atmosfäärilõigu std 11,157 mV ja 12,740 LSB; rõhureferents oli kehtetu. Vt [L1 kokkuvõtet](../README.md#täiendavad-05122026-mõõtmised).
