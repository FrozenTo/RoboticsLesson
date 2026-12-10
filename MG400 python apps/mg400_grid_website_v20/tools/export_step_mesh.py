import cadquery as cq, numpy as np, json, pathlib, trimesh
import argparse
parser=argparse.ArgumentParser(description='Convert a STEP assembly to visualization meshes (offline authoring only).')
parser.add_argument('step'); parser.add_argument('--out',default='static/models'); args=parser.parse_args()
A=cq.Assembly.importStep(args.step); out=pathlib.Path(args.out); out.mkdir(parents=True,exist_ok=True)
parts=[]; data=bytearray(); scene=trimesh.Scene()
def add(s,n,robot):
 b=s.BoundingBox(); bounds=[round(x,3) for x in [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]]
 v,f=s.tessellate(.18,.18); v=np.array([p.toTuple() for p in v],dtype='<f4'); f=np.array(f,dtype='<u4');
 if len(f)==0:return
 start=len(data);data.extend(v.tobytes());ix=len(data);data.extend(f.tobytes());
 color='#d9dce1' if robot else '#e6e5df'; cx=(b.xmin+b.xmax)/2;cy=(b.ymin+b.ymax)/2
 if not robot:
  if b.xlen>100 and b.ylen>100 and cx<-118 and b.zlen<25: color='#e8e7e1' if (cx>-286.5)==(cy>0) else '#33383d' # robot Y=-model y: left is model positive
  elif b.zlen<22:color='#9da6ac'
 if robot and ('220415' in n or '2205006900' in n):color='#8c969f'
 parts.append(dict(name=n,robot=robot,bounds=bounds,vertexOffset=start,vertexCount=len(v),indexOffset=ix,indexCount=f.size,color=color));m=trimesh.Trimesh(vertices=v,faces=f,process=False);m.visual.face_colors=tuple(bytes.fromhex(color[1:]))+(255,);scene.add_geometry(m,node_name=n,geom_name=n);print(n,len(f),bounds,flush=True)
def rec(a,loc=cq.Location(),robot=False):
 l=loc*a.loc; robot=robot or 'mg400-solidworks' in a.name
 if a.obj is not None:
  s=(a.obj if isinstance(a.obj,cq.Shape) else a.obj.val()).moved(l)
  solids=s.Solids()
  if not robot and len(solids)>1:
   for i,solid in enumerate(solids):add(solid,a.name+'_'+str(i),robot)
  else:add(s,a.name,robot)
 for c in a.children:rec(c,l,robot)
rec(A);(out/'rig_mesh.bin').write_bytes(data);(out/'rig_mesh.json').write_text(json.dumps({'units':'mm','parts':parts,'source':pathlib.Path(args.step).name},indent=2)); (out/'rig_reference.glb').write_bytes(scene.export(file_type='glb'));print('done',len(data))
