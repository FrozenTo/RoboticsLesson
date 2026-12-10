"""Holder templates and layout. Saved assignments determine available actions."""
import copy, math, uuid
from . import store
PATH=store.BASE/'data/holders.json'
TYPES=('glass','atom','battery')
CALIBRATION='calibration'
POCKETS=('TL','TR','BL','BR')
PRESETS={'glass':'assembly_z_glass','atom':'assembly_z_atom_glass','full_pick':'assembly_z_full_pick','full_place':'assembly_z_full_place'}

def defaults():
    out={}
    for kind in TYPES:
        d=20.875 if kind=='atom' else 21.
        pick,place={'glass':('glass','glass'),'atom':('atom','glass'),'battery':('full_pick','full_place')}[kind]
        out[kind]={'name':{'glass':'Glass holder','atom':'Atom holder','battery':'Battery holder'}[kind], 'verified':True,'press':kind=='battery','pick':{'preset':pick,'z':None},'place':{'preset':place,'z':None},'pockets':{p:{'pick':[x,y],'place':[x,y]} for p,(x,y) in zip(POCKETS,[(-d,d),(d,d),(-d,-d),(d,-d)])}}
    return {'revision':0,'legacy_enabled':True,'templates':out,'holders':[]}

data=store.load(PATH,defaults())
data.setdefault('legacy_enabled',True)

def snapshot():
    with store.lock:return copy.deepcopy(data)

def rotate(x,y,deg):
    # clockwise in the top-down grid (+column right, +row up)
    return {0:(x,y),90:(y,-x),180:(-x,-y),270:(-y,x)}[deg]

def footprint(h):
    from .grid import indices,LETTERS
    c,r=indices(h['anchor'])
    if h['type']==CALIBRATION:return [h['anchor']]
    if c>=9 or r>=4: raise ValueError('Holder must fit inside the 10 × 5 working grid; select lower-left anchor')
    return [f'{LETTERS[c+i]}{r+j+1}' for i,j in ((0,0),(1,0),(0,1),(1,1))]

def pocket_cell(h,p):
    from .grid import indices,LETTERS
    c,r=indices(h['anchor'])
    if h['type']==CALIBRATION:
        if p!='C':raise ValueError('Calibration holder has one center')
        return h['anchor']
    x,y=rotate(-1 if p.endswith('L') else 1,1 if p.startswith('T') else -1,h['rotation'])
    return f'{LETTERS[c+(x>0)]}{r+1+(y>0)}'

def lookup(name):
    for h in data['holders']:
        if name in footprint(h):
            return h,'C' if h['type']==CALIBRATION else next(p for p in POCKETS if pocket_cell(h,p)==name)
    return None

def height(t,kind):
    p=t[kind]['preset']
    if p=='none':return None
    if p=='custom':return t[kind]['z']
    return store.config.get(PRESETS[p])

def point(h,p,kind):
    from .grid import base_xy
    if h['type']==CALIBRATION:return [round(x,3) for x in base_xy(h['anchor'])]
    f=footprint(h); pts=[base_xy(n) for n in f]
    center=[sum(a[i] for a in pts)/4 for i in range(2)]
    u=[pts[1][i]-pts[0][i] for i in range(2)];v=[pts[2][i]-pts[0][i] for i in range(2)]
    u=[a/math.hypot(*u) for a in u];v=[a/math.hypot(*v) for a in v]
    if store.config.get('grid_calibration_mode')=='tiles' and store.config.get('tile_calibration'):
        from .tile_calibration import rigid_basis
        center,u,v=rigid_basis(pts)
    t=data['templates'][h['type']];x,y=rotate(*t['pockets'][p][kind],h['rotation'])
    dx,dy=h.get('offset',[0,0]); correction=h.get('corrections',{}).get(p,{}).get(kind,[0,0]);cx,cy=rotate(*correction,h['rotation'])
    return [round(center[i]+(x+cx)*u[i]+(y+cy)*v[i]+[dx,dy][i],3) for i in range(2)]

