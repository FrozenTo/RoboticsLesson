ANDMEHÕIVE · LABOR 2

Operatsioonivõimendi aste rõhuandurile MPX5700AP

Töö kuupäevad: 24.–25.10.2026     |     Meeskonnatöö     |     Mõõtelogid: eraldi CSV-failis

## Eesmärk ja lähteandmed

Eesmärk oli teisendada MPX5700AP anduri väljundpinge operatsioonivõimendi LM358P abil AtomS3R ADC jaoks sobivamasse vahemikku. Kasutasime Labor 1 mõõtmistel põhinevat sisendvahemikku umbes 0,345–2,30 V, mitte ülesande näidisvahemikku. Esimese versiooni siht oli 0,20–3,30 V; pärast parandust 0,30–3,00 V.

## Makettplaadi ühendamine ja kontroll

Paigaldasime LM358P makettplaadi keskvahe kohale (väljund pin 1: E11; pöördsisend pin 2: E12; mittepöördsisend pin 3: E13; GND pin 4: E14; toide pin 8: F11). Toiteks kasutasime AtomS3R 5 V ja GND kontakte ning ühiseid toiterööpaid. Mõõtsime toitepingeks 5,01 V. B100K potentsiomeetri paigaldasime J20/J22/J24 ridadele; selle keskkontaktiga seadsime võrdluspinge. Anduri paigaldasime A1–A6: pin 1 väljund, pin 2 GND, pin 3 +5 V. Anduri väljundi ühendasime LM358P pin 3-ga. LM358P väljundit mõõtsime multimeetriga D11 juures.

## Võimendusahela arvutus

Kasutasime mitteinverteerivat võimendit, mille pöördsisendile jõuab võrdluspinge läbi 100 kΩ takisti ja väljundist tagasiside läbi Rf. Seos: Uväl = (1 + Rf / 100 kΩ) · Uandur − (Rf / 100 kΩ) · Uref.

| Näitaja | Esimene variant | Parandatud variant |

| --- | --- | --- |

| Tagasisidetakistid | 51 + 10 = 61 kΩ | 27 + 10 = 37 kΩ |

| Arvutuslik võimendus | 1,61× | 1,37× |

| B100K võrdluspinge | 0,590 V | 0,467 V |

| Sihitud väljundvahemik | 0,20–3,30 V | 0,30–3,00 V |

## Mõõtmistulemused

| Rõhuolukord | 1. versioon: väljund | 2. versioon: väljund |

| --- | --- | --- |

| Täisvaakum | 0,200 V | 0,300 V |

| Atmosfäärirõhk | u 0,960 V | 0,963 V |

| Puhumine | 3,124 V | 2,800 V |

Lisaks mõõtsime atmosfäärirõhul anduri pingeks 0,832–0,836 V ning hilisema puhumiskatse ajal 2,208 V. Viimast väärtust ja võimendi 2,800 V näitu ei mõõdetud samaaegselt, seetõttu ei saa nende erinevusest täpset veahinnangut teha.

## Katse käik, probleemid ja järeldus

Kontrollisime B100K tööd: selle väljund oli pööramisega muudetav ligikaudu 0–5 V. Võimendi väljund muutus samuti. Ühel hetkel langes väljund ootamatult 0,590 V-ni; põhjuseks osutus osaliselt pesast välja tulnud juhe. Pärast ühenduse parandamist taastus näit umbes 0,96 V-ni. Esimese variandi ülemises otsas saime 3,124 V, mis jäi alla 3,30 V sihi. Paranduseks vahetasime 51 kΩ takisti 27 kΩ vastu ja muutsime võrdluspinge 0,467 V-ni. Uue variandiga saime vaakumis 0,300 V ning puhumisel 2,800 V. See näitab, et aste töötab ja järgib suures osas arvutust; 3,00 V ülemise piiri täpset saavutamist ei ole veel kinnitatud samaaegsete sisend-väljundmõõtmistega.

Andmesalvestus AtomS3R kaudu tehti eraldi; toor- ja võimendatud signaali logifailid ning edasine spektri/SNR analüüs lisatakse eraldi. ADC sisendi lubatud pinge ei tohi ületada 3,3 V; seda tuleb jälgida ka järgmistes katsetes.

Kokkuvõte: valmistasime ja testisime päris komponentidega kaks võimendi versiooni, mõõtsime kolme rõhuolukorda, leidsime kontaktivea ning kohandasime ahela 0,3–3,0 V sihtvahemikule.

## Falstadi simulatsiooni parandamine — 30.10.2026

Esialgne Falstadi skeem kasutas ideaalset 590 mV viitepingeallikat ja 59 kΩ tagasisidetakistit. Pärast füüsilise makettplaadi ja mõõtetulemuste võrdlemist tegime simulatsiooni uuesti nii, et see vastaks parandatud päris skeemile.

