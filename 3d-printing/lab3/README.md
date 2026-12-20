# 3D printimine — Labor 3: doseerimissüsteemi prototüüp

**Seisuga 20.12.2026:** klapi v5 kinnitus prinditud ja kokku pandud; ühendused osaliselt kontrollitud. Rõhukindlus ja kogu jaama kinnitus ei ole tõendatud.

## Valmistatud klapikinnitus

| Fail | Kirjeldus |
| --- | --- |
| [Solenoid setup v5 (1.5 bar).f3z](models/Solenoid%20setup%20v5%20%281.5%20bar%29.f3z) | Õppejõu Fusion 360 lähtekooste, kasutatud v5 versioon |
| [Solenoid_v5_seib_and_mount.stl](models/Solenoid_v5_seib_and_mount.stl) | Ainult `seib` ja `mount`, kaks eraldi detaili ühes STL-is; ühel tasapinnal (Z = 0), eraldatud 10 mm vahega |
| [Külgvaade](docs/images/solenoid-v5-assembled-side.webp) / [ühendusavade vaade](docs/images/solenoid-v5-assembled-ports.webp) | Päris prinditud prototüüp, kokku pandud kolme poldiga; enne lõplikku voolikute tihendamist |

Varasemad v4 mudelid ja G-koodid säilivad kaustas `models/`. V5 failinimes olev 1.5 bar on mudeli nimetus, mitte meie mõõdetud ega kinnitatud rõhukindlus.

### Prindiseaded

- Printer: Prusa CORE One; PLA, 0,4 mm düüs; valitud 0,15 mm kiht ja STRUCTURAL profiil.
- Täidis: 50% valiti enne printimist vestluses; lõpliku prinditöö seaded ei ole eksporditud failiga kinnitatud.
- Varasem säilitatud 37 min 19 s BGCODE sisaldab 20% täidist (0,15 mm, PLA, COREONE), seega ei lisata seda lõpliku 50% prindi failina. Tegelik prindiaeg ja mõõtmed puuduvad.
- Eraldi prinditud lisaseibe seekord ei tehtud. Detailide tegelik kokkupanek ja poldid on fotodel näha.

## Arenduspäevik

### 20.12.2026 — detsembri vahekatsete koond

- **Tegime:** printisime v5 kinnituse, paigaldasime klapi ning proovisime õhuühendusi. Hambaorgid lisati voolikute fikseerimiseks.
- **Tulemus:** kasutaja kinnitusel suunab aktiveeritud klapp õhku süstla poole. [Andmehõive katseprotokoll](../../Data-Aq/lab3/docs/solenoid-progress-2026-12-20.md) sisaldab ka 23,98 V mähisepinge mõõtmist. Hermeetilisus, rõhukindlus ja vooluta ohutu olek ei ole veel mõõdetud.
- **Otsustasime:** paigutada klapp, süstal ja vajalik elektroonika võimalusel statsionaarselt Gridfinity alusele (hinnanguliselt 6–8 vaba ruutu), mitte lisada kogu massi MG400 otsa. Hoidikute projekteerimine pärast funktsiooni kinnitamist; täpne ruudustiku asukoht ja mõõdud määramata.
- **Lahti:** silikooni valik ja tihendamine, juhendatud lekkekontroll, voolikute painderaadius, süsteemi staatiline kinnitus, tilgaplaadid/vahetükid, Atomi mudelid, UV LED-i kinnitus ja tegelikud tööriista/kaamera nihked.

## Praegused osatulemused

- [x] V5 STL ja Fusioni lähtefail säilitatud.
- [x] Kaks kinnituse detaili prinditud, klapp poltidega kokku pandud.
- [x] Voolikute mehaaniline fikseerimine hambaorkudega (kasutaja kinnitus).
- [x] Esialgne kvalitatiivne õhu ümbersuunamise katse.
- [ ] Voolikud tihendatud ning rõhu-/lekkekatse dokumenteeritud.
- [ ] Statsionaarne Gridfinity paigutus, kinnitused ja voolikute marsruut kontrollitud.
- [ ] Ülejäänud Labor 3 nõuded: tilgaplaadid, Atomi mudelid, UV kinnitus, mõõtmised ja jaama lõppkatse.

See nimekiri kajastab ainult käesolevat prototüübi seisu, mitte kogu õppejõu hindamisnimekirja.
