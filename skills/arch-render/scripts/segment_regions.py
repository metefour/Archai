#!/usr/bin/env python3
"""Local surface recognition for CAD/3D viewports (no AI service, no credits).
Usage: segment_regions.py input.png outdir [--k 10] [--min 1.2]
Writes: outdir/regions_overlay.png  numbered, colour-highlighted areas
        outdir/regions.json         id, area %, bbox, centre, mean colour
        outdir/masks/region_XX.png  full-size mask per area (white = area),
                                    reusable later for masked edits
Works best on viewports, where each material has a fairly flat colour."""
import sys, os, json, argparse, cv2, numpy as np
ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--k', type=int, default=10)       # colour clusters
ap.add_argument('--min', type=float, default=1.2)  # min area % to keep
a = ap.parse_args()
os.makedirs(os.path.join(a.out, 'masks'), exist_ok=True)
full = cv2.imread(a.src); H, W = full.shape[:2]
s = 900 / max(H, W); img = cv2.resize(full, (int(W*s), int(H*s)), interpolation=cv2.INTER_AREA)
h, w = img.shape[:2]
flat = cv2.pyrMeanShiftFiltering(img, 12, 18)                 # flatten texture (grain, brick)
lab = cv2.cvtColor(flat, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32)
crit = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.5)
_, lbl, _ = cv2.kmeans(lab, a.k, None, crit, 3, cv2.KMEANS_PP_CENTERS)
lbl = lbl.reshape(h, w)
# connected components per colour cluster
regions = np.full((h, w), -1, np.int32); rid = 0; comps = []
for c in range(a.k):
    m = (lbl == c).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, cc, st, _ = cv2.connectedComponentsWithStats(m, 8)
    for i in range(1, n):
        regions[cc == i] = rid; comps.append(st[i, cv2.CC_STAT_AREA]); rid += 1
comps = np.array(comps); minpx = a.min / 100 * h * w
big = set(np.where(comps >= minpx)[0])
# give small / unlabeled pixels to the nearest big region
known = np.isin(regions, list(big))
if (~known).any():
    _, idx = cv2.distanceTransformWithLabels((~known).astype(np.uint8), cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    ys, xs = np.where(known); lut = np.zeros(idx.max() + 1, np.int32)
    lut[idx[ys, xs]] = regions[ys, xs]; regions[~known] = lut[idx[~known]]
ids = sorted(big, key=lambda r: -(regions == r).sum())
rng = np.random.default_rng(7)
pal = [(230,25,75),(60,180,75),(255,225,25),(0,130,200),(245,130,48),(145,30,180),(70,240,240),(240,50,230),(210,245,60),(250,190,212),(0,128,128),(220,190,255),(170,110,40),(128,0,0),(170,255,195),(128,128,0)]
ov = full.copy(); meta = []
for n, r in enumerate(ids, 1):
    m = cv2.resize((regions == r).astype(np.uint8)*255, (W, H), interpolation=cv2.INTER_NEAREST)
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    cv2.imwrite(os.path.join(a.out, 'masks', f'region_{n:02d}.png'), m)
    col = pal[(n-1) % len(pal)][::-1]
    tint = np.zeros_like(full); tint[:] = col
    sel = m > 0; ov[sel] = cv2.addWeighted(full, 0.55, tint, 0.45, 0)[sel]
    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(ov, cnts, -1, col, max(2, W // 500))
    pad = cv2.copyMakeBorder((m > 0).astype(np.uint8), 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0)
    d = cv2.distanceTransform(pad, cv2.DIST_L2, 5)[1:-1, 1:-1]
    cy, cx = np.unravel_index(d.argmax(), d.shape)            # most "inside" point
    rad = max(16, W // 45)
    cv2.circle(ov, (int(cx), int(cy)), rad, (255,255,255), -1, cv2.LINE_AA)
    cv2.circle(ov, (int(cx), int(cy)), rad, col, max(2, rad//6), cv2.LINE_AA)
    t = str(n); fs = rad / 22; th = max(2, int(rad/9))
    (tw, tht), _ = cv2.getTextSize(t, cv2.FONT_HERSHEY_DUPLEX, fs, th)
    cv2.putText(ov, t, (int(cx - tw/2), int(cy + tht/2)), cv2.FONT_HERSHEY_DUPLEX, fs, (20,20,20), th, cv2.LINE_AA)
    ys, xs = np.where(sel)
    meta.append({'id': n, 'area_pct': float(round(100*sel.mean(), 1)), 'centre': [int(cx), int(cy)],
                 'bbox': [int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())],
                 'mean_rgb': [int(v) for v in full[sel].mean(0)[::-1]]})
cv2.imwrite(os.path.join(a.out, 'regions_overlay.png'), ov)
json.dump(meta, open(os.path.join(a.out, 'regions.json'), 'w'), indent=1)
print(f'{len(meta)} regions'); [print(m) for m in meta]
