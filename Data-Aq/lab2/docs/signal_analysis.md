# Andmehõive — Labor 2: signaali analüüs olemasolevatest logidest

**Koostatud:** 14.11.2026  
**Allikad:** kaks Labor 1 jadaliidese logi 12.09.2026, Labor 2 monitori logi 25.10.2026, olemasolev LM358P aruanne ning AtomS3R lähtekood.

## 1. Küsimus ja metoodika

Eesmärk oli võrrelda rõhuanduri signaali ilma võimendita (`raw`) ning parandatud LM358P signaaliga (`opamp`), hinnata ADC resolutsiooni ja signaali-müra suhet (SNR). Esmalt kontrollisime allikate päritolu, ajatemplite olemasolu ning püsivara väljastussagedust. **Üheski säilinud failis ei ole sama pumba impulsi usaldusväärset 100 Hz `raw` ja `opamp` võrdluspaari.** Seetõttu kirjeldame arvutatud resolutsiooni ja üksikute katsete pingekõikumist, kuid **ei esita mõõdetud SNR-i enne/pärast**.

Logide ajaloolised originaalid jäävad oma senistesse kaustadesse. Kaks Labor 1 logi on teisendatud tabeliteks analüüsi hõlbustamiseks, säilitades nende hosti ajatemplid.

## 2. Allikad ja nende piirangud

| Allikas | Uus analüüsitabel | Mõõteridu | Aeg | Konfiguratsioon |
| --- | --- | ---: | --- | --- |
| [Labor 1 alglogi 15:43](../../../Nutilahendused/lab1/sketch_sep12a/logs/pressure-20260912-154318.csv) | [`data/lab1_raw_20260912_154318.csv`](../data/lab1_raw_20260912_154318.csv) | 129 | Hosti vastuvõtuaeg olemas | Otsene signaal, `raw` |
| [Labor 1 alglogi 16:47](../../../Nutilahendused/lab1/sketch_sep12a/logs/pressure-20260912-164737.csv) | [`data/lab1_raw_20260912_164737.csv`](../data/lab1_raw_20260912_164737.csv) | 983 | Hosti vastuvõtuaeg olemas | Otsene signaal, `raw` |
| [Labor 2 alglogi 25.10](../logs/Tool_logs25102026.md) | [`data/pressure_20261025_legacy.csv`](../data/pressure_20261025_legacy.csv) | 145 | Üksikute ridade ajatempleid pole | `unverified` — ei ole õigust automaatselt määrata `opamp` |

Labor 1 AtomS3R originaalkood arvutab 12 lugemi keskmise, oodates lugemite vahel 20 ms, ja lisab pärast väljastust 500 ms pausi. Hosti logide **mediaanvahe on ligikaudu 0,740 s** ehk umbes **1,35 väljastatud mõõterida sekundis**, mitte 100 Hz. Mõnes kohas esineb ebatavaliselt lühike või pikk hosti ajatemplite vahe; seetõttu pole vastuvõtuaja vahed täpsed ADC proovivõtuajad.

## 3. Graafikud päris mõõdetud pingetest

![Labor 1, 12.09, esimene ajatempliga logi](../notebooks/lab1_raw_154318.svg)

![Labor 1, 12.09, teine ajatempliga logi](../notebooks/lab1_raw_164737.svg)

![Labor 2, 25.10, 145 mõõterida](../notebooks/lab2_25102026_sequence.svg)

**Telgede tähendus:** Labor 1 graafikute horisontaaltelg näitab arvuti vastuvõtuaega sekundites. Labor 2 graafiku horisontaaltelg on ainult **mõõterea järjekorranumber**, mitte aeg. Need ei ole ühise impulsi kõrvutatud rõhukõverad. Näidatakse *logitud pinget*, mitte ümber arvutatud või täiendavalt silutud rõhku.

### Täheldatud pingepiirkonnad

| Andmestik | Min pinge | Max pinge | Vahemik |
| --- | ---: | ---: | ---: |
| Labor 1 raw 15:43 | 375 mV | 2394 mV | 2019 mV |
| Labor 1 raw 16:47 | 338 mV | 858 mV | 520 mV |
| Labor 2, 25.10, teadmata konfiguratsioon | 263 mV | 2879 mV | 2616 mV |

Labor 2 esimene automaatselt võetud atmosfäärireferents oli `41.3 kPa (LOW)`, erinevalt varasemast ligikaudu 97 kPa näidust. Seetõttu **ei kasuta me selle faili tarkvara arvutatud rõhunumbreid tegeliku rõhu või SNR-i võrdlemiseks**. Kui selles katses oli ühendatud LM358P, pidi tarkvara enne MPX5700AP ülekandevalemit väljundpinge võimenduse ja nihke kaudu tagasi arvutama. Ühenduse konkreetne olek pole logis tõendatud.

