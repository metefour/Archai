#!/usr/bin/env python3
"""Turn raw colour regions into named surfaces, after Claude has looked at
regions_overlay.png. Usage: refine_regions.py input.png segdir spec.json
spec.json: [{"name": "Floor", "from": [3]},
            {"name": "Ceiling", "from": [2], "box": [x0, y0, x1, y1]}, ...]
"from" merges raw regions; optional "box" keeps only the part inside it
(use it to split one raw region into several surfaces); "label" sets the
number shown to the user (list order only decides masks/subtract); "poly" is a
hand-placed outline ("polys": several outlines for one surface) (alone, or intersected with "from"); "subtract" removes
earlier surfaces by number (list furniture first, then the floor/walls
behind it with "subtract").
Writes segdir/surfaces_overlay.png (numbered, with a legend panel),
segdir/surfaces/surface_XX.png masks and segdir/surfaces.json."""
import sys, os, json, cv2, numpy as np
src, d, specp = sys.argv[1:4]
img = cv2.imread(src); H, W = img.shape[:2]; spec = json.load(open(specp))
os.makedirs(os.path.join(d, 'surfaces'), exist_ok=True)
pal = [(230,25,75),(60,180,75),(255,225,25),(0,130,200),(245,130,48),(145,30,180),(70,240,240),(240,50,230),(210,245,60),(0,128,128),(170,110,40),(128,0,0)]
ov = img.copy(); out = []
for n, s in enumerate(spec, 1):
    m = np.zeros((H, W), np.uint8)
    for r in s.get('from', []):
        m |= cv2.imread(os.path.join(d, 'masks', f'region_{r:02d}.png'), 0)
    if 'poly' in s or 'polys' in s:   # hand-placed outline(s) (pixel coords); intersects 'from' if both given
        pm = np.zeros((H, W), np.uint8)
        for pl in ([s['poly']] if 'poly' in s else []) + s.get('polys', []):
            cv2.fillPoly(pm, [np.array(pl, np.int32)], 255)
        m = (m & pm) if s.get('from') else pm
    for sid in s.get('subtract', []):   # remove earlier surfaces (by their number)
        m &= ~cv2.imread(os.path.join(d, 'surfaces', f'surface_{sid:02d}.png'), 0)
    if 'box' in s:
        x0, y0, x1, y1 = s['box']; keep = np.zeros_like(m); keep[y0:y1, x0:x1] = 255; m &= keep
    cv2.imwrite(os.path.join(d, 'surfaces', f'surface_{n:02d}.png'), m)
    col = pal[(n-1) % len(pal)][::-1]; sel = m > 0
    tint = np.zeros_like(img); tint[:] = col
    ov[sel] = cv2.addWeighted(img, 0.55, tint, 0.45, 0)[sel]
    cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cv2.drawContours(ov, cnts, -1, col, max(2, W // 400))
    pad = cv2.copyMakeBorder(sel.astype(np.uint8), 1, 1, 1, 1, cv2.BORDER_CONSTANT, value=0)
    dist = cv2.distanceTransform(pad, cv2.DIST_L2, 5)[1:-1, 1:-1]
    cy, cx = np.unravel_index(dist.argmax(), dist.shape)
    rad = max(16, W // 40)
    cv2.circle(ov, (int(cx), int(cy)), rad, (255,255,255), -1, cv2.LINE_AA)
    cv2.circle(ov, (int(cx), int(cy)), rad, col, max(2, rad//6), cv2.LINE_AA)
    lab = s.get('label', n); t = str(lab); fs = rad / 22; th = max(2, int(rad/9))
    (tw, tht), _ = cv2.getTextSize(t, cv2.FONT_HERSHEY_DUPLEX, fs, th)
    cv2.putText(ov, t, (int(cx-tw/2), int(cy+tht/2)), cv2.FONT_HERSHEY_DUPLEX, fs, (20,20,20), th, cv2.LINE_AA)
    out.append({'id': lab, 'mask': f'surface_{n:02d}.png', 'name': s['name'], 'area_pct': float(round(100*sel.mean(), 1)), 'colour_bgr': col})
# legend panel
lw = max(420, int(min(W, H) * 0.62)); panel = np.full((H, lw, 3), 255, np.uint8)
fs = max(0.6, H / 1400); y = int(60*fs)
cv2.putText(panel, 'Surfaces', (20, y), cv2.FONT_HERSHEY_DUPLEX, fs*1.2, (20,20,20), 2, cv2.LINE_AA); y += int(60*fs)
for o in sorted(out, key=lambda o: o['id']):
    cv2.rectangle(panel, (20, y-int(28*fs)), (20+int(36*fs), y+int(6*fs)), o['colour_bgr'], -1)
    cv2.putText(panel, f"{o['id']}  {o['name']}", (30+int(40*fs), y), cv2.FONT_HERSHEY_DUPLEX, fs, (20,20,20), 1, cv2.LINE_AA)
    y += int(52*fs)
cv2.imwrite(os.path.join(d, 'surfaces_overlay.png'), np.hstack([ov, panel]))
for o in out: o.pop('colour_bgr')
json.dump(out, open(os.path.join(d, 'surfaces.json'), 'w'), indent=1); print(out)
