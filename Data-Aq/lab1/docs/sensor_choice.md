# Labor 1 — anduri valik (järelanalüüs 05.12.2026)

Valitud ja kasutatud andur: MPX5700AP, absoluutrõhk. See oli olemas ja tegelik prototüüp töötas otseühenduses. Rõhuvahemik README ajalooliste näitude järgi 29–315 kPa abs (96 kPa atmosfäär); need on anduri/arvutatud näidud, mitte sõltumatu etaloniga kinnitatud piirid.

Andmelehed: [NXP MPX5700](https://www.nxp.com/docs/en/data-sheet/MPX5700.pdf), [NXP MPX4250A](https://www.mouser.com/datasheet/2/302/MPX4250A-3139309.pdf).

| Kandidaat | Skaala | Tundlikkus | Ideaalne 3,3 V/4096 rõhusamm | Kasutus 29–315 kPa | Otsus |
| --- | --- | --- | --- | --- | --- |
| MPX5700AP | 15–700 kPa abs | 6,4 mV/kPa tüüpiline 5 V juures | u 126 Pa/LSB | 286/685 = 41,8%; nimimudeli 1,839 V ulatus = 55,7% ADC-st | olemas, katsetatud; kogu anduri skaala väljund kuni u 4,7 V, ei ole otse ADC jaoks ohutu kogu skaala ulatuses |
| MPX4250A/AP perekond | 20–250 kPa abs | 20 mV/kPa tüüpiline 5,1 V juures | u 40 Pa/LSB | 286 kPa ei mahu 230 kPa skaalasse (315 üle 250); kogu väljund kuni u 4,9 V | ei sobi täheldatud ülemise rõhu jaoks, vajaks ka pingekaitset |
| Ülesande 30–210 kPa absoluutanduri idee | 180 kPa | konkreetne mudel valimata | ei saa arvutada ilma andmeleheta | 29 ja 315 jäävad skaalast välja | mitte valitud |
| Kaks manomeetrilist andurit | vaakum + ülerõhk, mudelid valimata | andmelehed puuduvad | ei saa arvutada | vajaks vähemalt täheldatud −67…+219 kPa katmist, koos varuga | lisakomponendid ja kalibratsioon; mitte katsetatud |

MPX5700AP valem koodis: Vout = Vs × (0,0012858 × P_abs + 0,04). 5,06 V korral ideaalne ADC samm ≈ 123,8 Pa; 5,01 V korral ≈ 125,1 Pa. 5,01 V on Lab 2 mõõtmine, 5,06 V ajalooline koodikonstant; Lab 1 samaaegset toitemõõtmist ei leitud. Erinevus on 0,05 V (~1%); toide tuleb uuel katsel mõõta, mitte muuta vana logi tagantjärele. Andmelehe ±2,5% täisskaala väljundvea suurus ei ole sama mis ADC LSB.

Töölehe näidis 31–211 kPa kasutab 180/685 = 26,3% anduri skaalast; meie ajalooliselt raporteeritud rõhuvahemik erineb. Anduri tegeliku tööpiiri ja ADC ohutuse kinnitamiseks mõõta etaloniga. Riba/müra suhe on mõõtmata, sest puudub märgistatud pump ON/OFF müra ning kontrollitud riba; see näitaks lühitsüklite riski. Koodis leidub 2 kPa hoidmisriba, kuid seda ei nimetata katseliselt valitud lõppväärtuseks.
