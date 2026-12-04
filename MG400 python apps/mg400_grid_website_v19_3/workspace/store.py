import json, math, threading
from pathlib import Path
BASE = Path(__file__).resolve().parents[1]
CONFIG = BASE/'config.json'
CELLS = BASE/'data/cells.json'
SEQUENCES = BASE/'data/sequences.json'
lock = threading.RLock()

def load(path, default):
    if not path.exists(): return default
    return json.loads(path.read_text(encoding='utf-8'))

def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix('.tmp')
    temp.write_text(json.dumps(value, indent=2, allow_nan=False)+'\n', encoding='utf-8')
    temp.replace(path)

config = load(CONFIG, {})
config.setdefault('feedback_port',30004)
config.setdefault('press_speed_factor',20)
config.setdefault('jog_speed_factor',10)
# Preserve ordinary vertical speeds from v1.9.3 unless operator sets a lower cap.
config.setdefault('pickup_speed_factor',100)
config.setdefault('placement_speed_factor',100)
config.setdefault('rotation_tolerance_deg',2)
config.setdefault('stop_command','ResetRobot()')
config.setdefault('grid_calibration',None)
cells = load(CELLS,{})
sequences = load(SEQUENCES,{})

def number(value, name='value'):
    if isinstance(value,bool): raise ValueError(f'{name} must be a number')
    n = float(value)
    if not math.isfinite(n): raise ValueError(f'{name} must be finite')
    return n

def update_config(changes):
    with lock:
        new = dict(config)
        for k,v in changes.items():
            if k in ('robot_ip','camera_stream_url'):
                new[k] = str(v).strip()
                if k=='robot_ip' and not new[k]: raise ValueError('Robot IP is required')
            elif k in ('dashboard_port','motion_port','feedback_port','usb_camera_index','usb_camera_width','usb_camera_height','usb_camera_fps','speed_factor','press_speed_factor','pickup_speed_factor','placement_speed_factor','jog_speed_factor','safe_z','grid_pitch','grid_x_row1','grid_y_colA','assembly_z_glass','assembly_z_atom_glass','assembly_z_full_pick','assembly_z_full_place','assembly_r','pose_tolerance_mm','rotation_tolerance_deg','move_timeout_seconds','blow_seconds','pick_settle_seconds','place_settle_seconds'):
                n=number(v,k)
                if k.endswith('_port') and not (1<=n<=65535 and n.is_integer()): raise ValueError(k+' invalid')
                if k.endswith('speed_factor') and not 1<=n<=100: raise ValueError(k+' must be 1–100')
                if k in ('grid_pitch','pose_tolerance_mm','rotation_tolerance_deg','move_timeout_seconds','usb_camera_width','usb_camera_height','usb_camera_fps') and n<=0: raise ValueError(k+' must be positive')
                if k in ('blow_seconds','pick_settle_seconds','place_settle_seconds','usb_camera_index') and n<0: raise ValueError(k+' cannot be negative')
                if k.startswith('usb_camera_') and not n.is_integer(): raise ValueError(k+' must be an integer')
                new[k]=n
            elif k=='stop_command' and v in ('ResetRobot()','Stop()'): new[k]=v
        if len({new['dashboard_port'],new['motion_port'],new['feedback_port']})!=3: raise ValueError('Robot ports must be different')
        save(CONFIG,new); config.update(new)
        return dict(config)
