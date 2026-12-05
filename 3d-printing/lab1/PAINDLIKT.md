> **MÄRKUS (plaan vs tegelikult prinditud detail):** Allolev tekst ja painde numbrid (`5 / 10 / 15 / 20 / 30 mm`, `2 mm` paksusega tala) on **esialgne disainiplaan ja näidisnumbrid**, mitte meie enda detaili mõõtmised.
>
> **Tegelikult prinditud detail (`paindliktükk1.f3d` / `.stl` / `.3mf`):** prinditud tala paksus on **`1,5 mm`** (PLA, 0,2 mm kihikõrgus, 0,4 mm düüs, 6 min).
> - **Mõõtmata painde numbrid (tagasitulek, püsipaine, murdumine):**
>   - **Miks mõõtmata:** detail prinditi välja, kuid joonlauaga paindekatset (mm tagasitulek / kõveraks jäämine / murdumine) ei pandud laboris kirja.
>   - **Mida see number näitaks:** kui palju `1,5 mm` PLA konsooltala elastselt vedrutab enne püsivat deformatsiooni, mis määrab pastakahoidiku Z-vedru mõõdud.
>   - **Mida selle asemel teame:** sama pikkuse korral on tala jäikus võrdeline paksuse kuubiga (`(1,5 / 2,0)^3 = 0,42`), st prinditud `1,5 mm` tala on u 2,4× pehmem kui plaanis toodud `2,0 mm` tala (arvutus, mitte mõõtmine).

---

## Esialgne disainiplaan (näidis)

Kõige mõistlikum oleks teha lihtne õhuke konsool-tala, ehk üks ots on paksult kinnitatud ja teine ots on vaba ning seda painutad.

Näiteks umbes selline:

████████
████████──────────────
          ↑
       painduv osa

See sobib hästi, sest hiljem saab sama põhimõtet kasutada pastakahoidiku vedrutava Z-osa jaoks.

Ma teeks esimese katse umbes nii:

pikkus: 60–80 mm
laius: 10–15 mm
paksus: 1.5–2.5 mm
ühes otsas paksem kinnitusosa, näiteks 20 × 20 × 5 mm

Näiteks:

Kinnitus: 20 × 20 × 5 mm
Painduv osa: 70 × 12 × 2 mm

Siis saad väga lihtsalt testida:

kui palju saad otsa alla vajutada ja ta tuleb tagasi;
millal ta jääb kõveraks;
millal ta murdub.

Näiteks paned detaili serva peale, hoiad paksu otsa kinni ja mõõdad joonlauaga:

5 mm  -> tuli tagasi
10 mm -> tuli tagasi
15 mm -> tuli tagasi
20 mm -> jäi veidi kõveraks
30 mm -> murdus

Veel parem oleks teha 3 sama kujuga varianti eri paksusega, näiteks 1.5 mm, 2.0 mm ja 2.5 mm. Siis näete kohe, kui palju paksus mõjutab jäikust.

Ma ei teeks esimeseks testiks mingit keerulist spiraalvedru või print-in-place hinge. Lihtne tala annab palju selgemad mõõdetavad tulemused ja aitab otseselt pastakahoidiku disaini teha.

Kui tahad, võin sulle ka kohe joonistada täpsed mõõdud Fusion 360 jaoks, et saaksid selle 5 minutiga valmis teha.