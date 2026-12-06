# 06.12.2026 — klapi impulsi ja relee ajastuse kuivkatse

## Seadistus ja tööjärjekord

- Crouzet 81519, DC 24 V / 1 W / 24/44/MM; mähisel Sergei joodetud kaitsediood; M5Stack Mini 3A Relay Unit COM–NO; eraldi Tenma 72-2930 toiteallikas. Varasemas sama päeva kuivkatses oli impulsi ajal toiteallika näit 24 V ja 37 mA, pärast impulssi 0 mA.
- AtomS3R testpüsivara [relay_timer_test](../src/relay_timer_test/), GPIO2 releele ja GPIO6 sama käsusignaali koopiana. FNIRSI-1013D CH1 kollane (GPIO6), CH2 sinine (mähise lülituspinge vastavalt katse kirjeldusele). Kahe jälje kuvamine kinnitati kasutaja tagasisidega. CH2 sondi koefitsiendi ja täpse amplituudi kinnitust ei ole; neid siin ei esitata.
- COM4 minitermis käsk PULSE 200; 10 ms/div, Single, tõusev ja langev front eraldi. 200 ms kogu impulssi ekraanile ei mahutatud; sel hetkel pikemat ajabaasi ei õnnestunud valida; hilisemal fotol on 50 ms/div, kuid impulssi ei püütud. T-kursoritega mõõdeti sisse- ja väljalülituse viivitus eraldi.
- PULSE 50 puhul mõõdeti kummalgi kanalil 50 ms; tarkvara ei lubanud alla 50 ms. Seetõttu valiti 50, 60, 70, 80 ja 100 ms. Esmalt kontrolliti iga pikkust; seejärel kinnitas Sergei, et kontrollis kokku 50 kordust (10 iga pikkuse kohta), kõik korras.

## Tulemused

| Käsk (ms) | Kordusi | CH1 nominaalile vastav (ms) | CH2 nominaalile vastav (ms) | Märgatud kõrvalekaldeid |
| ---: | ---: | ---: | ---: | ---: |
| 50 | 10 | 50 | 50 | 0 |
| 60 | 10 | 60 | 60 | 0 |
| 70 | 10 | 70 | 70 | 0 |
| 80 | 10 | 80 | 80 | 0 |
| 100 | 10 | 100 | 100 | 0 |
| Kokku | 50 | | | 0 |

[Koond-CSV](../data/relay_pulse_summary_2026-12-06.csv). Tegemist on kasutaja teatatud korduskatsete koondtulemusega, mitte 50 individuaalse ostsilloskoobi lugemi algandmetega. Tabeli CH1/CH2 väärtused tähistavad nominaalile vastavust kuvatud mõõtetäpsuse piires. Eraldi lugemeid, tegelikku aritmeetilist keskmist, standardhälvet ega mõõtemääramatust ei talletatud; null hajuvust ei väideta.

| Eraldi 200 ms katse | Mõõdetud |
| --- | ---: |
| Sisselülituse viivitus | 2,6 ms |
| Väljalülituse viivitus | 2,6 ms |
| Viivituste vahe | 0 ms kuvatud täpsuse piires |

Võrdsete viivituste põhjal ei ilmnenud selles katses impulsi kestuse muutust. 200 ms impulsi kogupikkust ei mõõdetud. Need on elektrilise lülituse viivitused, mitte klapi pneumaatilise avanemise/sulgumise viivitused.

## Kontaktipõrge

FNIRSI-1013D, CH2, Single, tõusev front, 500 µs/div: fotol on nähtavad korduvad lülitused enne signaali stabiliseerumist. Sergei teatas T-kursoritega mõõdetud kontaktipõrke kestuseks 508 µs (0,508 ms). Üksik mõõtmine, mitte korduskatsete statistika. Kaitsediood jäi ühendatuks. Foto originaal pole reposse lisatud.

## Edasine

Dioodiga väljalülituse pinge ja kontaktide eluea põhjendus; ohutu pneumaatiline vooluta olek, rõhu kadumine ja tegelik avanemisviivitus; UV LED-i taimer ning doseerimine. Individuaalse statistika jaoks tuleb vajadusel salvestada kõik eraldi mõõtelugemid. Foto originaalfaili ei ole selle commit'iga lisatud.

[Päeva koondprotokoll](session_2026-12-06.md) ja [fotoregister](images/2026-12-06/README.md).
