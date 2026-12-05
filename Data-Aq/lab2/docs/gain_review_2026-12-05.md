# Andmehõive Labor 2 — võimenduse ja mõõtmiste kontroll

Alus: [algne aruanne](Lab2_aruande.md), [Falstad](falstad-corrected-circuit.txt), õppejõu 04.12 tagasiside.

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
