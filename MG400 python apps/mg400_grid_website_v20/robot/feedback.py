"""MG400 4-axis feedback packet, per Dobot-Arm/TCP-IP-4Axis-Python/dobot_api.py."""
import socket,struct,threading,time,math
from collections import deque
from workspace.store import config
MODES={1:'Initializing',2:'Brake open',3:'Unknown',4:'Disabled',5:'Enabled / idle',6:'Backdrive',7:'Moving',8:'Recording',9:'Fault',10:'Paused',11:'Jogging'}

def decode(packet):
    if len(packet)!=1440 or struct.unpack_from('<H',packet)[0]!=1440 or struct.unpack_from('<Q',packet,48)[0]!=0x123456789abcdef: raise ValueError('Unexpected MG400 feedback frame')
    mode=struct.unpack_from('<Q',packet,24)[0]
    joints=list(struct.unpack_from('<4d',packet,432)); pose=list(struct.unpack_from('<4d',packet,624)); velocity=list(struct.unpack_from('<4d',packet,480))
    if not all(math.isfinite(x) for x in joints+pose+velocity): raise ValueError('Invalid feedback values')
    # MG400 documents robot_mode and actual joint velocity; the CR status
    # bytes are not authoritative for this controller. Keep them for diagnosis.
    raw_flags=dict(queue=packet[1014],enable=packet[1026],running=packet[1028],error=packet[1029])
    return dict(mode=mode,mode_label=MODES.get(mode,f'Mode {mode}'),pose=pose,joints=joints,joint_velocity=velocity,outputs=struct.unpack_from('<Q',packet,16)[0],queued=None,enabled=mode in (5,6,7,8,10,11),running=mode in (7,11),fault=mode==9,raw_cr_flags=raw_flags)

# QDActual is retained for diagnosis. Some MG400 feedback reports nonzero
# velocity even when mode 5 and observed position are stationary.
STILL_SECONDS=.25
MAX_FRAME_GAP=.35
XYZ_DRIFT_MM=.12
ANGLE_DRIFT_DEG=.15

def angular_delta(a,b):
    return abs((a-b+180)%360-180)

class Standstill:
    """Verify a short window of fresh measured positions, not velocity fields."""
    def __init__(self): self.samples=deque()
    def update(self,s):
        q=self.samples; stamp=s['stamp']; mode=s['mode']
        if mode not in (4,5,9): q.clear(); return False
        if q and (stamp<=q[-1]['stamp'] or stamp-q[-1]['stamp']>MAX_FRAME_GAP or mode!=q[-1]['mode'] or s.get('address')!=q[-1].get('address')): q.clear()
        q.append(s)
        while len(q)>1 and q[1]['stamp']<=stamp-STILL_SECONDS: q.popleft()
        if stamp-q[0]['stamp']<STILL_SECONDS: return False
        base=q[0]
        # Bound the entire window, not only consecutive samples (slow drift).
        for v in q:
            if any(abs(v['pose'][i]-base['pose'][i])>XYZ_DRIFT_MM for i in range(3)): return False
            if angular_delta(v['pose'][3],base['pose'][3])>ANGLE_DRIFT_DEG: return False
            if any(angular_delta(a,b)>ANGLE_DRIFT_DEG for a,b in zip(v['joints'],base['joints'])): return False
        return True

def stationary(s):
    return s.get('online') is True and s.get('position_stable') is True

def idle(s):
    # Mode 5 is the controller's enabled/idle state. Position stability is
    # diagnostic only; noisy joint estimates must not lock out commands.
    return s.get('online') is True and s.get('mode')==5

def can_recover(s):
    return s.get('online') is True and s.get('mode') in (4,5,9)


class Feedback:
    def __init__(self):
        self.lock=threading.Lock(); self.data=None; self.error='Connecting'; self.started=False
    def start(self):
        if not self.started:
            self.started=True; threading.Thread(target=self.loop,daemon=True,name='robot-feedback').start()
    def loop(self):
        while True:
            address=(config['robot_ip'],int(config['feedback_port']))
            try:
                with socket.create_connection(address,timeout=2) as s:
                    s.settimeout(1); buf=b''; still=Standstill()
                    while address==(config['robot_ip'],int(config['feedback_port'])):
                        chunk=s.recv(8192)
                        if not chunk: raise ConnectionError('Feedback connection closed')
                        buf+=chunk
                        while len(buf)>=1440:
                            data=decode(buf[:1440]); buf=buf[1440:]; data['stamp']=time.monotonic(); data['address']=address
                            data['position_stable']=still.update(data)
                            with self.lock: self.data=data; self.error=''
            except Exception as e:
                with self.lock: self.data=None; self.error=str(e)
            time.sleep(.5)
    def snapshot(self):
        with self.lock:
            data=self.data
            if data and time.monotonic()-data['stamp']<1 and data['address']==(config['robot_ip'],int(config['feedback_port'])): return dict(data,online=True,error='')
            return dict(online=False,pose=None,joints=None,enabled=False,mode_label='Offline',error=self.error or 'Feedback stale')
feedback=Feedback()
