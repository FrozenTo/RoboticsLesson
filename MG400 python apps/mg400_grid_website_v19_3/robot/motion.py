import time,math
from .feedback import feedback,idle
from .tasks import tasks
from workspace.store import config

def pose():
    s=feedback.snapshot()
    if not s['online']: raise RuntimeError('Robot feedback unavailable')
    return s['pose']

def angle_delta(a,b): return abs((a-b+180)%360-180)

def speed(value=None):
    tasks.send('dashboard',f"SpeedFactor({round(config['speed_factor'] if value is None else value)})")

def move(target,linear=True,rate=None,xyz_tol=None,r_tol=None):
    tasks.check(); target=list(target); tasks.update(target=target)
    if not idle(feedback.snapshot()): raise RuntimeError('Robot must report enabled / idle before movement')
    xyz_tol=config['pose_tolerance_mm'] if xyz_tol is None else xyz_tol
    r_tol=config['rotation_tolerance_deg'] if r_tol is None else r_tol
    speed(rate)
    cmd=('MovL' if linear else 'MovJ')+'('+','.join(f'{v:.3f}' for v in target)+')'
    if not idle(feedback.snapshot()): raise RuntimeError('Robot readiness changed before movement')
    tasks.send('motion',cmd); sent=time.monotonic(); deadline=sent+config['move_timeout_seconds']; stable=None; last_stamp=0
    while time.monotonic()<deadline:
        tasks.check(); s=feedback.snapshot()
        if not s['online']: raise RuntimeError('Lost feedback during movement')
        if s['mode'] not in (5,7): raise RuntimeError('Robot entered '+s['mode_label'])
        if s['stamp']>sent and s['stamp']!=last_stamp:
            if last_stamp and s['stamp']-last_stamp>.75: stable=None
            last_stamp=s['stamp']; p=s['pose']
            arrived=all(abs(p[i]-target[i])<=xyz_tol for i in range(3)) and angle_delta(p[3],target[3])<=r_tol
            if arrived and idle(s):
                if stable is None: stable=s['stamp']
                if s['stamp']-stable>=.2: tasks.update(target=None); return
            else: stable=None
        tasks.pause(.05)
    raise TimeoutError(f'Movement completion not verified: {target}')

def above(t):
    p=pose(); z=config['safe_z']; r=p[3] if t['r'] is None else t['r']
    if p[2]<z: move([p[0],p[1],z,p[3]])
    # Use linear travel at or above safe Z; this avoids joint-interpolated Z dips.
    move([*t['xy'],max(z,p[2]),r],linear=True)
    if p[2]>z+.3: move([*t['xy'],z,r])

def lower(t):
    p=pose(); move([*t['xy'],t['z'],p[3]],rate=config['press_speed_factor'] if t['press'] else None)

def lift():
    p=pose(); move([p[0],p[1],config['safe_z'],p[3]])

def jog(axis,delta):
    p=pose(); p[axis]+=delta
    # Small jogs must not count as complete simply because the start is within the normal tolerance.
    tolerance=min(abs(delta)*.4,config['pose_tolerance_mm'] if axis<3 else config['rotation_tolerance_deg'])
    move(p,rate=config['jog_speed_factor'],xyz_tol=tolerance if axis<3 else None,r_tol=tolerance if axis==3 else None)
