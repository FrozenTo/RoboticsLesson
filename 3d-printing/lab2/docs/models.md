# Labor 2 — CAD/STL/3MF inventuur

Alus: õppejõu 04.12 mudelikontroll ja repo failinimed. Fusioni arhiive siin uuesti ei avatud; füüsilist printi ei loeta tõendatuks üksnes sliceri failist.

| Detail | CAD | STL | 3MF/bgcode / piirang |
| --- | --- | --- | --- |
| Klaasi sisend | [lab2_models.f3z](../models/f3z/lab2_models.f3z) | [STL](../models/Lab2_Glass_Input_Holder.stl) | eraldi 3MF puudub; 30,6 mm CAD-pesa, ~30,4 mm prinditud pesa, 29,7 mm töömõõt; sobivus kinnitatud 05.12 |
| 1×1 kalibreerimiskast 41,2×41,2×20 | f3d puudub | [STL](../models/Lab2_kast_Gridfinity_Calibration_1x1.stl) | [3MF](../models/Lab2_kast_Gridfinity_Calibration_1x1.3mf); kalibreerimishoidik on pildistatud ja kasutatud |
| 1×1 jalad | f3z, lab2_bin_1x1_gridify | [STL](../models/lab2_bin_1x1_legs.stl) | 3MF puudub |
| Atom/aku 2×2 | f3z: aku ja atom; (~recovered) (Copy); vol2Toomas | eraldi STL puudub | 3MF failiseos lahti; hoidikud on pildistatud |
| Tööjaam, väljund, praak | eraldi kinnitatud failid puuduvad | puudub | projektiplaan ja funktsionaalsed katsetulemused; täpne failiseos lahti |
| Lauakaamera alus v2/v3 | [f3d](../models/big_cameraholder_alumine_copy.f3d) | [STL](../models/big_cameraholder_alumine_copy.stl) | [v3 3MF](../models/3ver_big_cameraholder_alumine_copy.3mf), v2/v3 bgcode; [versioonid](camera_holder.md) |
| L_front_pos | [f3d](../models/L_front_pos.f3d) | [STL](../models/L_front_pos.stl) | 33 min bgcode |
| C920 proov | [f3d](../models/C920%20Holder%20Only%20-%20Fit%20Test.f3d) | eraldi STL puudub | [taastatud ajalooline bgcode](../models/camera_upperholder_TEST_0.4n_0.2mm_PLA_COREONE_45m.bgcode) — sama Git blob kui 04.12 juurkaustas |
| Kamera holder | f3z sees, prooviversioon / peidetud tühi keha | [STL](../models/Kamera%20holder.stl) | 3MF puudub; ei tõenda XIAO lõplikku kinnitust |
| XIAO tööriistakaamera kinnitus | meeskonnalt saadud `Kamera holder.f3d`; vt failide register | `Kamera holder.stl` olemas; täpne vastavus kinnitamata | füüsiline kinnitus valmis (meeskonna kinnitus); [foto](images/xiao_mount_side_2026-12-08.webp); 3MF seos lahti |

F3Z koost lab2_2x2_grid vol2Toomas sisaldab 6 disaini: klaasi sisend, 1×1 jalad, Kamera holder, kolm 2×2 iteratsiooni. Õppejõu järgi big_cameraholder_alumine_copy ja L_front_pos on direct mudelid (parameetriajalugu puudub); algset ajalugu ei saa automaatselt taastada. Mudelid ja varasemad versioonid jäid muutmata. Fotod ning füüsilised mõõtmised: [refit](refit_test.md), [kaamera](camera_holder.md).

05.12 saime lisaks eraldi `Kamera holder.f3d`, `C920 Holder Only - Fit Test 2.f3d` ja uue `camera_holder_upper_complite.f3d`. [Saadud failide register](../../received_models_2026-12-05.md) — sihtteed, kontrollsummad ja lisamise seis. C920 vana sobivusproov ja varasem ülemine kinnitus säilivad. Eelvaadete kontroll ei asenda Fusioni parameetrite ega STL/3MF vastavuse kontrolli.
