"""Host-side protocol tests. No serial port or connected hardware required."""
import unittest
from types import SimpleNamespace
from solenoid_control import App, RelaySession, duration_ms, REPLY_TIMEOUT, BOOT_WAIT, UV_HOLD_SECONDS


class Clock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now

    def advance(self, seconds):
        self.now += seconds


class ProtocolTests(unittest.TestCase):
    def setUp(self):
        self.clock = Clock()
        self.sent = []
        self.notes = []
        self.session = RelaySession(self.sent.append, self.notes.append, self.clock)
        self.session.opened()

    def sync(self):
        self.clock.advance(BOOT_WAIT)
        self.session.tick()
        self.assertEqual(self.sent[-1], "STATUS")
        self.session.handle("RELAY OFF")
        self.assertFalse(self.session.ready)
        self.session.handle("UV OFF")
        self.assertTrue(self.session.ready)

    def test_requires_both_status_replies(self):
        self.assertFalse(self.session.start("PULSE", 200))
        self.sync()
        self.assertEqual(self.session.outputs, {"PULSE": False, "UV": False})

    def test_status_uv_off_alone_never_unlocks(self):
        self.clock.advance(BOOT_WAIT)
        self.session.tick()
        self.session.handle("UV OFF")
        self.assertFalse(self.session.ready)
        self.clock.advance(REPLY_TIMEOUT + 0.01)
        self.session.tick()
        self.assertEqual(self.sent[-1], "STOP")

    def test_solenoid_pulse_and_mutual_exclusion(self):
        self.sync()
        self.assertTrue(self.session.start("PULSE", 200))
        self.assertEqual(self.sent[-1], "PULSE 200")
        self.assertIsNone(self.session.outputs["PULSE"])
        self.assertFalse(self.session.start("UV", 200, authorized=True))
        self.session.handle("PULSE_START,200")
        self.assertTrue(self.session.outputs["PULSE"])
        self.assertFalse(self.session.outputs["UV"])
        self.assertFalse(self.session.start("PULSE", 200))
        self.session.handle("PULSE_END")
        self.assertEqual(self.sent[-1], "STATUS")
        self.session.handle("RELAY OFF")
        self.assertFalse(self.session.ready)
        self.session.handle("UV OFF")
        self.assertTrue(self.session.ready)

    def test_uv_confirmation_and_states(self):
        self.sync()
        with self.assertRaises(ValueError):
            self.session.start("UV", 1000)
        self.assertTrue(self.session.start("UV", 1000, authorized=True))
        self.session.handle("UV_START,1000")
        self.assertEqual(self.session.outputs, {"UV": True, "PULSE": False})
        self.assertFalse(self.session.start("PULSE", 200))
        self.session.handle("UV_END")
        self.session.handle("RELAY OFF")
        self.session.handle("UV OFF")
        self.assertTrue(self.session.ready)
        with self.assertRaises(ValueError):
            self.session.start("UV", 1000)

    def test_unloaded_pulse_needs_no_checkbox(self):
        self.sync()
        self.assertTrue(self.session.start("PULSE", 3000))
        self.assertEqual(self.sent[-1], "PULSE 3000")

    def test_duration_boundaries(self):
        for channel, maximum in [("PULSE", 3000), ("UV", 1000)]:
            self.assertEqual(duration_ms(channel, 50), 50)
            self.assertEqual(duration_ms(channel, maximum), maximum)
            for invalid in [49, maximum + 1, "", "20.5", "1e3", "-50", "50 100", "５０", "99999999999999999"]:
                with self.subTest(channel=channel, invalid=invalid):
                    with self.assertRaises(ValueError):
                        duration_ms(channel, invalid)

    def test_stop_preempts_old_replies(self):
        self.sync()
        self.session.start("UV", 500, authorized=True)
        self.session.stop()
        self.session.handle("UV_START,500")
        self.session.handle("UV_END")
        self.session.handle("RELAY OFF")
        self.session.handle("UV OFF")
        self.assertFalse(self.session.ready)
        self.session.handle("STOPPED")
        self.assertTrue(self.session.ready)
        self.assertEqual(self.session.outputs, {"PULSE": False, "UV": False})

    def test_start_timeout_requests_stop_and_requires_recovery(self):
        self.sync()
        self.session.start("PULSE", 200)
        self.clock.advance(REPLY_TIMEOUT + .01)
        self.session.tick()
        self.assertEqual(self.sent[-1], "STOP")
        self.session.handle("STOPPED")
        self.assertFalse(self.session.ready)
        self.assertTrue(self.session.can_check)
        self.session.check_status()
        self.session.handle("RELAY OFF")
        self.session.handle("UV OFF")
        self.assertTrue(self.session.ready)
        self.assertEqual(self.sent.count("PULSE 200"), 1)

    def test_end_timeout_never_claims_off(self):
        self.sync()
        self.session.start("PULSE", 3000, authorized=True)
        self.session.handle("PULSE_START,3000")
        self.clock.advance(3.0)
        self.session.tick()
        self.assertEqual(self.session.phase, "running")
        self.clock.advance(REPLY_TIMEOUT + 0.01)
        self.session.tick()
        self.assertEqual(self.sent[-1], "STOP")
        self.clock.advance(REPLY_TIMEOUT + .01)
        self.session.tick()
        self.assertEqual(self.session.phase, "fault")
        self.assertFalse(self.session.can_check)
        self.assertTrue(all(v is None for v in self.session.outputs.values()))
        self.session.handle("STOPPED")  # delayed response isn't fresh recovery
        self.assertFalse(self.session.ready)
        self.session.stop()
        self.session.handle("STOPPED")
        self.assertTrue(self.session.ready)

    def test_firmware_busy_is_error_not_off(self):
        self.sync()
        self.session.start("PULSE", 200)
        self.session.handle("ERR: busy")
        self.assertEqual(self.sent[-1], "STOP")
        self.session.handle("STOPPED")
        self.assertEqual(self.session.phase, "fault")

    def test_mismatched_start_and_end_fail_closed(self):
        self.sync()
        self.session.start("PULSE", 200)
        self.session.handle("UV_START,200")
        self.assertEqual(self.sent[-1], "STOP")
        self.session.handle("STOPPED")
        self.session.check_status()
        self.session.handle("RELAY OFF")
        self.session.handle("UV OFF")
        self.session.start("UV", 100, authorized=True)
        self.session.handle("UV_START,100")
        self.session.handle("PULSE_END")
        self.assertEqual(self.sent[-1], "STOP")

    def test_unsolicited_active_report_at_connect(self):
        self.clock.advance(BOOT_WAIT)
        self.session.tick()
        self.session.handle("RELAY OFF")
        self.session.handle("UV ON")
        self.assertEqual(self.sent[-1], "STOP")
        self.assertFalse(self.session.ready)

    def test_idle_is_silent_and_stays_ready(self):
        self.sync()
        for _ in range(1500):
            self.clock.advance(.04)
            self.session.tick()
            self.assertTrue(self.session.ready)
        self.assertEqual(self.sent, ["STATUS"])
        self.assertTrue(self.session.start("PULSE", 100))

    def test_initial_query_lost_has_one_bounded_retry(self):
        self.clock.advance(BOOT_WAIT)
        self.session.tick()
        self.session.handle("READY: Atom")
        self.clock.advance(REPLY_TIMEOUT)
        self.session.tick()
        self.assertEqual(self.sent, ["STATUS", "STATUS"])
        self.clock.advance(REPLY_TIMEOUT)
        self.session.tick()
        self.assertEqual(self.sent, ["STATUS", "STATUS", "STOP"])
        self.assertFalse(self.session.ready)

    def test_banner_before_first_query_is_normal(self):
        self.session.handle("READY: Atom")
        self.sync()
        self.assertEqual(self.sent, ["STATUS"])

    def test_restart_during_pulse_stops_without_retry(self):
        self.sync()
        self.session.start("PULSE", 100)
        self.session.handle("PULSE_START,100")
        self.session.handle("READY: Atom")
        self.assertEqual(self.sent, ["STATUS", "PULSE 100", "STOP"])
        self.assertFalse(self.session.ready)

    def test_manual_check_timeout(self):
        self.sync()
        self.session.check_status()
        self.clock.advance(REPLY_TIMEOUT + .01)
        self.session.tick()
        self.assertEqual(self.sent, ["STATUS", "STATUS", "STOP"])

    def test_atom_reset_after_initial_sync(self):
        self.sync()
        self.session.handle("READY: GPIO2 valve + GPIO6 scope; GPIO7 UV; PULSE / UV / STATUS / STOP")
        self.assertEqual(self.sent[-1], "STOP")
        self.assertFalse(self.session.ready)

    def test_disconnect_and_reconnect_need_new_status(self):
        self.sync()
        self.session.start("UV", 100, authorized=True)
        self.session.handle("UV_START,100")
        self.session.disconnected()
        self.assertTrue(all(v is None for v in self.session.outputs.values()))
        self.assertFalse(self.session.start("PULSE", 200))
        self.session.opened()
        self.sync()