## 4. Lühikeste alguslõikude kirjeldav pingekõikumine

Valisime korratavad järjestikused lõigud, et näidata päris mõõteandmete varieeruvust. **See ei ole laboriülesande nõutud SNR**, sest katsete rõhk, koormus, konfiguratsioon ja tingimused ei ole võrreldava katsena kinnitatud.

| Lõik | n | Keskmine pinge | Standardhälve (n−1) | Min–max |
| --- | ---: | ---: | ---: | ---: |
| Labor 1 15:43, esimesed 30 kirjet | 30 | 832,767 mV | 12,042 mV | 809–852 mV |
| Labor 1 16:47, esimesed 30 kirjet | 30 | 837,400 mV | 7,040 mV | 820–849 mV |
| Labor 2 25.10, esimesed 14 kirjet | 14 | 477,214 mV | 11,233 mV | 456–493 mV |

Standardhälve võib sisaldada rõhu aeglast muutust, elektrilist müra, ADC kvantimist ja mõõtmisviga. Katsetingimuste ühtlus pole säilinud dokumentides kinnitatud. Seega ei tohi näiteks 12,042 mV ja 11,233 mV jagatisest järeldada LM358P tegelikku signaali-müra paranemist.

## 5. ADC teoreetiline lahutusvõime

Varasema arvutuse eeldused: MPX5700AP nominaalne tundlikkus `0,0012858 × Vs V/kPa`, `Vs=5,06 V`, 12-bitine ADC nominaalse vahemikuga 0–3,3 V ja parandatud LM358P võimendus `1,37×`.

```text
ADC LSB = 3,3 V / 4096 ≈ 0,8057 mV
Anduri tundlikkus = 5,06 V × 0,0012858 V/(V·kPa) ≈ 6,506 mV/kPa
Raw:   0,8057 / 6,506 × 1000 ≈ 123,8 Pa / ADC samm
Opamp: 123,8 / 1,37 ≈ 90,4 Pa / ADC samm
Teoreetiline kvantimissuhte muutus: 20 × log10(1,37) ≈ 2,73 dB
```

Need on **ideaalmudeli arvutused**, mitte mõõdetud resolutsioon ega SNR. Tegelik ESP32 ADC on mittelineaarne ning anduri ja võimendi enda müra võib olla kvantimismürast suurem.

## 6. Miks ei arvuta veel FFT-d ega mõõdetud SNR-i?

- Labor 1 740 ms hosti väljastusvahe ei võimalda analüüsida 50 Hz müra, pumbamootori sagedusi ega muid kümnete hertside komponente. Hostiaega ei saa muuta tegelikuks 100 Hz proovivõtuajaks.
- 25.10 failil puuduvad mõõteridade ajatemplid ja kinnitatud `raw/opamp` konfiguratsioon. Suvalise 10 ms aja juurde genereerimine annaks kunstliku spektri.
- SNR nõuab vähemalt samal rõhueksperimendil määratud **baseline** ja **plateau** piirkondi ning usaldusväärset pinge-rõhu kalibreeringut mõlemas konfiguratsioonis; sama impulsi puhul on soovitatav samaaegne kahekanaliline salvestus.
- Õppejõu ülesanne nõuab vähemalt **30 impulssi mõlemas konfiguratsioonis**. Säilinud failid ei sisalda selliselt tuvastatud 30 + 30 võrdluskatset.

[Analüüsi notebook](../notebooks/pressure_analysis.ipynb) sisaldab päris logide graafikuid ja arvutusi ning ettevalmistatud kontrolli tulevasele 100 Hz mõõtefailile. 14.11 USB test olemasoleva püsivaraga õnnestus lahtise G5-ga; uut 05.12 varianti ei laaditud ega kontrollitud.

## 7. Järeldus

Labor 2 võimendi **füüsilised pingemõõtmised, skeemid ja Falstadi simulatsioon** näitavad, et parandatud LM358P signaalitingimuste mõju ADC kasutatavale vahemikule on arvutatav. Nominaalne rõhuaste väheneb umbes **124 → 90 Pa** ühe ADC sammu kohta. Samas **tõelist `raw/opamp` SNR-i paranemist ja sagedusspektrite erinevust pole võimalik olemasolevatest logidest tõendada**. Need tuleb kaitsmisel selgelt eristada arvutuslikust eelisest.

## 8. Kasutatud kood ja andmete päritolu

14.11 analüüsi CSV koopiad ja graafikud lisati Lab 2 alla; 05.12 Lab 1 dokumentatsioon/notebook täiendati eraldi, toorandmed jäid muutmata.


