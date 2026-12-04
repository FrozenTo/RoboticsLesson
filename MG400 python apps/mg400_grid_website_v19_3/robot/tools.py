import time
from .tasks import tasks
from .feedback import feedback
from workspace.store import config

def output(channel,on):
    tasks.send('dashboard',f'DOExecute({int(channel)},{int(on)})'); sent=time.monotonic()
    while time.monotonic()-sent<2:
        tasks.check(); s=feedback.snapshot()
        if not s['online']: raise RuntimeError('Lost feedback while changing output')
        if s['stamp']>sent and bool(s['outputs'] & (1<<(int(channel)-1)))==bool(on): return
        tasks.pause(.05)
    raise RuntimeError('Digital output change not confirmed by feedback')

def suction(on):
    output(config['suction_do'],on); tasks.update(holding='Expected part (not verified)' if on else 'Released (not verified)')

def blow():
    output(config['blow_do'],True)
    tasks.pause(config['blow_seconds'])
    output(config['blow_do'],False)
