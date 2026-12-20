"""Local Lab 3 two-relay GUI for relay_timer_test (Python 3 + pyserial).

The Atom owns every pulse's cutoff timer. Host deadlines detect missing
replies; they are not pulse timers and never cause a new activation.
"""
import time
import tkinter as tk
from datetime import datetime
from tkinter import messagebox, ttk

BAUD = 230400
POLL_MS = 40
BOOT_WAIT = 0.5
REPLY_TIMEOUT = 1.5
UV_HOLD_SECONDS = 0.6
MAX_RX_LINE = 512
MIN_MS = 50
LIMITS = {"PULSE": 3000, "UV": 1000}
LABELS = {"PULSE": "Solenoid", "UV": "UV lamp"}
PRESETS = {"PULSE": (50, 100, 200, 500, 1000, 3000),
           "UV": (50, 100, 200, 500, 1000)}


def duration_ms(channel, value):
    """Accept only whole milliseconds within the firmware's actual limits."""
    value = str(value).strip()
    if not value.isascii() or not value.isdecimal() or len(value) > 10:
        raise ValueError(f"Enter an integer from {MIN_MS} to {LIMITS[channel]} ms.")
    ms = int(value)
    if not MIN_MS <= ms <= LIMITS[channel]:
        raise ValueError(f"Enter an integer from {MIN_MS} to {LIMITS[channel]} ms.")
    return ms


