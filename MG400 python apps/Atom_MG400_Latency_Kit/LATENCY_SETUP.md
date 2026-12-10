# AtomS3R → PC → MG400: 30-press latency measurement

This kit reuses your existing MG400 writer (`mg400_writer.py`, `mg400_writer_app.py`) **without changing either file**.

## What is measured

- **T1**: Atom records its own clock immediately before sending the `PRINT_TS`/`PRINT` pair (requires firmware patch).
- **T2**: Python serial reader records the instant it has received the complete `PRINT=<character>` line on **COM6**.
- **T3**: Python records the instant immediately before its first MG400 motion socket `send()` call.
- **Atom → PC**: approximate T2 − T1, after PC/Atom clock synchronization. CSV includes the synchronization uncertainty estimate (half the effective round-trip time). This is an **estimate**, not a guaranteed exact one-way network delay.
- **PC → first MG400 command**: T3 − T2, measured by the same PC clock.
- **Atom → first MG400 command**: T3 − T1, estimated via clock sync. **This is not the time when the robot arm starts moving.**

The 700 ms hold threshold is intentionally excluded. The firmware sends its usual `PRINT=<letter>` unchanged for compatibility with other scripts.

## Put files in place

- `MG400 python apps/mg400 writerapp/atom_mg400_writer_app_latency.py` — new GUI app, alongside your existing `mg400_writer.py` and `mg400_writer_app.py`.
- `enable_atom_latency.py` — script that adds time synchronization and timestamp reporting to the existing Atom firmware.

## Prepare the Atom firmware (once)

From the **RoboticsLesson root** directory:

```powershell
python "MG400 python apps/Atom_MG400_Latency_Kit/enable_atom_latency.py" Nutilahendused/lab1/sketch_sep12a/src/main.cpp
```

A `main.cpp.before-latency.bak` copy is made. Don't commit this backup accidentally.

Build and upload with PlatformIO. **Atom currently uses COM6**, as configured in `platformio.ini`. For a CLI upload:

```powershell
pio run -d Nutilahendused/lab1/sketch_sep12a -t upload --upload-port COM6
```

Close VS Code Serial Monitor first. If `pio` isn't on PATH, use PlatformIO's VS Code build/upload buttons after setting its upload port to COM6.

The firmware will continue sending `CHAR=...`, `MODE=...`, and `PRINT=...`, and additionally send `PRINT_TS=...` before each `PRINT=...`, and reply to a `SYNC=...` request.

## Run 30 trials

In PowerShell:

```powershell
python -m pip install pyserial
cd "MG400 python apps/Atom_MG400_Latency_Kit/MG400 python apps/mg400 writerapp"
python atom_mg400_writer_app_latency.py
```

1. **Connect Atom** on COM6. Look for `Atom clock sync` in the log. The PC can receive old firmware messages without the patch, but the Atom→PC measurements will be blank.
2. Leave **Latency test: pen-up command only** checked. It sends only a move to the lifted writing start, not a pen-down stroke. It won't advance across the paper.
3. Verify robot IP, starting XYZ/R and safe pen-up height for **today's real setup**. Use **Connect Robot**, **Setup Robot** and set speed to 20% (the GUI also limits speed to 20% when arming).
4. Check **Automatically write on Atom long press**. Click **Arm Atom writing**, read the confirmation, and confirm only if the real robot is safely configured and its physical emergency stop is reachable.
5. Click **Start 30-trial CSV**. Long-press the Atom **30 times**, allowing the previous command to finish before the next press. The app displays completed count, average and maximum delay.
6. After 30 completed first-command trials the logger automatically stops and Atom writing is disarmed.

The CSV is saved to `Nutilahendused/lab1/docs/latency.csv` if the app is inside the `RoboticsLesson` repository; otherwise in the same directory as the app. Existing `latency.csv` is backed up when you start a new set.

**Important limitations:** Firmware synchronization uncertainty includes USB/firmware processing jitter; results with uncertainty comparable to the measured delay are approximate. The firmware's pressure-monitoring loop can add jitter. Missing/ignored/failed robot command attempts are shown in the CSV as such. If you run without the firmware patch, T1-based columns are blank, but PC→first-command timing remains available.
