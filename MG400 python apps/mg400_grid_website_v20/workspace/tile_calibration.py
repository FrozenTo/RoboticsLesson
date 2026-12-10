"""Independent two-point similarity transforms for the four physical tiles.
Coordinates use the existing website labels: A–J left to right, 1 farthest.
The physical seam is assumed to lie between E/F and rows 3/4.
"""
import math
from .store import number

TILES={'near_left':('A5','E4'), 'near_right':('J5','F4'),
       'far_left':('A2','E3'), 'far_right':('J2','F3')}
REFS=tuple(n for pair in TILES.values() for n in pair)

def tile_id(c,r):
    return ('near' if r>=3 else 'far')+'_'+('left' if c<5 else 'right')

def fit(points,pitch):
    from .grid import indices
    result={}; measured={}
    for key,(a,b) in TILES.items():
        for n in (a,b):
            value=points.get(n)
            if not isinstance(value,(list,tuple)) or len(value)!=2:
                raise ValueError(f'Measure {n}: X and Y required')
            measured[n]=[number(x,n) for x in value]
        ca,ra=indices(a);cb,rb=indices(b); dc,dr=cb-ca,rb-ra
        dx,dy=[measured[b][i]-measured[a][i] for i in range(2)]
        den=dc*dc+dr*dr
        m=(dc*dx+dr*dy)/den; k=(dc*dy-dr*dx)/den
        scale=math.hypot(m,k)
        # Do not accept reflected or reversed axes / wildly incorrect labels.
        if not .75*pitch<scale<1.25*pitch or k<=abs(m):
            raise ValueError(f'{a} / {b}: inconsistent pitch or orientation; check reference labels')
        u=[m,k];v=[-k,m]
        o=[measured[a][i]-ca*u[i]-ra*v[i] for i in range(2)]
        result[key]=dict(origin=o,column=u,row=v,pitch_mm=scale,
                         angle_deg=math.degrees(math.atan2(m,k)),references=[a,b])
    return dict(tiles=result,points=measured,method='two_point_similarity')

def rigid_basis(pts):
    """Best-fit orthonormal 2D basis of four nominal feet, no scaling/skew.
    Foot order: BL, BR, TL, TR. Equally weighted fit across a seam.
    """
    center=[sum(p[i] for p in pts)/4 for i in range(2)]
    u=[(pts[1][i]+pts[3][i]-pts[0][i]-pts[2][i])/2 for i in range(2)]
    v=[(pts[2][i]+pts[3][i]-pts[0][i]-pts[1][i])/2 for i in range(2)]
    x,y=u[0]+v[1],u[1]-v[0]
    length=math.hypot(x,y)
    if length<1e-9:raise ValueError('Degenerate holder footprint')
    u=[x/length,y/length];v=[-u[1],u[0]]
    return center,u,v
