"""Host-side protocol tests. No serial port or connected hardware required."""
import unittest
from solenoid_control import App, RelaySession, duration_ms, REPLY_TIMEOUT, STATUS_INTERVAL, BOOT_WAIT, ARM_WINDOW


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
        epoch = self.session.authorization_epoch
        self.assertTrue(self.session.start("UV", 1000, authorized=True))
        self.assertGreater(self.session.authorization_epoch, epoch)
        self.session.handle("UV_START,1000")
        self.assertEqual(self.session.outputs, {"UV": True, "PULSE": False})
        self.assertFalse(self.session.start("PULSE", 200))
        self.session.handle("UV_END")
        self.session.handle("RELAY OFF")
        self.session.handle("UV OFF")
        self.assertTrue(self.session.ready)
        with self.assertRaises(ValueError):
            self.session.start("UV", 1000)

    def test_extended_unloaded_test_requires_confirmation(self):
        self.sync()
        with self.assertRaises(ValueError):
            self.session.start("PULSE", 3000)
        self.assertTrue(self.session.start("PULSE", 3000, authorized=True))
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

    def test_idle_heartbeat_detects_silent_connection(self):
        self.sync()
        self.clock.advance(STATUS_INTERVAL)
        self.session.tick()
        self.assertEqual(self.sent[-1], "STATUS")
        self.assertFalse(self.session.ready)
        self.clock.advance(REPLY_TIMEOUT + .01)
        self.session.tick()
        self.assertEqual(self.sent[-1], "STOP")

    def test_atom_reset_invalidates_authorization(self):
        self.sync()
        epoch = self.session.authorization_epoch
        self.session.handle("READY: GPIO2 valve + GPIO6 scope; GPIO7 UV; PULSE / UV / STATUS / STOP")
        self.assertEqual(self.sent[-1], "STOP")
        self.assertGreater(self.session.authorization_epoch, epoch)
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


class ControlInterlockTests(unittest.TestCase):
    """Exercise real render logic with stand-ins for Tk widgets, no display."""
    def setUp(self):
        self.app = App.__new__(App)
        self.clock = Clock()
        self.app.ser = FakeSerial()
        self.app.session = RelaySession(lambda _cmd: None, lambda _msg: None, self.clock)
        self.app.session.opened()
        self.app.last_epoch = self.app.session.authorization_epoch
        self.app.pending_disconnect = False
        self.app.connection = Value()
        self.app.status = Value()
        self.app.ms = {"PULSE": Value(200), "UV": Value(100)}
        self.app.arm = {key: Value(False) for key in self.app.ms}
        self.app.arm_until = dict.fromkeys(self.app.ms)
        for name in ("indicators", "range_labels", "arm_buttons", "activation"):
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

    def test_uv_arm_is_single_use_and_buttons_interlock(self):
        self.assertTrue(self.enabled("PULSE"))
        self.assertFalse(self.enabled("UV"))
        self.app.arm["UV"].set(True)
        self.app.arm_changed("UV")
        self.assertTrue(self.enabled("UV"))
        self.app.session.start("UV", 100, authorized=True)
        self.assertFalse(self.enabled("PULSE"))
        self.assertFalse(self.enabled("UV"))
        self.assertFalse(self.app.arm["UV"].get())
        self.app.session.handle("UV_START,100")
        self.app.session.handle("UV_END")
        self.app.session.handle("RELAY OFF")
        self.app.session.handle("UV OFF")
        self.assertTrue(self.enabled("PULSE"))
        self.assertFalse(self.enabled("UV"))

    def test_invalid_duration_and_changed_duration_disarm(self):
        self.app.ms["PULSE"].set(3000)
        self.assertFalse(self.enabled("PULSE"))
        self.app.arm["PULSE"].set(True)
        self.app.arm_changed("PULSE")
        self.assertTrue(self.enabled("PULSE"))
        self.app.ms["PULSE"].set(2000)
        self.app.duration_changed("PULSE")
        self.assertFalse(self.enabled("PULSE"))
        self.app.ms["UV"].set(1001)
        self.app.arm["UV"].set(True)
        self.app.arm_changed("UV")
        self.assertFalse(self.enabled("UV"))


    def test_arm_expires(self):
        self.app.arm["UV"].set(True)
        self.app.arm_changed("UV")
        self.assertTrue(self.enabled("UV"))
        self.clock.advance(ARM_WINDOW)
        self.assertFalse(self.enabled("UV"))
        self.assertFalse(self.app.arm["UV"].get())


if __name__ == "__main__":
    unittest.main()
