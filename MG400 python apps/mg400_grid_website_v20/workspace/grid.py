from .store import config,cells,lock,save,CELLS,CONFIG,number
import math
LETTERS='ABCDEFGHIJ'
NAMES=[f'{c}{r}' for r in range(1,6) for c in LETTERS]
REFS=('A2','J2','A5','J5')
def indices(name):
    if name not in NAMES: raise ValueError('Invalid cell: '+str(name))
    return LETTERS.index(name[0]),int(name[1:])-1

def cell_base(name):
    indices(name)
    return dict(blocked=False,label='',role='',pick_z=None,place_z=None,dx=0.,dy=0.,r=None,press=False,**{}) | cells.get(name,{})

def cell(name):
    from .holders import overlay
    return overlay(name,cell_base(name))

def base_xy(name):
    c,r=indices(name); cal=config.get('grid_calibration')
    if config.get('grid_calibration_mode')=='tiles' and config.get('tile_calibration'):
        from .tile_calibration import tile_id
        cal=config['tile_calibration']['tiles'][tile_id(c,r)]
    elif config.get('grid_calibration_mode')=='ideal': cal=None
    if cal:
        o,u,v=cal['origin'],cal['column'],cal['row']
        x,y=[o[i]+c*u[i]+r*v[i] for i in range(2)]
    else:
        x=config['grid_x_row1']-r*config['grid_pitch']; y=config['grid_y_colA']+c*config['grid_pitch']
    return [x,y]

def xy(name, offsets=True):
    x,y=base_xy(name);d=cell(name)
    if offsets and d.get('holder_id'):
        return d['pick_xy'] if d.get('pick_z') is not None or d.get('place_z') is None else d['place_xy']
    return [round(x+(d['dx'] if offsets else 0),3),round(y+(d['dy'] if offsets else 0),3)]

def grid():
    with lock: return [dict(name=n,x=xy(n)[0],y=xy(n)[1],**cell(n)) for n in NAMES]

def update_cells(names,body):
    if not names: raise ValueError('Select at least one cell')
    with lock:
        new=dict(cells)
        for name in names:
            d=cell_base(name)
            from .holders import lookup
            if lookup(name): raise ValueError("Edit holder-managed cells in Layout; remove holder to edit legacy cell")
            for k in ('label','role'):
                if k in body: d[k]=str(body[k]).strip()[:80]
            for k in ('blocked','press'):
                if k in body:
                    if not isinstance(body[k],bool): raise ValueError(k+' must be true or false')
                    d[k]=body[k]
            for k in ('pick_z','place_z','r','dx','dy'):
                if k in body: d[k]=None if k in ('pick_z','place_z','r') and body[k] in ('',None) else number(body[k],k)
            new[name]=d
        save(CELLS,new); cells.update(new)

def fit(points):
    # Least squares affine fit of the rectangle A2/J2/A5/J5.
    p={n:[number(x,n) for x in points[n]] for n in REFS}
    if any(len(x)!=2 for x in p.values()): raise ValueError('Each reference needs X and Y')
    a,b,c,d=[p[n] for n in REFS]
    u=[((b[i]-a[i])+(d[i]-c[i]))/18 for i in range(2)]
    v=[((c[i]-a[i])+(d[i]-b[i]))/6 for i in range(2)]
    o=[sum(p[n][i] for n in REFS)/4-4.5*u[i]-2.5*v[i] for i in range(2)]
    pitch=config['grid_pitch']; lengths=[math.hypot(*u),math.hypot(*v)]
    if any(not .75*pitch<q<1.25*pitch for q in lengths) or abs(u[0]*v[1]-u[1]*v[0])<.7*pitch*pitch: raise ValueError('Reference geometry is inconsistent with grid pitch; check cell labels and measurements')
    residual={n:round(math.dist(p[n],[o[i]+indices(n)[0]*u[i]+indices(n)[1]*v[i] for i in range(2)]),3) for n in REFS}
    return dict(origin=o,column=u,row=v,points=p,residual_mm=residual,pitch_mm=lengths)

def apply_calibration(cal, mode='global'):
    with lock:
        if mode=='tiles': new=dict(config,tile_calibration=cal,grid_calibration_mode='tiles')
        elif mode=='global': new=dict(config,grid_calibration=cal,grid_calibration_mode='global' if cal else 'ideal')
        else: raise ValueError('Invalid calibration mode')
        save(CONFIG,new); config.update(new)

def calibration_fit(points, mode='global'):
    if mode=='global':return fit(points)
    if mode=='tiles':
        from .tile_calibration import fit as fit_tiles
        return fit_tiles(points,config['grid_pitch'])
    raise ValueError('Invalid calibration mode')

def target(name,field=None):
    d=cell(name)
    if d['blocked']: raise ValueError(f'{name} is blocked')
    if field and d[field] is None: raise ValueError(f'{name} has no {field.replace("_"," ")} configured')
    if field and number(d[field])>config['safe_z']: raise ValueError(f'{name}: configured height is above safe Z; check calibration')
    return dict(name=name,xy=d.get(field.replace('_z','_xy'),xy(name)) if field else xy(name),z=d[field] if field else None,r=d['r'],press=d['press'])
