import time,math
from .feedback import feedback,idle
from .tasks import tasks,Busy
from . import connection
from workspace import store
from workspace.store import config

def pose():
    s=feedback.snapshot()
    if not s['online']: raise RuntimeError('Robot feedback unavailable')
    return s['pose']

def angle_delta(a,b): return abs((a-b+180)%360-180)

def effective_speed(rate=None):
    ceiling=round(config['speed_factor'])
    return ceiling if rate is None else min(ceiling,round(rate))

def speed(value=None):
    rate=effective_speed(value)
    reply=tasks.send('dashboard',f"SpeedFactor({rate})")
    tasks.update(applied_speed=rate,speed_reply=reply)
    return rate

def apply_requested_speed(value):
    value=store.number(value,'speed')
    if not value.is_integer() or not 1<=value<=100: raise ValueError('Speed must be an integer from 1 to 100')
    with store.lock,tasks.lock:
        if tasks.state['busy'] or tasks.state['stopping'] or tasks.state['speed_applying'] or tasks.state['recovery'] or not idle(feedback.snapshot()):
            raise Busy('Speed can apply when the robot is ready')
        tasks.state['speed_applying']=True
    try:
        # Reserve the command without holding the task lock during network I/O.
        # STOP can latch cancellation immediately while this reply is outstanding.
        with tasks.command_lock:
            with tasks.lock:
                if tasks.state['recovery'] or tasks.state['stopping'] or not idle(feedback.snapshot()): raise Busy('Robot readiness changed')
            cmd=f'SpeedFactor({int(value)})'
            tasks.update(last_command=cmd)
            reply=connection.dashboard(cmd)
        tasks.update(applied_speed=int(value),speed_reply=reply)
        return store.update_config({'speed_factor':value})
    finally: tasks.update(speed_applying=False)

def move_timeout(rate):
    # The saved timeout is the baseline at 100%, not a fixed limit at 1%.
    return min(max(config['move_timeout_seconds'],1800),config['move_timeout_seconds']*100/rate)

def move(target,linear=True,rate=None,xyz_tol=None,r_tol=None):
    tasks.check(); target=list(target); initial=feedback.snapshot()
    if not idle(initial): raise RuntimeError('Robot must report enabled / idle before movement')
    xyz_tol=config['pose_tolerance_mm'] if xyz_tol is None else xyz_tol
    r_tol=config['rotation_tolerance_deg'] if r_tol is None else r_tol
    commanded=effective_speed(rate)
    diagnostic=dict(start_pose=initial['pose'],start_joints=initial.get('joints'),target=target,speed=commanded,command=None)
    tasks.update(target=target,movement=None,diagnostic=diagnostic)
    try:
        speed(rate)
        cmd=('MovL' if linear else 'MovJ')+'('+','.join(f'{v:.3f}' for v in target)+')'
        diagnostic=dict(diagnostic,command=cmd,speed_reply=tasks.snapshot().get('speed_reply'))
        tasks.update(diagnostic=diagnostic)
        if not idle(feedback.snapshot()): raise RuntimeError('Robot readiness changed before movement')
        reply=tasks.send('motion',cmd); sent=time.monotonic(); deadline=sent+move_timeout(commanded); stable=None; last_stamp=0
        diagnostic=dict(diagnostic,command_reply=reply); tasks.update(diagnostic=diagnostic)
        last_progress=sent; best_distance=math.dist(initial['pose'][:3],target[:3]); best_rotation=angle_delta(initial['pose'][3],target[3])
        # Watch for genuinely stationary motion, not slow arrival. Allow more time at low speed.
        stall_window=max(8,min(45,12*math.sqrt(100/commanded)))
        while time.monotonic()<deadline:
            tasks.check(); s=feedback.snapshot()
            if not s['online']: raise RuntimeError('Lost feedback during movement')
            if s['mode'] not in (5,7): raise RuntimeError('Robot entered '+s['mode_label'])
            if s['stamp']>sent and s['stamp']!=last_stamp:
                if last_stamp and s['stamp']-last_stamp>.75: stable=None
                last_stamp=s['stamp']; p=s['pose']; now=time.monotonic()
                distance=math.dist(p[:3],target[:3]); rotation=angle_delta(p[3],target[3])
                if best_distance-distance>=.08 or best_rotation-rotation>=.08:
                    last_progress=now; best_distance=min(best_distance,distance); best_rotation=min(best_rotation,rotation)
                arrived=all(abs(p[i]-target[i])<=xyz_tol for i in range(3)) and rotation<=r_tol
                tasks.update(movement=dict(elapsed=round(now-sent,1),distance_mm=round(distance,2),rotation_deg=round(rotation,2),speed=commanded,timeout=round(deadline-sent,1),mode=s['mode']))
                if arrived and idle(s):
                    if stable is None: stable=s['stamp']
                    if s['stamp']-stable>=.2: tasks.update(target=None); return
                else: stable=None
                if now-last_progress>stall_window and not (arrived and idle(s)):
                    raise TimeoutError(f'No measurable movement for {stall_window:.0f}s; target {target}')
            tasks.pause(.05)
        raise TimeoutError(f'Movement completion not verified: {target}')
    except Exception:
        s=feedback.snapshot()
        tasks.update(diagnostic=dict(diagnostic,final_pose=s.get('pose'),final_joints=s.get('joints'),final_mode=s.get('mode'),feedback_error=s.get('error')))
        raise

def above(t):
    p=pose(); z=config['safe_z']; r=p[3] if t['r'] is None else t['r']
    if p[2]<z: move([p[0],p[1],z,p[3]])
    # Use linear travel at or above safe Z; this avoids joint-interpolated Z dips.
    move([*t['xy'],max(z,p[2]),r],linear=True)
    if p[2]>z+.3: move([*t['xy'],z,r])

def lower(t,kind='place'):
    p=pose(); rate=config['pickup_speed_factor' if kind=='pick' else 'placement_speed_factor']
    if kind=='place' and t['press']: rate=min(rate,config['press_speed_factor'])
    move([*t['xy'],t['z'],p[3]],rate=rate)

def lift():
    p=pose(); move([p[0],p[1],config['safe_z'],p[3]])

def jog(axis,delta):
    p=pose(); p[axis]+=delta
    # Small jogs must not count as complete simply because the start is within the normal tolerance.
    tolerance=min(abs(delta)*.4,config['pose_tolerance_mm'] if axis<3 else config['rotation_tolerance_deg'])
    move(p,rate=config['jog_speed_factor'],xyz_tol=tolerance if axis<3 else None,r_tol=tolerance if axis==3 else None)
