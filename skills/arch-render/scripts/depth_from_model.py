#!/usr/bin/env python3
"""Exact depth, surface-direction and edge maps from a 3D model (no AI service).

Usage:
  depth_from_model.py MODEL OUTDIR [--camera px,py,pz,tx,ty,tz,fov]
                                   [--preset street|aerial45|top]
                                   [--size 1500x1000] [--up z|y] [--units m|mm|auto]
MODEL: .ifc (ArchiCAD/Revit export), .obj, .stl, .glb/.gltf, .ply, .off
       (FBX: convert to OBJ/glTF first, e.g. in Blender or the source program).
--camera: camera position and target in model units, vertical field of view
          in degrees (from the CAD camera settings), comma separated.
--preset: if no camera is known: street (eye height 1.6 m, corner view),
          aerial45 (45 degree drone view), top (straight down).
Outputs (OUTDIR): depth.png (near = white, far = black), depth16.png
(16-bit metric depth in mm), normals.png (surface directions as colours),
edges.png (black lines on white: geometry edges), camera.json.
Needs: pip install --break-system-packages trimesh embreex ifcopenshell
"""
import sys, os, json, math, argparse
import numpy as np, cv2, trimesh

ap = argparse.ArgumentParser()
ap.add_argument('model'); ap.add_argument('out')
ap.add_argument('--camera'); ap.add_argument('--preset', default='street')
ap.add_argument('--size', default='1500x1000'); ap.add_argument('--up', default='auto')
ap.add_argument('--units', default='auto')
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
W, H = [int(v) for v in a.size.lower().split('x')]

def load(path):
    if path.lower().endswith('.ifc'):
        import ifcopenshell, ifcopenshell.geom
        f = ifcopenshell.open(path)
        st = ifcopenshell.geom.settings(); st.set('use-world-coords', True)
        it = ifcopenshell.geom.iterator(st, f, os.cpu_count() or 2)
        V, F, off = [], [], 0
        if it.initialize():
            while True:
                g = it.get().geometry
                v = np.array(g.verts, float).reshape(-1, 3); fc = np.array(g.faces, int).reshape(-1, 3)
                if len(fc):
                    V.append(v); F.append(fc + off); off += len(v)
                if not it.next(): break
        if not V: sys.exit('No geometry found in the IFC file.')
        return trimesh.Trimesh(np.vstack(V), np.vstack(F), process=False), 'z'
    m = trimesh.load(path, force='mesh')
    return m, ('y' if path.lower().endswith(('.glb', '.gltf', '.obj')) else 'z')

mesh, up_guess = load(a.model)
up = up_guess if a.up == 'auto' else a.up
if up == 'y':   # convert to Z-up so all maths below is the same
    mesh.apply_transform(trimesh.transformations.rotation_matrix(math.pi/2, [1, 0, 0]))
ext = mesh.extents.max()
scale = {'m': 1.0, 'mm': 0.001}.get(a.units, 0.001 if ext > 1000 else 1.0)   # auto: >1000 units = mm
if scale != 1.0: mesh.apply_scale(scale)
lo, hi = mesh.bounds
# frame the building, not a big ground/site plane: use geometry above the lowest 0.3 m
vv = mesh.vertices[mesh.vertices[:, 2] > lo[2] + 0.3]
blo, bhi = (vv.min(0), vv.max(0)) if len(vv) > 8 else (lo, hi)
blo[2] = lo[2]; c = (blo + bhi) / 2; size = bhi - blo; diag = np.linalg.norm(size)

if a.camera:
    v = [float(x) for x in a.camera.split(',')]
    eye = np.array(v[0:3]) * scale; tgt = np.array(v[3:6]) * scale; fov = v[6]
    if up == 'y':   # camera given in Y-up model units
        R = trimesh.transformations.rotation_matrix(math.pi/2, [1, 0, 0])[:3, :3]
        eye, tgt = R @ eye, R @ tgt
else:
    if a.preset == 'top':
        eye = np.array([c[0], c[1], bhi[2] + diag * 1.6]); tgt = np.array([c[0], c[1], lo[2]]); fov = 40
    elif a.preset == 'aerial45':
        d = diag * 1.3; eye = c + np.array([d * 0.6, -d * 0.6, d * 0.85]); tgt = c; fov = 45
    else:   # street: corner view, eye height 1.6 m above the lowest point
        d = diag * 1.2; eye = np.array([c[0] + d * 0.7, c[1] - d * 0.7, lo[2] + 1.6])
        tgt = np.array([c[0], c[1], lo[2] + min(size[2] * 0.4, 6)]); fov = 55