class RelaySession:
    """Small, testable state machine for the firmware's newline protocol.

    One request at a time (except STOP, which preempts other requests).
    OFF means firmware-reported GPIO state, not measured relay contacts.
    """

    def __init__(self, send, note, clock=time.monotonic):
        self.send = send
        self.note = note
        self.clock = clock
        self.phase = "disconnected"
        self.message = "Disconnected — outputs not confirmed"
        self.outputs = dict.fromkeys(LIMITS)
        self.deadline = None
        self.expected = None
        self.status_pair = {}
        self.stop_error = None
        self.stop_confirmed = False
        self.late_banner = False
        self.retried = False

    @property
    def ready(self):
        return self.phase == "ready" and all(v is False for v in self.outputs.values())

    @property
    def can_check(self):
        return self.ready or (self.phase == "fault" and self.stop_confirmed)

    def _unknown(self):
        self.outputs = dict.fromkeys(LIMITS)

    def opened(self):
        self._unknown()
        self.retried = False
        self.phase = "boot"
        self.message = "Connected — waiting for Atom"
        self.deadline = self.clock() + BOOT_WAIT
        self.expected = None
        self.stop_confirmed = False
        self.stop_error = None
        self.status_pair.clear()

    def disconnected(self, message="Disconnected — outputs not confirmed"):
        self._unknown()
        self.phase = "disconnected"
        self.message = message
        self.deadline = self.expected = None
        self.stop_confirmed = False
        self.stop_error = None
        self.status_pair.clear()

    def _idle(self):
        self.phase = "ready"
        self.message = "Ready — both outputs reported OFF"
        self.deadline = self.expected = None
        self.stop_confirmed = False
        self.stop_error = None

    def _check(self, *, initial=False):
        self.phase = "initial_status" if initial else "checking"
        self.message = "Checking both outputs…"
        self.status_pair.clear()
        self.deadline = self.clock() + REPLY_TIMEOUT
        self.send("STATUS")

    def check_status(self):
        if self.can_check:
            self._check()

    def start(self, channel, value, *, authorized=False):
        ms = duration_ms(channel, value)
        if not self.ready:
            return False
        if channel == "UV" and not authorized:
            raise ValueError("Hold the UV button, then release to send one pulse.")
        self.phase = "await_start"
        self.message = f"{LABELS[channel]} requested — waiting for firmware"
        self.outputs[channel] = None
        self.expected = (channel, ms)
        self.deadline = self.clock() + REPLY_TIMEOUT
        self.send(f"{channel} {ms}")
        return True

    def stop(self, reason=None):
        if self.phase in ("disconnected", "stopping"):
            return
        self._unknown()
        self.phase = "stopping"
        self.expected = None
        self.status_pair.clear()
        self.stop_error = reason
        self.stop_confirmed = False
        self.message = "STOP sent — awaiting confirmation"
        if reason:
            self.note(reason + "; requesting STOP (no activation retry).")
            self.message = reason + " — requesting STOP"
        self.deadline = self.clock() + REPLY_TIMEOUT
        self.send("STOP")

    def handle(self, line):
        """Process a complete line, in serial order; unrelated lines never unlock."""
        if self.phase == "disconnected":
            return
        if self.phase == "stopping":
            # Discard earlier command/status replies until STOP's own ack.
            if line == "STOPPED":
                self.outputs = dict.fromkeys(LIMITS, False)
                self.deadline = None
                if self.stop_error:
                    self.phase = "fault"
                    self.stop_confirmed = True
                    self.message = self.stop_error + " — STOPPED; check status to resume"
                else:
                    self._idle()
            return
        if line.startswith("READY:"):
            # Opening USB can reset the board. The banner may arrive in the
            # same read as the first STATUS replies, even after BOOT_WAIT.
            if self.phase == "initial_status":
                self.late_banner = not self.retried
                self.status_pair.clear()
            elif self.phase != "boot":
                self.stop("Atom restarted")
            return
        if line.startswith("ERR:"):
            self.stop("Firmware error: " + line[4:].strip())
            return
        if line == "STOPPED":
            # Late acknowledgements after a timeout cannot unlock the controls.
            if self.phase != "fault":
                self.stop("Unexpected STOP acknowledgement")
            return
        status_lines = {"RELAY ON": ("PULSE", True), "RELAY OFF": ("PULSE", False),
                        "UV ON": ("UV", True), "UV OFF": ("UV", False)}
        if line in status_lines:
            if self.phase not in ("initial_status", "checking"):
                return
            channel, on = status_lines[line]
            # STATUS is a pair in a known order. Never use a single OFF to unlock.
            if channel == "PULSE":
                self.status_pair = {channel: on}
            elif "PULSE" in self.status_pair:
                self.status_pair[channel] = on
                self.outputs = self.status_pair.copy()
                if any(self.outputs.values()):
                    self.stop("Unexpected active output reported")
                else:
                    self._idle()
            return
        for channel in LIMITS:
            prefix = channel + "_START,"
            if line.startswith(prefix):
                if (self.phase != "await_start" or self.expected is None
                        or line != f"{self.expected[0]}_START,{self.expected[1]}"):
                    self.stop("Unexpected pulse start reply")
                    return
                self.outputs[channel] = True
                self.phase = "running"
                self.message = f"{LABELS[channel]} ON — {self.expected[1]} ms requested"
                self.deadline = self.clock() + self.expected[1] / 1000 + REPLY_TIMEOUT
                return
            if line == channel + "_END":
                if self.phase == "running" and self.expected and self.expected[0] == channel:
                    self.outputs[channel] = False
                    self.expected = None
                    self._check()
                else:
                    self.stop("Unexpected pulse completion reply")
                return

    def tick(self):
        now = self.clock()
        if self.deadline is not None and now >= self.deadline:
            if self.phase == "boot":
                self.late_banner = False
                self._check(initial=True)
            elif self.phase == "initial_status" and self.late_banner and not self.status_pair:
                # The first query may have arrived before serial was ready.
                # Only retry this read-only query, once, and never a pulse.
                self.retried = True
                self.late_banner = False
                self._check(initial=True)
            elif self.phase == "stopping":
                self._unknown()
                self.deadline = None
                self.phase = "fault"
                self.stop_confirmed = False
                self.message = "STOP unconfirmed — isolate power if necessary; retry STOP"
                self.note(self.message)
            elif self.phase in ("initial_status", "checking"):
                self.stop("STATUS timed out")
            elif self.phase in ("await_start", "running"):
                self.stop("START reply timed out" if self.phase == "await_start" else "END reply timed out")


