# L1 latentsus — mõõtmata

30 vajutuse kolm ajatemplit (Atom saatis, jaam sai, esimene roboti käsk) puuduvad. [latency.csv](latency.csv) on nüüd päisega tühi mõõtemall; kunstlikke mõõteridu ega olematut keskmist/maksimumi ei lisata. Miks: 03.10 joonistuskatses logiti sündmused ja õnnestumine, mitte sünkroniseeritud ajatempleid. Mida näitaks: USB/jaama viidet ja võrdlust L2 postkontoriga. Mida teame: 115200 baud, K ja M jõudsid robotini, TCP tagasiside pordi olemasolu ei ole latentsuse mõõt. Vt [päevik](../../development-log.md) ja [L2 arvutuslik võrdlus](../../lab2/docs/latency_and_cameras.md).


`clock_basis=common` ainult siis, kui Atomi ja jaama ajad on viidud kontrollitud ühisele ajabaasile. `clock_basis=station_only` korral tuleb arvutada üksnes jaama vastuvõtust esimese roboti käsuni kulunud aeg; Atomi→jaama vahet ei arvutata eri kellade lahutamisega. Vajadusel mõõda eraldi sama kaadriga video põhjal kasutaja vajutusest füüsilise liikumiseni. Vt [ühine katseplaan](../../../LAB12_MEASUREMENTS.md).
