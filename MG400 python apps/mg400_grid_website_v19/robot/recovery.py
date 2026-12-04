"""Explicit enable/recovery with fresh MG400 mode and position verification."""
import time
from .feedback import feedback,idle,can_recover
from .tasks import tasks
from . import motion

def enable():
    if not can_recover(feedback.snapshot()):
        raise RuntimeError('Robot no longer stationary / recoverable')
    tasks.step(1)
    tasks.send('dashboard','ClearError()')
    tasks.pause(1.5)
    tasks.step(2)
    s=feedback.snapshot()
    if not can_recover(s):
        raise RuntimeError('Robot not ready after ClearError')
    # Already enabled is valid: no redundant EnableRobot command needed.
    if s['mode']!=5:
        tasks.send('dashboard','EnableRobot()')
    motion.speed()
    sent=time.monotonic(); deadline=sent+10; stable=None; last_stamp=sent
    while time.monotonic()<deadline:
        tasks.check(); s=feedback.snapshot()
        if s.get('online') and s.get('stamp',0)>last_stamp:
            last_stamp=s['stamp']
            if idle(s):
                if stable is None: stable=last_stamp
                if last_stamp-stable>=.2: return
            else: stable=None
        elif not s.get('online'): stable=None
        tasks.pause(.05)
    s=feedback.snapshot()
    raise RuntimeError(f"Enable / idle not confirmed: mode={s.get('mode')}, position_stable={s.get('position_stable')}, reported_velocity={s.get('joint_velocity')}, raw flags={s.get('raw_cr_flags')}, feedback={s.get('error')}")