class App:
    def __init__(self, root):
        import serial
        from serial.tools import list_ports
        self.serial = serial
        self.list_ports = list_ports
        self.root = root
        self.ser = None
        self.rx = bytearray()
        self.port = tk.StringVar(value="COM6")
        self.connection = tk.StringVar(value="Disconnected")
        self.status = tk.StringVar(value="Disconnected — outputs not confirmed")
        self.ms = {"PULSE": tk.StringVar(value="200"), "UV": tk.StringVar(value="100")}
        self.uv_press = None
        self.uv_hint_timer = None
        self.pending_disconnect = False
        self.pending_close = False
        self.session = RelaySession(self.write, self.note)
        self.indicators = {}
        self.activation = {}
        self.duration_widgets = {}
        self.range_labels = {}

        root.title("Lab 3 | Solenoid & UV control · v1.1")
        root.geometry("820x660")
        root.minsize(760, 600)
        panel = ttk.Frame(root, padding=16)
        panel.pack(fill="both", expand=True)
        ttk.Label(panel, text="Solenoid & UV control", font=("Segoe UI", 19, "bold")).pack(anchor="w")
        ttk.Label(panel, text="AtomS3R · local USB serial · 230400 baud").pack(anchor="w", pady=(0, 12))
        row = ttk.Frame(panel)
        row.pack(fill="x")
        ttk.Label(row, text="Serial port").pack(side="left")
        self.combo = ttk.Combobox(row, textvariable=self.port, width=12)
        self.combo.pack(side="left", padx=8)
        self.refresh_btn = ttk.Button(row, text="Refresh", command=self.refresh)
        self.refresh_btn.pack(side="left")
        ttk.Label(row, textvariable=self.connection).pack(side="left", padx=12)
        self.conn = ttk.Button(row, text="Connect", command=self.toggle)
        self.conn.pack(side="right")
        ttk.Label(panel, textvariable=self.status, font=("Segoe UI", 11, "bold"),
                  wraplength=650).pack(anchor="w", pady=12)

        channels = ttk.Frame(panel)
        channels.pack(fill="x")
        for col, channel in enumerate(LIMITS):
            channels.columnconfigure(col, weight=1, uniform="channel")
            frame = ttk.LabelFrame(channels, text=LABELS[channel], padding=12)
            frame.grid(row=0, column=col, sticky="nsew", padx=(0, 6) if col == 0 else (6, 0))
            header = ttk.Frame(frame)
            header.pack(fill="x")
            ttk.Label(header, text="GPIO2 · valve" if col == 0 else "GPIO7 · 405 nm lamp").pack(side="left")
            indicator = tk.Label(header, text="UNKNOWN", width=10, font=("Segoe UI", 10, "bold"))
            indicator.pack(side="right")
            self.indicators[channel] = indicator
            row = ttk.Frame(frame)
            row.pack(fill="x", pady=(12, 6))
            ttk.Label(row, text="Duration (ms)").pack(side="left")
            entry = ttk.Entry(row, textvariable=self.ms[channel], width=8)
            entry.pack(side="left", padx=6)
            range_label = ttk.Label(row, text=f"{MIN_MS}–{LIMITS[channel]} ms")
            range_label.pack(side="right")
            self.range_labels[channel] = range_label
            widgets = [entry]
            presets = ttk.Frame(frame)
            presets.pack(fill="x", pady=(0, 8))
            for i, value in enumerate(PRESETS[channel]):
                button = ttk.Button(presets, text=str(value), width=7,
                                    command=lambda c=channel, v=value: self.ms[c].set(str(v)))
                button.grid(row=i // 3, column=i % 3, sticky="ew", padx=2, pady=2)
                presets.columnconfigure(i % 3, weight=1)
                widgets.append(button)
            self.duration_widgets[channel] = widgets
            if channel == "PULSE":
                ttk.Label(frame, text="3000 ms is for unloaded tests only.",
                          wraplength=290).pack(anchor="w", pady=(0, 8))
                button = ttk.Button(frame, text="Pulse solenoid", command=lambda: self.activate("PULSE"))
            else:
                ttk.Label(frame, text="Local use only. Check enclosure and eye/skin protection.",
                          wraplength=290).pack(anchor="w", pady=(0, 8))
                # No command binding: a keyboard shortcut or a quick click
                # must never trigger the lamp. Only a deliberate release can.
                button = ttk.Button(frame, text="Hold UV for 0.6 s, then release", takefocus=False)
                button.bind("<ButtonPress-1>", self.press_uv)
                button.bind("<ButtonRelease-1>", self.release_uv)
                button.bind("<Leave>", self.cancel_uv)
                root.bind("<FocusOut>", self.on_focus_out, add="+")
                root.bind("<Unmap>", self.on_focus_out, add="+")
            self.activation[channel] = button
            button.pack(fill="x", side="bottom", ipady=4)
            self.ms[channel].trace_add("write", self.duration_changed)

        row = ttk.Frame(panel)
        row.pack(fill="x", pady=12)
        self.stop_btn = tk.Button(row, text="STOP BOTH OUTPUTS", command=self.stop, bg="#a62828",
                                  fg="white", activebackground="#862020", activeforeground="white",
                                  font=("Segoe UI", 11, "bold"))
        self.stop_btn.pack(side="left", fill="x", expand=True, ipady=5)
        self.status_btn = ttk.Button(row, text="Check status", command=self.check_status)
        self.status_btn.pack(side="right", padx=(8, 0))
        ttk.Label(panel, text="Serial log · firmware-reported state, not measured flow or light").pack(anchor="w")
        logframe = ttk.Frame(panel)
        logframe.pack(fill="both", expand=True)
        self.log = tk.Text(logframe, height=8, font=("Consolas", 10), wrap="word", state="disabled")
        scroll = ttk.Scrollbar(logframe, command=self.log.yview)
        self.log.configure(yscrollcommand=scroll.set)
        scroll.pack(side="right", fill="y")
        self.log.pack(side="left", fill="both", expand=True)
        ttk.Label(panel, text="Atom controls the cutoff. Software STOP is not an emergency stop; "
                             "keep physical power isolation accessible.", wraplength=650).pack(anchor="w", pady=(8, 0))
        self.refresh()
        self.render()
        root.protocol("WM_DELETE_WINDOW", self.close)
        root.after(POLL_MS, self.poll)

    def refresh(self):
        try:
            ports = [p.device for p in self.list_ports.comports()]
        except OSError as exc:
            self.note("Port enumeration failed: " + str(exc))
            return
        self.combo["values"] = ports
        if self.port.get() not in ports and ports:
            self.port.set(ports[0])

    def note(self, msg):
        self.log.configure(state="normal")
        self.log.insert("end", f"[{datetime.now().strftime('%H:%M:%S.%f')[:-3]}] {msg}\n")
        if int(self.log.index("end-1c").split(".")[0]) > 2000:
            self.log.delete("1.0", "201.0")
        self.log.see("end")
        self.log.configure(state="disabled")

    def duration_changed(self, *_):
        self.cancel_uv()
        self.render()

    def on_focus_out(self, event):
        if event.widget is self.root:
            self.cancel_uv()

    def cancel_uv(self, event=None):
        if self.uv_hint_timer is not None:
            self.root.after_cancel(self.uv_hint_timer)
            self.uv_hint_timer = None
        if self.uv_press is not None:
            self.uv_press = None
            self.activation["UV"].configure(text="Hold UV for 0.6 s, then release")

    def press_uv(self, event):
        self.cancel_uv()
        if (self.ser is not None and self.session.ready and not self.pending_disconnect
                and not self.activation["UV"].instate(["disabled"])):
            self.uv_press = (self.session.clock(), self.ms["UV"].get())
            self.activation["UV"].configure(text="Keep holding…")
            self.uv_hint_timer = self.root.after(int(UV_HOLD_SECONDS * 1000), self.uv_hint)
        return "break"

    def uv_hint(self):
        self.uv_hint_timer = None
        if self.uv_press is not None:
            self.activation["UV"].configure(text=f"Release for one {self.uv_press[1]} ms UV pulse")

    def release_uv(self, event):
        press = self.uv_press
        self.cancel_uv()
        button = self.activation["UV"]
        if (press is not None and self.session.clock() >= press[0] + UV_HOLD_SECONDS
                and 0 <= event.x < button.winfo_width() and 0 <= event.y < button.winfo_height()
                and press[1] == self.ms["UV"].get() and self.session.ready
                and not button.instate(["disabled"])):
            self.activate("UV", authorized=True)
        return "break"

    def render(self):
        connected = self.ser is not None
        ready = connected and self.session.ready and not self.pending_disconnect
        if not ready:
            self.cancel_uv()
        self.connection.set(f"Connected · {self.ser.port}" if connected else "Disconnected")
        self.status.set(self.session.message)
        self.conn.configure(text="Disconnecting…" if self.pending_disconnect else ("Disconnect" if connected else "Connect"),
                            state="disabled" if self.pending_disconnect else "normal")
        self.combo.configure(state="disabled" if connected else "normal")
        self.refresh_btn.configure(state="disabled" if connected else "normal")
        self.stop_btn.configure(state="normal" if connected and self.session.phase != "stopping" else "disabled")
        self.status_btn.configure(state="normal" if connected and self.session.can_check and not self.pending_disconnect else "disabled")
        for channel, indicator in self.indicators.items():
            value = self.session.outputs[channel]
            text, color = ("UNKNOWN", "#616a73") if value is None else (("ON", "#b54708") if value else ("OFF", "#28734c"))
            indicator.configure(text=text, bg=color, fg="white")
            try:
                ms = duration_ms(channel, self.ms[channel].get())
            except ValueError:
                ms = None
            self.range_labels[channel].configure(
                text=f"{MIN_MS}–{LIMITS[channel]} ms" + (" required" if ms is None else ""),
                foreground="#a62828" if ms is None else "")
            editable = not connected or self.session.phase in ("ready", "checking", "fault")
            for widget in self.duration_widgets[channel]:
                widget.configure(state="normal" if editable else "disabled")
            self.activation[channel].configure(state="normal" if ready and ms is not None else "disabled")

    def toggle(self):
        if self.ser is not None:
            self.disconnect()
            return
        try:
            self.ser = self.serial.Serial(self.port.get().strip(), BAUD, timeout=0, write_timeout=0.3)
        except (OSError, ValueError) as exc:
            self.note(str(exc))
            messagebox.showerror("Cannot connect", f"{exc}\nClose Miniterm or other serial monitors first.")
            return
        self.rx.clear()
        self.note("Connected to " + self.ser.port)
        self.session.opened()
        self.render()

    def write(self, command):
        payload = (command + "\n").encode("ascii")
        if self.ser is None or self.ser.write(payload) != len(payload):
            raise OSError("Serial write incomplete")
        self.note("> " + command)

    def activate(self, channel, *, authorized=False):
        if self.ser is None or self.pending_disconnect:
            return
        try:
            self.session.start(channel, self.ms[channel].get(), authorized=authorized)
        except ValueError as exc:
            messagebox.showwarning("Pulse", str(exc))
        except OSError as exc:
            self.fail(exc)
        self.render()

    def stop(self):
        try:
            self.session.stop()
        except OSError as exc:
            self.fail(exc)
        self.render()

    def check_status(self):
        try:
            self.session.check_status()
        except OSError as exc:
            self.fail(exc)
        self.render()

    def poll(self):
        # Read USB without sending idle commands or reconfiguring widgets on
        # every tick. STOP and deadlines remain active throughout a pulse.
        before = (self.session.phase, self.session.message, self.ser)
        if self.ser is not None:
            try:
                self.rx.extend(self.ser.read(min(self.ser.in_waiting, 8192)))
                while b"\n" in self.rx:
                    raw, _, rest = self.rx.partition(b"\n")
                    self.rx = bytearray(rest)
                    if len(raw) > MAX_RX_LINE:
                        self.session.stop("Invalid serial frame")
                        continue
                    line = raw.decode("utf-8", errors="replace").strip()
                    if line:
                        self.note("< " + line)
                        self.session.handle(line)
                if len(self.rx) > MAX_RX_LINE:
                    self.rx.clear()
                    self.session.stop("Invalid serial frame")
                self.session.tick()
                if self.pending_disconnect and self.session.phase != "stopping":
                    self.finish_disconnect()
            except OSError as exc:
                self.fail(exc)
        if self.pending_close and self.ser is None:
            self.root.destroy()
            return
        if before != (self.session.phase, self.session.message, self.ser):
            self.render()
        self.root.after(POLL_MS, self.poll)

    def fail(self, exc):
        self.note("Serial error: " + str(exc))
        # A partial write might have reached the Atom; don't assume OFF.
        try:
            if self.ser is not None:
                # Invalidate any partial command before the newline; a bare
                # newline could accidentally complete a valid activation.
                self.ser.write(b"!\nSTOP\n")
                self.note("STOP attempted; no acknowledgement verified")
        except OSError:
            pass
        self.finish_disconnect("Connection lost — outputs not confirmed; check hardware")

    def disconnect(self):
        self.pending_disconnect = True
        self.stop()  # Wait for STOPPED or its bounded reply timeout before closing.

    def finish_disconnect(self, message=None):
        if message is None:
            confirmed = all(v is False for v in self.session.outputs.values())
            message = ("Disconnected — STOP acknowledged before closing" if confirmed else
                       "Disconnected — STOP not confirmed; check hardware")
        if self.ser is not None:
            try:
                self.ser.close()
            except OSError as exc:
                self.note("Close failed: " + str(exc))
        self.ser = None
        self.rx.clear()
        self.pending_disconnect = False
        self.session.disconnected(message)
        self.note(message)

    def close(self):
        if self.ser is None:
            self.root.destroy()
        else:
            self.pending_close = True
            self.disconnect()


if __name__ == "__main__":
    root = tk.Tk()
    try:
        App(root)
    except ImportError:
        root.destroy()
        raise SystemExit("Install pyserial first: python -m pip install pyserial")
    root.mainloop()