fwd = tgt - eye; fwd /= np.linalg.norm(fwd)
wup = np.array([0, 1.0, 0]) if abs(fwd[2]) > 0.99 else np.array([0, 0, 1.0])
right = np.cross(fwd, wup); right /= np.linalg.norm(right); cup = np.cross(right, fwd)
th = math.tan(math.radians(fov) / 2); tw = th * W / H
xs = (np.arange(W) + 0.5) / W * 2 - 1; ys = 1 - (np.arange(H) + 0.5) / H * 2
gx, gy = np.meshgrid(xs * tw, ys * th)
dirs = fwd[None, None] + gx[..., None] * right + gy[..., None] * cup
dirs = (dirs / np.linalg.norm(dirs, axis=2, keepdims=True)).reshape(-1, 3)
origins = np.repeat(eye[None], len(dirs), 0)

try:
    from trimesh.ray.ray_pyembree import RayMeshIntersector
    rmi = RayMeshIntersector(mesh)
except Exception:
    rmi = mesh.ray   # slower pure-python fallback
loc, ray_idx, tri_idx = rmi.intersects_location(origins, dirs, multiple_hits=False)

depth = np.full(len(dirs), np.nan)
dist = np.linalg.norm(loc - eye, axis=1)
depth[ray_idx] = dist * (dirs[ray_idx] @ fwd)          # planar (camera z) depth in metres
depth = depth.reshape(H, W); hit = ~np.isnan(depth)
if not hit.any(): sys.exit('The camera sees no geometry: check the camera values or units.')

n = np.zeros((len(dirs), 3)); fn = mesh.face_normals[tri_idx]
flip = (fn * dirs[ray_idx]).sum(1) > 0; fn[flip] *= -1    # face the camera
n[ray_idx] = fn; n = n.reshape(H, W, 3)
cam_n = np.stack([n @ right, n @ cup, -(n @ fwd)], -1)   # camera-space normals
nimg = ((cam_n * 0.5 + 0.5) * 255).astype(np.uint8); nimg[~hit] = 0
cv2.imwrite(os.path.join(a.out, 'normals.png'), cv2.cvtColor(nimg, cv2.COLOR_RGB2BGR))

dmin, dmax = np.percentile(depth[hit], [1, 99])
d8 = np.zeros((H, W), np.uint8)
d8[hit] = (255 * (1 - np.clip((depth[hit] - dmin) / max(dmax - dmin, 1e-6), 0, 1))).astype(np.uint8)
d8[hit] = np.maximum(d8[hit], 8)                          # keep geometry distinct from empty sky
cv2.imwrite(os.path.join(a.out, 'depth.png'), d8)
d16 = np.zeros((H, W), np.uint16); d16[hit] = np.clip(depth[hit] * 1000, 1, 65535).astype(np.uint16)
cv2.imwrite(os.path.join(a.out, 'depth16.png'), d16)

e1 = cv2.Canny(cv2.GaussianBlur(nimg, (3, 3), 0), 40, 100)
logd = np.zeros((H, W), np.float32); logd[hit] = np.log(depth[hit])
e2 = (cv2.Laplacian(logd, cv2.CV_32F, ksize=3).__abs__() > 0.02).astype(np.uint8) * 255
e3 = cv2.morphologyEx(hit.astype(np.uint8) * 255, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8))
edges = cv2.bitwise_or(cv2.bitwise_or(e1, e2), e3)
cv2.imwrite(os.path.join(a.out, 'edges.png'), 255 - edges)

json.dump({'eye_m': eye.round(3).tolist(), 'target_m': tgt.round(3).tolist(), 'fov_deg': fov,
           'size': [W, H], 'units_scale_to_m': scale, 'up_axis_in_file': up,
           'model_extent_m': (size).round(2).tolist(),
           'depth_range_m': [round(float(depth[hit].min()), 2), round(float(depth[hit].max()), 2)]},
          open(os.path.join(a.out, 'camera.json'), 'w'), indent=1)
print(f'ok: {hit.mean()*100:.0f}% of pixels hit geometry, depth {depth[hit].min():.1f}-{depth[hit].max():.1f} m')