def overlay(name,base):
    hit=lookup(name)
    if not hit:
        if data.get('legacy_enabled',True):return base
        return dict(base,label='',role='',pick_z=None,place_z=None,dx=0.,dy=0.,r=None,press=False,legacy_hidden=True,legacy_config=copy.deepcopy(base))
    h,p=hit
    if h['type']==CALIBRATION:
        xy=point(h,p,'pick')
        return dict(base,label='Calibration reference',role=CALIBRATION,pick_z=None,place_z=None,press=False,r=None,dx=0.,dy=0.,holder_id=h['id'],holder_type=CALIBRATION,holder_pocket='C',holder_rotation=0,holder_verified=True,pick_xy=xy,place_xy=xy,candidate_pick_z=None,candidate_place_z=None)
    t=data['templates'][h['type']]
    return dict(base, label=t['name']+' · '+p,role=h['type'],pick_z=height(t,'pick'),place_z=height(t,'place'),press=t['press'],r=None,dx=0.,dy=0.,holder_id=h['id'],holder_type=h['type'],holder_pocket=p,holder_rotation=h['rotation'],holder_verified=True,pick_xy=point(h,p,'pick'),place_xy=point(h,p,'place'),candidate_pick_z=height(t,'pick'),candidate_place_z=height(t,'place'),legacy_config=copy.deepcopy(base))

def finite_pair(value):
    if not isinstance(value,list) or len(value)!=2:raise ValueError('Expected two coordinates')
    return [store.number(x) for x in value]

def validate(candidate):
    from .grid import cell_base
    if not isinstance(candidate.get('legacy_enabled',True),bool):raise ValueError('Legacy mode must be true or false')
    candidate.setdefault('legacy_enabled',True)
    if set(candidate['templates'])!=set(TYPES):raise ValueError('Three holder templates required')
    for t in candidate['templates'].values():
        if not isinstance(t['press'],bool):raise ValueError('Invalid template flags')
        t['verified']=True # backward-compatible field, no operator gate
        for k in ('pick','place'):
            a=t[k];p=a['preset']
            if p not in (*PRESETS,'none','custom'):raise ValueError('Unknown height preset')
            z=height(t,k)
            if z is not None and store.number(z)>store.config['safe_z']:raise ValueError('Holder height is above safe Z')
            if p=='custom' and z is None:raise ValueError('Custom height required')
        if set(t['pockets'])!=set(POCKETS):raise ValueError('Four pockets required')
        for p in POCKETS:
            for k in ('pick','place'):
                x,y=finite_pair(t['pockets'][p][k]);
                if abs(x)>42 or abs(y)>42:raise ValueError('Pocket center outside holder footprint')
                t['pockets'][p][k]=[x,y]
    seen=set(); ids=set()
    for h in candidate['holders']:
        if h['type'] not in (*TYPES,CALIBRATION) or h['rotation'] not in (0,90,180,270):raise ValueError('Invalid holder type or rotation')
        if not h['id'] or h['id'] in ids:raise ValueError('Duplicate holder ID')
        ids.add(h['id']);f=footprint(h)
        if seen.intersection(f):raise ValueError('Holders cannot overlap')
        # A physical holder can span an unreachable square; that pocket remains blocked.
        seen.update(f);h['offset']=finite_pair(h.get('offset',[0,0]))
        if h['type']==CALIBRATION:
            if h['rotation']!=0 or any(h['offset']) or h.get('corrections'):raise ValueError('Calibration reference must stay centered with no corrections or rotation')
            continue
        if math.hypot(*h['offset'])>42: raise ValueError('Holder correction exceeds one grid unit; check anchor and calibration')
        for p,coords in h.get('corrections',{}).items():
            if p not in POCKETS or any(k not in ('pick','place') for k in coords):raise ValueError('Invalid pocket correction')
            for k,v in coords.items():
                coords[k]=finite_pair(v)
                if math.hypot(*coords[k])>42:raise ValueError('Pocket correction exceeds one grid unit; check holder calibration')
        for p in POCKETS:
            for k in ('pick','place'):
                v=candidate['templates'][h['type']]['pockets'][p][k];c=h.get('corrections',{}).get(p,{}).get(k,[0,0])
                if any(abs(v[i]+c[i])>42 for i in range(2)):raise ValueError('Corrected pocket center lies outside its holder footprint')
    return candidate

def replace(candidate):
    with store.lock:
        if candidate['revision']!=data['revision']:raise ValueError('Layout changed in another tab; reload before saving')
        candidate=validate(copy.deepcopy(candidate));candidate['revision']+=1
        store.save(PATH,candidate);data.clear();data.update(candidate);return snapshot()
