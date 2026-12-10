"""AtomS3R + MG400 integrated letter-writing GUI.

Requires the existing mg400_writer_app.py and mg400_writer.py in the SAME folder.
The writer's existing saved presets, letter geometry and MG400 commands are reused.

Install: python -m pip install pyserial
Run:     python atom_mg400_writer_app.py

AtomS3R protocol at 115200 baud (timestamp additions optional):
    SYNC=1,123,124     -> Atom clock synchronization (requires patch)
    PRINT_TS=A,12345   -> Atom send timestamp (requires patch)
    CHAR=A              -> selected character display
    MODE=ALPHA          -> mode display
    MODE_TOGGLE:NUMERIC -> mode display
    PRINT=A             -> long-press drawing request

Robot control is live when explicitly armed, using the existing writer module.
No actual robot was used to verify this integration. Confirm the start position,
pen-lift Z, drop distance, tool attachment, and clear robot work area before arming.
"""
#python enable_atom_latency.py Nutilahendused/lab1/sketch_sep12a/src/main.cpp

from __future__ import annotations

from datetime import datetime
import csv
from pathlib import Path
import shutil
import time
import queue
import re
import threading
import tkinter as tk
from tkinter import messagebox, ttk

from mg400_writer_app import MG400WriterApp

try:
    import serial
    from serial.tools import list_ports
except ImportError:
    serial = None
    list_ports = None

BAUD_RATE = 115200
_CHAR = re.compile(r"^CHAR=([A-Z0-9])$")
_PRINT = re.compile(r"^PRINT=([A-Z0-9])$")
_MODE = re.compile(r"^(?:MODE=|MODE_TOGGLE:)(ALPHA|NUMERIC)$")
_SHORT = re.compile(r"^Short press: ([A-Z0-9])$")
_PRINT_TS = re.compile(r"^PRINT_TS=([A-Z0-9]),(\d+)$")
_SYNC = re.compile(r"^SYNC=(\d+),(\d+),(\d+)$")
CSV_FIELDS = (
    "trial", "character", "atom_send_us", "estimated_atom_send_host_ns",
    "sync_offset_ns", "host_received_at", "host_received_ns", "robot_command_at", "robot_command_ns", "atom_to_pc_ms",
    "pc_to_robot_ms", "atom_to_robot_ms", "sync_uncertainty_ms", "sync_rtt_ms",
    "robot_command", "status", "mode", "notes"
)



def parse_atom_event(line: str) -> tuple[str, str] | None:
    """Parse just the known Atom firmware messages; ignore pressure logs."""
    line = line.strip()
    for event, pattern in (
        ("print", _PRINT),
        ("character", _CHAR),
        ("mode", _MODE),
        ("character", _SHORT),
    ):
        match = pattern.fullmatch(line)
        if match:
            return event, match.group(1)
    return None


class _MotionSocketTap:
    """Wrap the existing socket to record the actual first send() call.

    Keeps the user's original mg400_writer.py entirely unchanged.
    """

    def __init__(self, wrapped, writer):
        self._wrapped = wrapped
        self._writer = writer

    def send(self, data):
        callback = getattr(self._writer, "before_motion_send", None)
        if callback is not None:
            callback(data.decode("ascii", errors="replace").strip())
        return self._wrapped.send(data)

    def __getattr__(self, name):
        return getattr(self._wrapped, name)