class FakeSerial:
    port = "COM6"

    def __init__(self):
        self.incoming = bytearray()
        self.writes = []
        self.closed = False
        self.bad_write = False
        self.lost = False

    @property
    def in_waiting(self):
        if self.lost:
            raise OSError("unplugged")
        return len(self.incoming)

    def read(self, n):
        data = bytes(self.incoming[:n])
        del self.incoming[:n]
        return data

    def write(self, payload):
        self.writes.append(payload)
        return len(payload) - 1 if self.bad_write else len(payload)

    def close(self):
        self.closed = True


class TransportTests(unittest.TestCase):
    def setUp(self):
        self.app = App.__new__(App)
        self.clock = Clock()
        self.serial = FakeSerial()
        self.app.ser = self.serial
        self.app.rx = bytearray()
        self.app.pending_disconnect = False
        self.app.pending_close = False
        self.app.note = lambda _msg: None
        self.app.render = lambda: None
        self.app.root = type("Root", (), {"after": lambda *_: None})()
        self.app.session = RelaySession(self.app.write, self.app.note, self.clock)
        self.app.session.opened()
        self.clock.advance(BOOT_WAIT)
        self.app.poll()

    def deliver(self, payload):
        self.serial.incoming.extend(payload)
        self.app.poll()

    def test_com6_startup_and_two_pulses(self):
        # Observed order on COM6: banner arrives ~45 ms after STATUS.
        self.clock.advance(.045)
        self.deliver(b"READY: GPIO2 valve + GPIO6 scope; GPIO7 UV; PULSE / UV / STATUS / STOP\r\n"
                     b"RELAY OFF\r\nUV OFF\r\n")
        self.assertTrue(self.app.session.ready)
        self.assertEqual(self.serial.writes, [b"STATUS\n"])
        for channel, ms, idle, start, end in [
                ("PULSE", 100, 24.296, .041, .094), ("UV", 200, 21.445, .022, .188)]:
            self.clock.advance(idle)
            self.app.poll()
            self.assertTrue(self.app.session.start(channel, ms, authorized=channel == "UV"))
            self.clock.advance(start)
            self.deliver(f"{channel}_START,{ms}\n".encode())
            self.clock.advance(end)
            self.deliver(f"{channel}_END\n".encode())
            self.clock.advance(.047)
            self.deliver(b"RELAY OFF\nUV OFF\n")
            self.assertTrue(self.app.session.ready)
        self.assertEqual(self.serial.writes, [b"STATUS\n", b"PULSE 100\n", b"STATUS\n",
                                              b"UV 200\n", b"STATUS\n"])

    def test_fragmented_crlf_and_multiple_lines(self):
        self.deliver(b"RELAY O")
        self.assertFalse(self.app.session.ready)
        self.deliver(b"FF\r\nUV OFF\r\n")
        self.assertTrue(self.app.session.ready)
        self.app.session.start("UV", 100, authorized=True)
        self.deliver(b"UV_START,100\r\nUV_END\n")
        self.assertEqual(self.serial.writes[-1], b"STATUS\n")
        self.deliver(b"RELAY OFF\nUV OFF\n")
        self.assertTrue(self.app.session.ready)

    def test_unplug_disables_and_marks_unknown(self):
        self.deliver(b"RELAY OFF\nUV OFF\n")
        self.serial.lost = True
        self.app.poll()
        self.assertIsNone(self.app.ser)
        self.assertTrue(self.serial.closed)
        self.assertFalse(self.app.session.ready)
        self.assertTrue(all(v is None for v in self.app.session.outputs.values()))

    def test_short_write_is_not_success(self):
        self.serial.bad_write = True
        with self.assertRaises(OSError):
            self.app.write("UV 1000")
        self.app.fail(OSError("short write"))
        self.assertEqual(self.serial.writes[-1], b"!\nSTOP\n")
        self.assertFalse(self.app.session.ready)

    def test_disconnect_waits_for_stop_ack(self):
        self.deliver(b"RELAY OFF\nUV OFF\n")
        self.app.disconnect()
        self.assertIsNotNone(self.app.ser)
        self.assertEqual(self.serial.writes[-1], b"STOP\n")
        self.deliver(b"STOPPED\n")
        self.assertIsNone(self.app.ser)
        self.assertIn("acknowledged", self.app.session.message)

    def test_disconnect_timeout_does_not_claim_ack(self):
        self.app.disconnect()
        self.clock.advance(REPLY_TIMEOUT + .01)
        self.app.poll()
        self.assertIsNone(self.app.ser)
        self.assertIn("not confirmed", self.app.session.message)


