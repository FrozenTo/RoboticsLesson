# Development log

## 2026-09-12

- People present: not recorded; repository preparation performed by Codex.
- Work: prepared the existing Lab 1 folder move and MG400 repository addition for publication.
- Measured values: no measurements taken; hardware was not tested.
- Decisions: preserve the MG400 repository as a submodule and exclude local Python environments and bytecode from version control.
- Next session: continue the tasks in `lab1/checklist.md`.

## 2026-09-12 — Lab 1 documentation update

- People present: not recorded; repository preparation performed by Codex.
- Work: prepared the updated checklist and `lab1/andmehoive_lab1_komponendid.docx` for publication.
- Measured values: no new measurements taken during repository preparation. The user's checklist records a successful MG400 connection through LAN1 at `192.168.1.6` after the other LAN-port attempt at `192.168.2.6` failed.
- Decisions: publish the Lab 1 documentation and leave the MG400 submodule unchanged, as requested.
- Next session: continue the remaining tasks in `lab1/checklist.md`.

## 2026-09-12 — Command-line tool setup

- People present: not recorded; software setup performed by Codex.
- Work: installed the lab Python analysis, serial, notebook, MG400, and PlatformIO tools in the root `.venv`, and installed draw.io through winget. Added root setup instructions and dependency files.
- Measured values: no laboratory measurements taken; Python dependency and import checks passed. No robot commands or firmware uploads were performed.
- Decisions: reuse the existing Python, Git, VS Code, Fusion, PrusaSlicer, and DobotStudio installations; use PlatformIO CLI for AtomS3 firmware.
- Next session: select the root `.venv` interpreter in VS Code and continue the lab checklist.

Software verification follow-up: the AtomS3 compile-only test passed with
Espressif32 7.1.3, M5Unified 0.2.21, and M5GFX 0.2.28. The initial M5AtomS3
library test failed because dependencies were missing; the documented setup
uses M5Unified instead. No firmware was uploaded.

## 2026-10-24 — Lab 2 handout import

- People present: not recorded; documentation import performed by Codex at the user's request.
- Work: copied `Data Acquisition [Lab 2] EST.md` into `lab2/README.md` without changing its contents.
- Measured values: no measurements taken; hardware was not tested.
- Decisions: use the supplied Estonian handout as the Lab 2 README and preserve its requirements and unfinished fields.
- Next session: fill in the Lab 2 results as the laboratory work progresses.


## 05.12.2026 — Labor 1 ajalooliste mõõtmiste taastamine ja tagasiside

- **Osalejad:** dokumentatsiooni järelkontroll Sergei ja ChatGPT koostöös; 12.09 füüsilise mõõteseansi kohalolijad pole kindlalt kirjas.
- **Tegime:** vaatasime läbi 12.09 kaks olemasolevat USB logi, originaalpüsivara ja pumbaskripti; 12.09 kirjed repo ettevalmistusest jäid alles. Logidest on teada, et samal kuupäeval toimus rõhuanduri logimine (15:43 ja 16:47). Täpset füüsilist juhtmevahetuste järjekorda ei saa tagantjärele kinnitada.
- **Juhtus:** 129 ja 983 mõõterida, mediaanintervall ~740 ms; 12×20 ms + 500 ms seletab 1,35 Hz. README absoluutnäitude aritmeetika korrigeeritud 315−96=219 ja 29−96=−67 kPa. Vanad +230/−74 jäävad ajaloolise märkusena.
- **Otsustasime:** mitte nimetada hostiaega 100 Hz proovivõtuks ega märgistamata ADC kõikumist pump ON/OFF müraks. Lisatud tegelikud arvutused, allikad ja puuduvate mõõtmiste põhjendused.
- **Lahti:** kinnitada tegelikud osalejad, tellimus, toide, 100 Hz, multimeetri võrdlus, pumba DO ajalugu ja 500 ms ohutu seiskumine. Uusi füüsilisi katseid 05.12 selle dokumendi muutmisel ei tehtud.

## 05.12.2026 — Sergei / ChatGPT, Labor 1 Jupyter järelkontroll

Käivitasime arhiivistatistika kahe CSV kontrollsummadega kinnitatud arvulistel veergudel, säilitasime notebooki väljundi (129 ja 983 rida, mediaan 740 ms, 1,351 Hz). Uusi mõõtmisi ei tehtud, toorandmeid ei muudetud. [Notebook](lab1/notebooks/legacy_review.ipynb), [analüüs](lab1/docs/legacy_analysis.md).

## 10.12.2026 — 23.11 pumbakatsete tõendite taastamine

- **Osalejad:** taastamine kasutaja ülesandel Codexiga; algse 23.11 katse täielik kohalolijate nimekiri ei ole logidest tuvastatav.
- **Tegime:** kontrollisime `RoboticsLesson_final_recovery.zip` failid `MANIFEST.sha256` järgi ning taastasime viis imemise CSV-d, neli serial-logi ja kaks katseaegset tööriista. [Katseprotokoll ja algfailid](lab1/docs/pump_test_2026-11-23.md), [pumbajuhtimise piirangud](lab1/docs/pump_control.md).
- **Arvutused varasematest andmetest:** kaks tarkvaraliselt kinnitatud väljalülitamise sündmust; CSV `elapsed_s` vahed 2,219 s ja 0,922 s. Need ei ole füüsilise seiskumise ajad ega kalibreeritud rõhulülituspunktid.
- **Otsustasime:** säilitada toorandmed muutmata ja eristada ajaloolisi katsetööriistu valideeritud juhtimisest. Aktiivset püsivara ei asendatud, robotirakendusi ei käivitatud ega uusi riistvarakatseid tehtud.
- **Lahti:** rõhu/pinge vastavus, tehase võrdlus, mõõdetud hüsterees, minimaalne seisuaeg, käivitused minutis, 10 haarde töötsükkel, USB eemaldamine / 500 ms ja automaatne puhumine.