## 05.12.2026 — täpsustus ja puuduvate mõõtmiste põhjendus

[Võimenduse uuendatud arvutus](gain_review_2026-12-05.md): 5,01 V korral ideaalne raw 125,1 Pa/LSB; potentsiomeetri hinnangulise Thévenini takistusega 8,45 kΩ A≈1,341, opamp 93,3 Pa/LSB. Varasem 5,06 V ja 1,37 arvutus säilib võrdluseks, mitte lõplik mõõtmine.

| Mõõtmata | Miks | Mida näitaks | Mida teame |
| --- | --- | --- | --- |
| 30+30 impulssi | 14.11 USB loggeri test õnnestus lahtise G5-ga; päris võrdluskatset ei salvestatud repos | sama impulsi korduvus, SNR ja spekter | 129+983 ajaloolist raw rida 1,35 Hz; 145 ajatemplita kirjet teadmata konfiguratsiooniga |
| SNR dB ja spektrid kPa-s | puudub sama impulsi märgistatud baseline/plateau ja kinnitatud kalibratsioon | tegelik võimendi kasu | ideaalne kvantimissuhte muutus 2,55 dB, mitte mõõdetud SNR |
| Poolik haare sekundites | puudub märgistatud hea/lekke paar ja DO ajaline logi | millal robot võib ohutult tõsta | püsiv rõhk üksi ei tõenda head haaret; dP/dt analüüs Lab 3 jaoks vajab uusi andmeid |
| Kolme tööpunkti täpsed sisend-väljundpaarid | sisendid ja väljundid mõõdetud eri hetkedel | gain ja lineaarsus | arvutuslik võrdlustabel gain_review dokumendis |

14.11 USB proov on kirjeldatud [handoff dokumendis](handoff_2026-11-14_csv_logger.md). 100 Hz mõõtesagedust ja andmekadu ei ole veel kinnitatud päris ühendatud anduriga.

## Python/Jupyter järelkontroll 05.12.2026

[Notebook](../notebooks/pressure_analysis.ipynb) arhiiviosa 4 lahtrit käivitati, salvestati stdout. CSV arvuliste veergude ülekandel kontrollsummad klappisid. Raw 129 ja 983 rida, 740 ms mediaan; esimeses 30 ADC std 12,965 ja 9,630 LSB, pinge std 12,042 ja 7,040 mV. 25.10 145 rida, 263–2879 mV, esimese 14 pinge std 11,233 mV. A=1+37/108,5=1,341014, 125,067→93,263 Pa/LSB; ainult ideaalse kvantimise suhe 2,549 dB. Uus võrdlusfail puudub, tingimuslik võrdlusanalüüs käivitamata. Ei ole uus füüsiline mõõtmine.


## 05.12.2026 — viide Labor 3 päris 100 Hz mõõteseeriale (uuem seis)

Kuus CSV-d on nüüd repos ja kontrollitud. 18 007 rida, 0 seq lünka, keskmine 100 Hz; nelja faili cal_ok=0. [Täpsed andmed, aknad ja piirangud](../../lab3/docs/session_2026-12-05.md). Atmosfäär 5–25 s: RAW 859,910 ±11,157 mV (std), OPAMP 979,461 ±15,066 mV (std). Vpp 71/76 mV CSV-s, ostsilloskoobi eraldi AC katses 54/78 mV. Nominaalne Hann FFT: suurim mitte-DC bin 4,25/22,75 Hz; müraallikaid pole tuvastatud. Vaakum 0–2 s baseline, 13–18 s plateau: illustratiivne pinge-SNR 34,02/33,11 dB. Eri algtingimused ja RAW kalibratsiooni puudumine ei luba järeldada lõplikku SNR muutust. [Uus notebook](../../lab3/notebooks/session_2026-12-05.ipynb) sisaldab pingegraafikuid, FFT/Welch ja arvutusi; lahtrid on ette valmistatud, GitHubi CSV-de arvuline kontroll tehti eraldi. Varasemad arhiivitulemused jäävad alles.


**05.12 täiendav signaalianalüüs:** [uus mõõteprotokoll](../../lab3/docs/session_2026-12-05.md) sisaldab 18 007 päris 100 Hz lugemit ning pinge-FFT ja illustratiivse SNR-i analüüsi. Stabiilses atmosfäärilõigus RAW 11,157 mV ja OPAMP 15,066 mV standardhälve; vaakumi pinge-SNR 34,02 ja 33,11 dB. Need ei ole kalibreeritud paariskatse tulemused. Käesoleva dokumendi varasemad järeldused käsitlevad vanemaid logisid.