Parandatud Falstadi mudelis on toide 5,01 V, viitepinge tekib B100K potentsiomeetri liugurilt, viitepinge jõuab inverteerivale sisendile läbi 100 kΩ takisti ning tagasiside koosneb kahest jadamisi takistist 27 kΩ + 10 kΩ = 37 kΩ. Anduri väljund läheb LM358 mitteinverteerivale sisendile. Op-ampi väljundpiir seati simulatsioonis 0…3,5 V.

Parandatud mudeliga saime:
- `Uandur = 0,345 V → Uväl = 0,3019 V`;
- `Uandur = 2,30 V → Uväl ≈ 2,9–3,0 V`.

Need tulemused vastavad parandatud sihtvahemikule 0,30–3,00 V ning on kooskõlas füüsilise skeemi arvutusega `Uväl = (1 + 37/100) · Uandur − (37/100) · Uref`.

Simulatsiooni kuvatõmmised on failides `docs/images/falstad-corrected-maximum-pull.png` ja `docs/images/falstad-corrected-maximum-push.png`. Falstadi imporditav lähtefail on `docs/falstad-corrected-circuit.txt`.

Oluline täpsustus: Lab 2 monitorilogis esinevaid umbes 300 mV väärtusi ei käsitleta automaatselt toore anduri minimaalse väljundina. Toore MPX5700AP kasutatud sisendvahemik jäi varasemate otseste mõõtmiste põhjal umbes 0,345–2,30 V juurde; umbes 0,30 V on parandatud op-amp astme alumine väljundsiht.



## 05.12.2026 — õppejõu tagasiside: täpsustatud arvutus (mitte uus mõõtmine)

B100K potentsiomeeter ei ole ideaalne viitepingeallikas. Eeldades 100 kΩ kogutakistust, 5,01 V toidet ja koormamata 0,467 V liuguripinget, on alumine haru 9,32 kΩ, ülemine 90,68 kΩ ning Thévenini takistus ligikaudu 8,45 kΩ. Õppejõu hinnang 8,5 kΩ on sellega kooskõlas. Tegelik liuguri takistus ning koormamata viitepinge vajavad kontrolli; kui 0,467 V mõõdeti koormatud ahelas, tuleb mudel eraldi täpsustada.

Nominaalne ideaalne võimendus 1 + 37/100 = 1,370. Täpsustatud mudel: Rg_eff ≈ 108,45 kΩ, A ≈ 1,3412, U_out = U_in + (A − 1) × (U_in − 0,467 V).

| Olukord | Varasem sisend (V, mitte samaaegne) | Ideaal 1,37 (V) | Täpsustatud (V) | Mõõdetud väljund (V) |
| --- | ---: | ---: | ---: | ---: |
| Vaakum | 0,345 | 0,300 | 0,303 | 0,300 |
| Atmosfäär | 0,834 (0,832–0,836 keskväärtus) | 0,970 | 0,959 | 0,963 |
| Puhumine | 2,208 | 2,852 | 2,802 | 2,800 |

Erinevus puhumisel on algse arvutusega umbes 52 mV, täpsustatud mudeliga umbes 2,0 mV. See on kooskõla eraldi aegadel saadud näitude vahel, **mitte samaaegse mõõtepaari viga ega tõend tegelikust gain'ist**. Uus katse: mõõta koormamata potentsiomeetri takistus väljalülitatud toitega ning sisend ja väljund samal rõhul kolmes punktis. Enne ADC ühendamist kinnitada ohutu sisendpinge kogu kavandatud rõhuvahemikus. 05.12 Daniel muutis eraldiseisva 100 Hz püsivara lähtekoodis suhte 37/(100+8,5), A≈1,341014 (commit 1ea9bb5). Arvutusliku mudeli füüsiline kinnitamine ning uue versiooni kompileerimine/upload ei ole tõendatud. Nutilahenduste eraldi püsivara parameetrid tuleb hoida eraldi; muutus ei tõenda uut mõõtetulemust.

Esimese variandi 3,124 V on alla 3,3 V sihi; üks näit ei tõenda küllastumist. Takistivahetus 51 → 27 kΩ ja viite muutus 0,590 → 0,467 V on dokumenteeritud, kuid otsuseaegset küllastuse või lineaarsuse mõõtepaari ei ole. Uue 0,30–3,00 V sihi põhjenduseks sobib ADC piiridest jäetud varu; tegelikku ülemise otsa lineaarsust pole kinnitatud. Edaspidi valime sihtvahemiku tegelikult mõõdetud sisendäärmuste, op-ampi koormatud lineaarse väljundvahemiku ning ADC ohutusvaru järgi, mitte ainult ideaalsimulatsiooni järgi.

**Arvutuslik resolutsioon** (12-bitine ideaalne 0–3,3 V ADC, 5,01 V toide): 0,8057 mV/LSB, toorsignaal 125,1 Pa/LSB, A=1,37 korral 91,3 Pa/LSB, A≈1,341 korral 93,3 Pa/LSB; ideaalne kvantimissuhte muutus 2,55 dB. Need ei ole mõõdetud SNR ega ESP32 tegelik kalibreeritud resolutsioon.
