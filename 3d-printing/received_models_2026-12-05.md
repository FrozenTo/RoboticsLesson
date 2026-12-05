# 05.12.2026 — meeskonnalt saadud Fusioni mudelid

05.12.2026 meeskonnaliige Sergei kinnitas, et kuubikatse ja XIAO tööriistakaamera füüsiline kinnitus on tehtud. Kuuelt saadetud Fusioni arhiivilt kontrolliti ZIP-struktuur, loeti sisseehitatud eelvaated ja arvutati Git blob SHA-1. Täpseid Fusioni parameetreid, lõtke ega prinditud detaili vastavust eelvaate põhjal ei kinnitata.

**Failide lisamise seis:** allpool on kuue saadetud binaarse arhiivi sihtteed ja kontrollsummad. Need arhiivid ei ole käesoleva dokumentatsiooni commit'i ajal veel GitHubi üles laaditud; ette valmistatud pakett tuleb kopeerida repo juurkausta ja commit'ida. Kontrollsumma järgi saab pärast üleslaadimist kinnitada, et kõik 6 on olemas. Olemasolevaid CAD-faile ei kirjutata üle.

| Sihttee (3d-printing/ suhtes) | Algne failinimi | Baiti | Git blob SHA-1 | Sisu / märkus |
| --- | --- | ---: | --- | --- |
| `lab1/cad/cubes3a4a5cm.f3d` | `cubes3a4a5cm.f3d` | 117084 | `31ad575875799cae7dd34fdf5e0da6112eb04e85` | Kolm eri suurusega täiskuupi (Fusioni eelvaade); harjutus. |
| `lab1/cad/Cube5x5.f3d` | `Cube5x5.f3d` | 123842 | `da3deaaa3dfec25d7c2b31d6d6531ba4b2d2f2a5` | Kaks silindriga kuubiproovi, vastavus konkreetsetele lõtkudele kinnitamata. |
| `lab1/cad/cubefinalfinalmaybev3_2026-12-05.f3d` | `cubefinalfinalmaybev3.f3d` | 96778 | `d856425298d6449aafb70a817293427c768e8a6e` | Üks silindriga kuubiproov. Sama nimega varasem arhiiv on repos, uus baitidelt erinev. |
| `lab2/models/Kamera holder.f3d` | `Kamera holder.f3d` | 224716 | `092bcdd974062f7d123438b474fc5e2044ff1d5d` | Klambrikujuline hoidik; eraldi Fusioni lähtefail, XIAO füüsiline kinnitus meeskonna sõnul valmis. Täpne seos STL-iga vajab Fusioni kontrolli. |
| `lab2/models/C920 Holder Only - Fit Test 2.f3d` | `C920 Holder Only - Fit Test 2.f3d` | 248362 | `13dd03e0a39a14c99e08e3cbc7a6f1290396ef1b` | C920 kinnituse teine sobivusproovi versioon. |
| `lab2/models/camera_holder_upper_complite_2026-12-05.f3d` | `camera_holder_upper_complite.f3d` | 281405 | `20dd7c372aa675c08c046cf14039664ce562ea90` | Kaamerakinnituse ülemine koost koos ümmarguse ühenduspesaga. Varasema nimega arhiiv säilitatakse. |

Samanimeliste vanemate arhiivide SHA-d: `lab1/cad/cubefinalfinalmaybev3.f3d` = `5fac78c6c683794dc93ffbec8b405783c8a994cf`; `lab2/models/camera_holder_upper_complite.f3d` = `ee68947e20dca21f309cd44426596b1b50841eda`. Uutel arhiividel on teised blobid, seega säilitatakse mõlemad versioonid. `C920 Holder Only - Fit Test.f3d` jääb samuti alles.

## Katsetulemused ja piirangud

- L1: päeviku varasem meenutus 0,1 mm/külg kinni; 0,2 mm/külg algul kinni, pärast lahtimurdmist liikus; 0,3 mm/külg liikus vabalt. Meeskond kinnitas kuubikatse tegemist. Need on meeskonna tagasivaatavad tähelepanekud; 0,2/0,3 konkreetset mudeli parameetrit, STL/3MF ja fotot ei ole seostatud. Ei väida mõõdetud minimaalset printerilõtku. Uut printimist selle dokumentatsiooniparanduse jaoks ei nõuta.
- L2: XIAO kinnitus füüsiliselt tehtud (meeskonna kinnitus). Saadud on eraldi `Kamera holder.f3d` ja kaks täiendavat C920/ülemise kinnituse arhiivi. `Kamera holder.stl` on varasemalt repos. Täpne CAD ↔ STL ↔ 3MF seos, foto, toiteviis, kaal, nurk ja korratavuse mõõtmised vajavad eraldi tõendit. Uut kinnitust ei projekteerita ainuüksi puuduva dokumentatsiooni tõttu.
- Varasemad flex-tala, hoidiku Z, refit ja kaamera mõõtmata näidud jäävad samaks. Arhiivid ei ole uued katsed.

[Labor 1 mudelid](lab1/docs/models.md) · [Labor 2 mudelid](lab2/docs/models.md) · [Arenduspäevik](development-log.md)
