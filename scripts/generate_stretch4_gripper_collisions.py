"""Prepare convex pieces from the authored solid surfaces, without closing the finger's air gap."""
import struct
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull

SOURCE=Path(__file__).resolve().parents[1]/'robots/hello_robot_stretch_4/assets'
OUT=SOURCE
OUT.mkdir(exist_ok=True)
def read_stl(path):
    data=path.read_bytes(); count=struct.unpack_from('<I',data,80)[0]
    return np.array([struct.unpack_from('<12fH',data,84+50*i)[3:12] for i in range(count)]).reshape(-1,3,3)
def write_stl(path,tri):
    data=bytearray(b'Critter collision pieces from authored visual surfaces'.ljust(80,b'\0'))
    data.extend(struct.pack('<I',len(tri)))
    for t in tri:
        normal=np.cross(t[1]-t[0],t[2]-t[0]);normal/=np.linalg.norm(normal)
        data.extend(struct.pack('<12fH',*normal,*t.flatten(),0))
    path.write_bytes(data)
def components(tri):
    parents=list(range(len(tri)));owners={}
    def root(i):
        while parents[i]!=i: parents[i]=parents[parents[i]];i=parents[i]
        return i
    for i,t in enumerate(tri):
        for p in t:
            key=tuple(np.round(p,6))
            if key in owners:parents[root(i)]=root(owners[key])
            else: owners[key]=i
    result={}
    for i,t in enumerate(tri):result.setdefault(root(i),[]).append(t)
    return [np.array(v) for v in result.values()]
for side in ['left','right']:
    tri=read_stl(SOURCE/f'gripper_finger_{side}_link.STL')
    # The two spring strips are extruded along Z. Positive-Z planar faces
    # triangulate their actual profiles, including the empty region between them.
    groups={}
    for t in tri:
        if min(t[:,2])>0.001 and np.ptp(t[:,2])<1e-7:
            xy=np.unique(np.round(t[:,:2],8),axis=0)
            if len(xy)==3 and abs(np.linalg.det(np.stack([xy[1]-xy[0],xy[2]-xy[0]])))>1e-12:
                groups.setdefault(round(float(t[0,2]),7),[]).append(xy)
    pieces=[]
    for height,polygons in sorted(groups.items()):
        # Merge adjacent triangles only when their union is convex; never bridge gaps.
        changed=True
        while changed:
            changed=False
            for i in range(len(polygons)):
                if changed:break
                for j in range(i+1,len(polygons)):
                    a,b=polygons[i],polygons[j]
                    if len(set(map(tuple,a))&set(map(tuple,b)))<2:continue
                    points=np.unique(np.vstack([a,b]),axis=0)
                    hull=ConvexHull(points)
                    if abs(hull.volume-ConvexHull(a).volume-ConvexHull(b).volume)>1e-11:continue
                    polygons[i]=points[hull.vertices];polygons.pop(j);changed=True;break
        for poly in polygons:
            points=np.vstack([np.c_[poly,np.full(len(poly),height)],np.c_[poly,np.full(len(poly),-height)]])
            hull=ConvexHull(points);faces=[]
            for ids,equation in zip(hull.simplices,hull.equations):
                t=points[ids].copy()
                if np.dot(np.cross(t[1]-t[0],t[2]-t[0]),equation[:3])<0:t=t[[0,2,1]]
                faces.append(t)
            pieces.append(np.array(faces))
    for i,piece in enumerate(pieces):write_stl(OUT/f'gripper_finger_{side}_piece_{i:02d}.STL',piece)
    tips=components(read_stl(SOURCE/f'gripper_fingertip_{side}_collision_link.STL'))
    assert len(tips)==2
    # The circular pad spans both Y and Z symmetrically; the mount projects off-center.
    tips.sort(key=lambda t:abs(float(t[:,:,1].min()+t[:,:,1].max())))
    for label,part in zip(['pad','mount'],tips):write_stl(OUT/f'gripper_fingertip_{side}_{label}.STL',part)
    print(side,len(pieces),'spring pieces',[(len(p),p.reshape(-1,3).min(0).tolist(),p.reshape(-1,3).max(0).tolist()) for p in tips])