class Value:
    def __init__(self, value=None):
        self.value = value

    def get(self):
        return self.value

    def set(self, value):
        self.value = value


class Widget:
    def __init__(self):
        self.options = {}

    def configure(self, **kwargs):
        self.options.update(kwargs)


    def instate(self, states):
        return self.options.get("state") in states

    def winfo_width(self):
        return 200

    def winfo_height(self):
        return 40


class ControlInterlockTests(unittest.TestCase):
    """Exercise real render logic with stand-ins for Tk widgets, no display."""
    def setUp(self):
        self.app = App.__new__(App)
        self.clock = Clock()
        self.app.ser = FakeSerial()
        self.sent = []
        self.app.session = RelaySession(self.sent.append, lambda _msg: None, self.clock)
        self.app.session.opened()
        self.app.pending_disconnect = False
        self.app.connection = Value()
        self.app.status = Value()
        self.app.ms = {"PULSE": Value(200), "UV": Value(100)}
        self.app.uv_press = None
        self.app.uv_hint_timer = None
        self.app.root = SimpleNamespace(after=lambda *_: "hint", after_cancel=lambda *_: None)
        self.event = SimpleNamespace(x=50, y=20)
        for name in ("indicators", "range_labels", "activation"):
            setattr(self.app, name, {key: Widget() for key in self.app.ms})
        self.app.duration_widgets = {key: [Widget()] for key in self.app.ms}
        for name in ("conn", "combo", "refresh_btn", "stop_btn", "status_btn"):
            setattr(self.app, name, Widget())
        self.clock.advance(BOOT_WAIT)
        self.app.session.tick()
        self.app.session.handle("RELAY OFF")
        self.app.session.handle("UV OFF")

    def enabled(self, channel):
        self.app.render()
        return self.app.activation[channel].options["state"] == "normal"

    def test_deliberate_release_sends_one_uv_pulse(self):
        self.assertTrue(self.enabled("PULSE"))
        self.assertTrue(self.enabled("UV"))
        self.app.press_uv(self.event)
        self.clock.advance(UV_HOLD_SECONDS)
        self.app.uv_hint()
        self.assertEqual(self.sent, ["STATUS"])
        self.app.release_uv(self.event)
        self.app.release_uv(self.event)
        self.assertEqual(self.sent, ["STATUS", "UV 100"])
        self.assertFalse(self.enabled("PULSE"))
        self.assertFalse(self.enabled("UV"))
        self.app.session.handle("UV_START,100")
        self.app.session.handle("UV_END")
        self.app.session.handle("RELAY OFF")
        self.app.session.handle("UV OFF")
        self.assertTrue(self.enabled("PULSE"))
        self.assertTrue(self.enabled("UV"))

    def test_uv_quick_click_and_release_outside_cancel(self):
        self.app.render()
        self.app.press_uv(self.event)
        self.clock.advance(.1)
        self.app.release_uv(self.event)
        self.app.press_uv(self.event)
        self.clock.advance(1)
        self.app.release_uv(SimpleNamespace(x=-1, y=0))
        self.assertEqual(self.sent, ["STATUS"])

    def test_uv_leave_focus_change_and_edits_cancel(self):
        self.app.render()
        for cancel in (self.app.cancel_uv, self.app.duration_changed,
                       lambda: self.app.on_focus_out(SimpleNamespace(widget=self.app.root))):
            self.app.press_uv(self.event)
            self.clock.advance(1)
            cancel()
            self.app.release_uv(self.event)
        self.assertEqual(self.sent, ["STATUS"])

    def test_stop_cancels_pending_uv_gesture(self):
        self.app.render()
        self.app.press_uv(self.event)
        self.app.stop()
        self.app.session.handle("STOPPED")
        self.clock.advance(1)
        self.app.render()
        self.app.release_uv(self.event)
        self.assertEqual(self.sent, ["STATUS", "STOP"])

    def test_one_click_solenoid_and_duration_validation(self):
        self.app.ms["PULSE"].set(3000)
        self.assertTrue(self.enabled("PULSE"))
        self.app.ms["UV"].set(1001)
        self.assertFalse(self.enabled("UV"))
        self.app.ms["PULSE"].set(49)
        self.assertFalse(self.enabled("PULSE"))
        self.app.ms["PULSE"].set(100)
        self.app.activate("PULSE")
        self.assertEqual(self.sent, ["STATUS", "PULSE 100"])


if __name__ == "__main__":
    unittest.main()
