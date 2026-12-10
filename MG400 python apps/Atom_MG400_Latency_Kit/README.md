# 23.11.2026 — taastatud latentsuskatse tööriistad

Algne kohalik commit `325e028`; failid taastati 10.12.2026. [Algne katsejuhend](LATENCY_SETUP.md), [püsivara muudatuse skript](enable_atom_latency.py), [katseaegne püsivara](firmware/main_2026-11-23.cpp), [latentsuse CSV](../../Nutilahendused/lab1/docs/latency.csv) ja [analüüs](../../Nutilahendused/lab1/docs/latency.md).

Algse juhendi failiteed kirjeldavad kohalikku komplekti. Taastatud rakendus asub [olemasoleva kirjutaja kõrval](../mg400%20writerapp/atom_mg400_writer_app_latency.py), mitte juhendis nimetatud pesastatud koopias. `mg400_writer.py` ja `mg400_writer_app.py` ei ole dubleeritud. COM6 oli katseaegne port. `firmware/main_2026-11-23.cpp` on ajalooline lähtekood, mitte praegu aktiivse püsivara asendus. Taastamise ajal ei käivitatud robotit ega laaditud püsivara üles. Enne uue katse tegemist tuleb kontrollida tegelikku tööala, ohutust, ühendusi ja püsivara ühilduvust.