class AtomMG400WriterApp(MG400WriterApp):
    """Original MG400 writer GUI plus AtomS3R serial receiver and trigger."""

    def __init__(self) -> None:
        self._events: queue.Queue[tuple[str, str]] = queue.Queue()
        self._serial_commands: queue.Queue[bytes] = queue.Queue()
        self._serial_stop = threading.Event()
        self._serial_thread: threading.Thread | None = None
        self._serial_connected = False
        self._closing = False
        self._robot_busy = False
        self._atom_armed = False
        self._letter_index = 0
        self._requests = 0
        self._stamp_pending = None  # (character, Atom clock us, arrival on PC ns)
        self._sync_offsets = []  # (effective RTT ns, clock offset ns)
        self._clock_offset_ns = None
        self._sync_uncertainty_ns = None
        self._sync_rtt_ns = None
        self._recording = False
        self._trials = []
        self._pending_robot_trial = None
        app_dir = Path(__file__).resolve().parent
        repo_root = next((parent for parent in (app_dir, *app_dir.parents)
                          if (parent / "Nutilahendused").is_dir()), None)
        self._csv_path = ((repo_root / "Nutilahendused" / "lab1" / "docs")
                          if repo_root is not None else app_dir) / "latency.csv"

        super().__init__()
        self.title("MG400 Text Writer + AtomS3R (COM6)")
        self.geometry("1180x1010")
        self.minsize(1050, 830)
        self.after(25, self._process_events)
        self.log_message("Atom receiver ready. Connect AtomS3R on COM6.")

    def _build_layout(self) -> None:
        """Keep the entire original UI; add one Atom control strip at the top."""
        panel = ttk.LabelFrame(self, text="AtomS3R — letter and number input", padding=10)
        panel.pack(side="top", fill="x", padx=14, pady=(10, 0))

        self.atom_port = tk.StringVar(value="COM6")
        self.atom_status = tk.StringVar(value="Disconnected")
        self.atom_character = tk.StringVar(value="—")
        self.atom_mode = tk.StringVar(value="Unknown")
        self.atom_request = tk.StringVar(value="—")
        self.atom_action = tk.StringVar(value="Receiver only — robot not armed")
        self.atom_auto_write = tk.BooleanVar(value=False)

        top = ttk.Frame(panel)
        top.pack(fill="x")
        ttk.Label(top, text="COM port:").pack(side="left")
        self.atom_port_box = ttk.Combobox(top, textvariable=self.atom_port, width=10)
        self.atom_port_box.pack(side="left", padx=(5, 6))
        ttk.Button(top, text="Refresh ports", command=self._refresh_ports).pack(side="left", padx=(0, 6))
        self.atom_connect_btn = ttk.Button(top, text="Connect Atom", command=self._connect_atom)
        self.atom_connect_btn.pack(side="left", padx=(0, 6))
        self.atom_disconnect_btn = ttk.Button(
            top, text="Disconnect Atom", command=self._disconnect_atom, state="disabled"
        )
        self.atom_disconnect_btn.pack(side="left", padx=(0, 6))
        self.atom_query_btn = ttk.Button(
            top, text="Get selected character", command=self._query_atom, state="disabled"
        )
        self.atom_query_btn.pack(side="left")
        ttk.Label(top, textvariable=self.atom_status).pack(side="right")

        second = ttk.Frame(panel)
        second.pack(fill="x", pady=(8, 0))
        ttk.Label(second, text="Selected:").pack(side="left")
        ttk.Label(second, textvariable=self.atom_character, font=("Segoe UI", 17, "bold"), width=3).pack(side="left")
        ttk.Label(second, text="Mode:").pack(side="left", padx=(14, 4))
        ttk.Label(second, textvariable=self.atom_mode, width=10).pack(side="left")
        ttk.Label(second, text="Last PRINT:").pack(side="left", padx=(14, 4))
        ttk.Label(second, textvariable=self.atom_request, font=("Segoe UI", 13, "bold"), width=4).pack(side="left")
        ttk.Checkbutton(
            second, text="Automatically write on Atom long press",
            variable=self.atom_auto_write, command=self._auto_write_changed
        ).pack(side="left", padx=(12, 6))
        self.atom_arm_btn = ttk.Button(second, text="Arm Atom writing", command=self._toggle_arm)
        self.atom_arm_btn.pack(side="left", padx=4)
        ttk.Button(second, text="Reset letter row", command=self._reset_letter_row).pack(side="left", padx=(4, 0))

        recorder = ttk.Frame(panel)
        recorder.pack(fill="x", pady=(8, 0))
        self.atom_pen_up_trial = tk.BooleanVar(value=True)
        ttk.Checkbutton(
            recorder, text="Latency test: pen-up command only (no drawing)",
            variable=self.atom_pen_up_trial,
        ).pack(side="left")
        self.record_btn = ttk.Button(recorder, text="Start 30-trial CSV", command=self._toggle_recording)
        self.record_btn.pack(side="left", padx=(14, 7))
        self.latency_status = tk.StringVar(value="Recording off")
        ttk.Label(recorder, textvariable=self.latency_status).pack(side="left")
        ttk.Label(panel, textvariable=self.atom_action).pack(anchor="w", pady=(8, 0))
        ttk.Label(
            panel,
            text="Short press: next symbol  |  Double press: letters/numbers  |  Long press: PRINT request  |  "
                 "Manual Write Text and saved positions below work as before."
        ).pack(anchor="w", pady=(3, 0))

        self._refresh_ports()
        super()._build_layout()

    def log_message(self, message: str) -> None:
        """Prevent background robot-writing threads from touching Tk widgets."""
        if threading.current_thread() is not threading.main_thread():
            self._events.put(("log", message))
        else:
            super().log_message(message)

    # ------------------ Serial connection ------------------
    def _refresh_ports(self) -> None:
        if list_ports is None:
            return
        ports = [p.device for p in list_ports.comports()]
        self.atom_port_box["values"] = ports
        # Respect COM6 as the user's known Atom port even if it isn't listed yet.

    def _connect_atom(self) -> None:
        if serial is None:
            messagebox.showerror("pyserial missing", "Install it in your Python environment:\npython -m pip install pyserial")
            return
        if self._serial_thread is not None and self._serial_thread.is_alive():
            return
        port = self.atom_port.get().strip()
        if not port:
            messagebox.showwarning("Atom COM port", "Choose a COM port, e.g. COM6.")
            return
        self._serial_stop.clear()
        self._serial_commands = queue.Queue()
        self.atom_status.set(f"Opening {port}...")
        self.atom_connect_btn.config(state="disabled")
        self.atom_port_box.config(state="disabled")
        self._serial_thread = threading.Thread(target=self._serial_reader, args=(port,), daemon=True)
        self._serial_thread.start()

    def _serial_reader(self, port: str) -> None:
        link = None
        try:
            link = serial.Serial()
            link.port = port
            link.baudrate = BAUD_RATE
            link.timeout = 0.2
            link.write_timeout = 1.0
            link.dsrdtr = False
            link.rtscts = False
            link.dtr = False
            link.rts = False
            link.open()
            self._events.put(("connected", port))
            link.write(b"GET_CHAR\n")
            sync_number = 0
            pending_sync = {}
            next_sync_at = 0.0
            while not self._serial_stop.is_set():
                try:
                    while True:
                        link.write(self._serial_commands.get_nowait())
                except queue.Empty:
                    pass
                # Several NTP-like round trips; choose the one with the lowest RTT.
                if time.monotonic() >= next_sync_at:
                    sync_number += 1
                    token = str(sync_number)
                    pending_sync[token] = time.perf_counter_ns()
                    link.write(f"SYNC={token}\n".encode("ascii"))
                    next_sync_at = time.monotonic() + (0.5 if sync_number < 8 else 8.0)
                    # Old firmware simply ignores this harmless command.
                    if len(pending_sync) > 24:
                        pending_sync = dict(list(pending_sync.items())[-12:])
                raw = link.readline()
                received_ns = time.perf_counter_ns()  # at serial-reader, NOT at Tk GUI poll
                if raw:
                    decoded = raw.decode("utf-8", errors="replace").strip()
                    if decoded:
                        sync = _SYNC.fullmatch(decoded)
                        if sync:
                            token, recv_us, sent_us = sync.groups()
                            sent_ns = pending_sync.pop(token, None)
                            if sent_ns is not None:
                                t2, t3 = int(recv_us)*1000, int(sent_us)*1000
                                device_delay = max(0, t3-t2)
                                effective_rtt_ns = max(0, received_ns-sent_ns-device_delay)
                                # Host - Atom offset; NTP midpoint, comparable monotonic domains.
                                offset_ns = ((sent_ns - t2) + (received_ns - t3)) // 2
                                self._events.put(("sync", (effective_rtt_ns, offset_ns)))
                        else:
                            # Wall-clock label and monotonic time captured together.
                            stamp = datetime.now().astimezone().isoformat(timespec="milliseconds")
                            self._events.put(("line", (decoded, received_ns, stamp)))
        except Exception as exc:
            self._events.put(("error", f"{type(exc).__name__}: {exc}"))
        finally:
            if link is not None:
                try:
                    link.close()
                except Exception:
                    pass
            self._events.put(("disconnected", port))

    def _disconnect_atom(self) -> None:
        self._serial_stop.set()
        self.atom_status.set("Disconnecting...")
        self.atom_disconnect_btn.config(state="disabled")
        self._disarm()

    def _query_atom(self) -> None:
        if self._serial_connected:
            self._serial_commands.put(b"GET_CHAR\n")

    def _process_events(self) -> None:
        if self._closing:
            return
        try:
            while True:
                event, data = self._events.get_nowait()
                if event == "connected":
                    self._serial_connected = True
                    self.atom_status.set(f"Connected: {data} / {BAUD_RATE}")
                    self.atom_disconnect_btn.config(state="normal")
                    self.atom_query_btn.config(state="normal")
                    self._clock_offset_ns = None
                    self._sync_uncertainty_ns = None
                    self._sync_rtt_ns = None
                    self._sync_offsets = []
                    self._stamp_pending = None
                    self.log_message(f"Atom connected on {data}. Time sync starting...")
                elif event == "disconnected":
                    self._serial_connected = False
                    self._disarm()
                    self.atom_status.set("Disconnected")
                    self.atom_port_box.config(state="normal")
                    self.atom_connect_btn.config(state="normal")
                    self.atom_disconnect_btn.config(state="disabled")
                    self.atom_query_btn.config(state="disabled")
                    self.log_message("Atom serial disconnected.")
                elif event == "error":
                    self.log_message("Atom connection error: " + data)
                elif event == "sync":
                    rtt_ns, offset_ns = data
                    self._sync_offsets.append((rtt_ns, offset_ns))
                    self._sync_offsets = sorted(self._sync_offsets)[:10]
                    best_rtt_ns, best_offset_ns = min(self._sync_offsets)
                    self._clock_offset_ns = best_offset_ns
                    self._sync_rtt_ns = best_rtt_ns
                    self._sync_uncertainty_ns = best_rtt_ns // 2
                    if len(self._sync_offsets) <= 2:
                        self.log_message(f"Atom clock sync: RTT {best_rtt_ns / 1e6:.2f} ms; "
                                         f"±{self._sync_uncertainty_ns / 1e6:.2f} ms estimated uncertainty")
                elif event == "line":
                    line, received_ns, received_at = data
                    printstamp = _PRINT_TS.fullmatch(line)
                    if printstamp:
                        self._stamp_pending = (printstamp.group(1), int(printstamp.group(2)), received_ns)
                    else:
                        parsed = parse_atom_event(line)
                        if parsed is not None:
                            if parsed[0] == "print":
                                self._on_print_event(parsed[1], received_ns, received_at)
                            else:
                                self._handle_atom(*parsed)
                elif event == "command_sent":
                    self._command_sent(*data)
                elif event == "log":
                    super().log_message(data)
                elif event == "robot_done":
                    outcome, trial_id, mode = data
                    self._robot_busy = False
                    self._pending_robot_trial = None
                    if outcome == "ok":
                        if mode == "draw":
                            self._letter_index += 1
                            self.atom_action.set(f"Drew character. Next slot: {self._letter_index}.")
                        else:
                            self.atom_action.set("Pen-up trial complete. Ready for next long press.")
                        self._mark_trial(trial_id, "completed")
                    else:
                        self._mark_trial(trial_id, "error", outcome)
                        self._disarm()
                        self.atom_action.set("Robot command failed; Atom writing disarmed.")
                        messagebox.showerror("Atom robot command failed", outcome)
                    self._update_record_status()
        except queue.Empty:
            pass
        self.after(25, self._process_events)

    def _handle_atom(self, event: str, value: str) -> None:
        if event == "mode":
            self.atom_mode.set("Numbers" if value == "NUMERIC" else "Letters")
        elif event == "character":
            self.atom_character.set(value)
        elif event == "print":
            # PRINT events are processed by _on_print_event() to preserve T2.
            return

    def _on_print_event(self, value: str, received_ns: int, received_at: str) -> None:
        self._requests += 1
        self.atom_character.set(value)
        self.atom_request.set(value)
        self.vars["text"].set(value)
        trial_id = None
        if self._recording:
            atom_us = None
            if self._stamp_pending and self._stamp_pending[0] == value:
                # Reject stale / unrelated paired timestamp lines.
                if 0 <= received_ns - self._stamp_pending[2] < 2_000_000_000:
                    atom_us = self._stamp_pending[1]
            self._stamp_pending = None
            atom_to_pc_ms = None
            estimated_atom_ns = None
            if atom_us is not None and self._clock_offset_ns is not None:
                estimated_atom_ns = atom_us * 1000 + self._clock_offset_ns
                atom_to_pc_ms = (received_ns - estimated_atom_ns) / 1e6
            trial_id = len(self._trials) + 1
            self._trials.append({
                "trial": trial_id,
                "character": value,
                "atom_send_us": atom_us if atom_us is not None else "",
                "estimated_atom_send_host_ns": estimated_atom_ns if estimated_atom_ns is not None else "",
                "sync_offset_ns": self._clock_offset_ns if estimated_atom_ns is not None else "",
                "host_received_at": received_at,
                "host_received_ns": received_ns,
                "robot_command_at": "", "robot_command_ns": "",
                "atom_to_pc_ms": self._fmt_ms(atom_to_pc_ms),
                "pc_to_robot_ms": "", "atom_to_robot_ms": "",
                "sync_uncertainty_ms": self._fmt_ms(self._sync_uncertainty_ns / 1e6)
                    if atom_to_pc_ms is not None else "",
                "sync_rtt_ms": self._fmt_ms(self._sync_rtt_ns / 1e6)
                    if atom_to_pc_ms is not None else "",
                "robot_command": "", "status": "received_only",
                "mode": "pen_up" if self.atom_pen_up_trial.get() else "draw",
                "notes": "No synced Atom time; upload latency-enhanced firmware for T1"
                    if atom_us is None or self._clock_offset_ns is None else "",
            })
            self._write_csv()
        self.log_message(f"Atom PRINT={value}; trial {trial_id or 'not recorded'}")
        self._update_record_status()
        if self.atom_auto_write.get() and self._atom_armed:
            self._start_robot_print(value, trial_id)
        else:
            self.atom_action.set(f"Received PRINT={value}; robot not armed / auto off.")

    @staticmethod
    def _fmt_ms(value):
        return "" if value is None else f"{value:.3f}"

    def _toggle_recording(self) -> None:
        if self._recording:
            self._recording = False
            self.record_btn.configure(text="Start 30-trial CSV")
            self.log_message(f"Latency recording stopped: {self._csv_path}")
            self._update_record_status()
            return
        if self._robot_busy:
            messagebox.showwarning("Busy", "Finish the current robot command before starting a new log.")
            return
        if self._csv_path.exists():
            backup = self._csv_path.with_name(
                f"latency_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv")
            shutil.copy2(self._csv_path, backup)
        self._trials = []
        self._recording = True
        self.record_btn.configure(text="Stop recording")
        self._write_csv()
        self.log_message(f"Recording 30 Atom presses to {self._csv_path}")
        self._update_record_status()

    def _write_csv(self) -> None:
        self._csv_path.parent.mkdir(parents=True, exist_ok=True)
        with self._csv_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
            writer.writeheader()
            writer.writerows(self._trials)

    def _find_trial(self, trial_id):
        if trial_id is None:
            return None
        return next((x for x in self._trials if x["trial"] == trial_id), None)

    def _mark_trial(self, trial_id, status, notes="") -> None:
        row = self._find_trial(trial_id)
        if row is not None:
            row["status"] = status
            if notes:
                row["notes"] = (str(row["notes"]) + "; " + notes).strip("; ")
            self._write_csv()

    def _command_sent(self, trial_id, command_ns, command_iso, command):
        row = self._find_trial(trial_id)
        if row is None or row["robot_command_ns"]:
            return
        row["robot_command_ns"] = command_ns
        row["robot_command_at"] = command_iso
        row["robot_command"] = command
        # This is time until first command's socket.send() invocation, NOT motor motion onset.
        pc_to_robot_ms = (command_ns - int(row["host_received_ns"])) / 1e6
        row["pc_to_robot_ms"] = self._fmt_ms(pc_to_robot_ms)
        if row["atom_to_pc_ms"] != "":
            row["atom_to_robot_ms"] = self._fmt_ms(float(row["atom_to_pc_ms"]) + pc_to_robot_ms)
        row["status"] = "command_sent"
        self._write_csv()
        self._update_record_status()

    def _update_record_status(self) -> None:
        if not hasattr(self, "latency_status"):
            return
        valid = [r for r in self._trials if r["status"] == "completed" and r["robot_command_ns"]]
        pc_times = [float(r["pc_to_robot_ms"]) for r in valid]
        atom_times = [float(r["atom_to_pc_ms"]) for r in valid if r["atom_to_pc_ms"] != ""]
        parts = [f"{len(valid)}/30 commands sent ({len(self._trials)} presses)"]
        if pc_times:
            parts.append(f"PC→MG400 avg {sum(pc_times)/len(pc_times):.1f} ms, max {max(pc_times):.1f} ms")
        if atom_times:
            parts.append(f"Atom→PC avg {sum(atom_times)/len(atom_times):.1f} ms, max {max(atom_times):.1f} ms")
        if not self._recording:
            parts.insert(0, "Stopped")
        self.latency_status.set(" | ".join(parts))
        if self._recording and len(valid) >= 30 and not self._robot_busy:
            self._recording = False
            self.record_btn.configure(text="Start 30-trial CSV")
            self._disarm()
            self.log_message("30 command-send trials recorded; automatically disarmed.")

    # ------------------ Robot writing ------------------
    def _auto_write_changed(self) -> None:
        if not self.atom_auto_write.get():
            self._disarm()

    def _disarm(self) -> None:
        self._atom_armed = False
        if hasattr(self, "atom_arm_btn"):
            self.atom_arm_btn.configure(text="Arm Atom writing")
        if hasattr(self, "atom_action"):
            self.atom_action.set("Atom writing disarmed. PRINT requests are still displayed.")

    def _toggle_arm(self) -> None:
        if self._atom_armed:
            self._disarm()
            return
        if self._robot_busy:
            self.log_message("Cannot arm while a robot command is running.")
            return
        if not self._serial_connected:
            messagebox.showwarning("Atom not connected", "First connect the AtomS3R on COM6.")
            return
        if not self.atom_auto_write.get():
            messagebox.showinfo("Auto-writing off", "Select 'Automatically write on Atom long press' first.")
            return
        try:
            self.apply_settings_to_writer(show_log=False)
            if not self.writer.settings.live_robot or not self.writer.is_connected:
                messagebox.showwarning("MG400 not connected", "Connect and set up the MG400 using the buttons below.")
                return
            self._ensure_motion_tap()
            s = self.writer.settings
            if s.pen_drop >= 0:
                raise ValueError("Pen drop must be a negative Z movement in this writer.")
            # Initial physical demo must run at the teacher's recommended 20% speed.
            if s.speed_factor > 20:
                self.vars["speed_factor"].set("20")
                self.apply_settings_to_writer(show_log=False)
                self.writer.send_dashboard("SpeedFactor(20)")
                self.log_message("Speed reduced to 20% for Atom drawing demo.")
        except Exception as exc:
            self.show_error("Robot configuration", exc)
            return

        start = self.writer.writing_start()
        message = (
            f"Ready to accept physical robot movement from Atom long presses?\n\n"
            f"MG400: {self.writer.settings.ip}\n"
            f"Writing start (lifted): X={start[0]:.2f}, Y={start[1]:.2f}, "
            f"Z={start[2]:.2f}, R={start[3]:.2f}\n"
            f"Pen down Z: {start[2] + self.writer.settings.pen_drop:.2f}\n\n"
            "Confirm this position and tool clearance are correct for today's paper/holder, "
            "that the robot was set up, the workspace is clear, and the physical emergency stop is accessible. "
            + ("On PRINT, it will move to the lifted start ONLY (no drawing)."
             if self.atom_pen_up_trial.get() else
             "On PRINT, it will move to the saved start and draw the selected character.")
        )
        if not messagebox.askyesno("Arm Atom → MG400 writing", message):
            return
        self._atom_armed = True
        self.atom_arm_btn.configure(text="Disarm Atom writing")
        self.atom_action.set("ARMED — long press on Atom can move the physical MG400.")
        self.log_message("Atom writing ARMED. Press the physical E-stop in an emergency.")

    def _check_paper_bounds(self, index: int) -> None:
        s = self.writer.settings
        x, y, _, _ = self.writer.writing_start()
        y += index * s.letter_step
        if not (
            s.paper_min_x <= x - s.half_height <= x + s.half_height <= s.paper_max_x
            and s.paper_min_y <= y - s.half_width <= y + s.half_width <= s.paper_max_y
        ):
            raise ValueError(
                f"Letter slot {index + 1} exceeds configured paper bounds; reset row "
                "or correct the paper limits/starting point before drawing."
            )

    def _start_robot_print(self, letter: str, trial_id=None) -> None:
        if self._robot_busy:
            self._mark_trial(trial_id, "ignored_busy", "A previous robot command was still active")
            self.log_message(f"Ignored PRINT={letter}: previous robot command still active.")
            return
        trial_pen_up = self.atom_pen_up_trial.get()
        try:
            self.apply_settings_to_writer(show_log=False)
            if not self.writer.is_connected:
                raise RuntimeError("MG400 disconnected; drawing request not executed.")
            if not trial_pen_up:
                self._check_paper_bounds(self._letter_index)
        except Exception as exc:
            self._mark_trial(trial_id, "rejected", str(exc))
            self._disarm()
            self.show_error("Cannot start Atom drawing", exc)
            return

        self._robot_busy = True
        index = self._letter_index
        self._pending_robot_trial = trial_id
        mode = "pen_up" if trial_pen_up else "draw"
        self.atom_action.set(f"{'Pen-up timing trial' if trial_pen_up else 'Drawing '+letter}...")
        threading.Thread(target=self._robot_print_worker, args=(letter, index, trial_id, mode), daemon=True).start()

    def _robot_print_worker(self, letter: str, index: int, trial_id, mode: str) -> None:
        first_command = False

        def before_send(cmd: str):
            nonlocal first_command
            if first_command:
                return
            first_command = True
            # High-resolution time immediately before motion socket.send().
            now_ns = time.perf_counter_ns()
            now_iso = datetime.now().astimezone().isoformat(timespec="milliseconds")
            self._events.put(("command_sent", (trial_id, now_ns, now_iso, cmd)))

        self.writer.before_motion_send = before_send
        try:
            # First command: move to saved lifted position, pen never descends in trial mode.
            self.writer.go_to_writing_start()
            if mode == "draw":
                if index:
                    self.writer.rel_move(0, index * self.writer.settings.letter_step, 0, 0)
                self.writer.write_text(letter)
        except Exception as exc:
            self._events.put(("robot_done", (f"{type(exc).__name__}: {exc}", trial_id, mode)))
        else:
            self._events.put(("robot_done", ("ok", trial_id, mode)))
        finally:
            self.writer.before_motion_send = None

    def _reset_letter_row(self) -> None:
        if self._robot_busy:
            self.log_message("Cannot reset the row during drawing.")
            return
        self._letter_index = 0
        self.log_message("Atom letter row reset to first slot (no robot movement).")

    # Don't issue GUI robot commands concurrently with Atom's drawing worker.
    def _guard(self, action: str) -> bool:
        if self._robot_busy:
            self.log_message(f"Robot busy: {action} unavailable until drawing completes.")
            return False
        return True

    def _ensure_motion_tap(self) -> None:
        # Attach only to the physical motion socket, not the dashboard socket.
        sock = self.writer.motion_sock
        if sock is not None and not isinstance(sock, _MotionSocketTap):
            self.writer.motion_sock = _MotionSocketTap(sock, self.writer)

    def on_connect(self) -> None:
        if self._guard("Connect"):
            super().on_connect()
            self._ensure_motion_tap()

    def on_setup_robot(self) -> None:
        if self._guard("Setup"):
            super().on_setup_robot()

    def on_move_to_start(self) -> None:
        if self._guard("Move to Start"):
            self._disarm()
            super().on_move_to_start()

    def on_write_text(self) -> None:
        if self._guard("Write Text"):
            self._disarm()
            super().on_write_text()

    def on_underline(self) -> None:
        if self._guard("Underline"):
            self._disarm()
            super().on_underline()

    def on_go_to_preset(self, index: int) -> None:
        if self._guard("Go to preset"):
            self._disarm()
            super().on_go_to_preset(index)

    def on_save_current_pose(self, index: int) -> None:
        if self._guard("Save Current Pose"):
            super().on_save_current_pose(index)

    def on_close(self) -> None:
        if self._guard("Close Connection"):
            self._disarm()
            super().on_close()

    def destroy(self) -> None:
        if self._robot_busy:
            messagebox.showwarning(
                "MG400 is drawing",
                "A motion sequence is in progress. Use the physical emergency stop "
                "if needed; close the app after the current command finishes."
            )
            return
        self._recording = False
        self._closing = True
        self._serial_stop.set()
        super().destroy()


if __name__ == "__main__":
    AtomMG400WriterApp().mainloop()
