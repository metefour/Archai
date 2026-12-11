#!/usr/bin/env python3
"""Geometry drift check (long straight lines, so texture and noise are ignored): compares a render against the original CAD view.
Usage: drift_check.py original.png render.png out_overlay.png
Score = share of the original's long structural lines (inside the building area)
that reappear in the render within a small tolerance. Also writes an overlay:
original edges in red, render edges in cyan, matches look white/grey."""
import sys, cv2, numpy as np
orig = cv2.imread(sys.argv[1]); rend = cv2.imread(sys.argv[2])
rend = cv2.resize(rend, (orig.shape[1], orig.shape[0]), interpolation=cv2.INTER_AREA)
def edges(img, lo=None, hi=None):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    g = cv2.bilateralFilter(g, 9, 50, 50)          # suppress texture (brick, grain)
    if lo is None:                                 # auto thresholds: renders vary a lot in contrast
        v = float(np.median(cv2.Sobel(g, cv2.CV_32F, 1, 0).__abs__() + cv2.Sobel(g, cv2.CV_32F, 0, 1).__abs__()))
        lo, hi = max(10, 0.5 * v), max(30, 1.5 * v)
    return cv2.Canny(g, lo, hi)
# building area = non-white pixels of the CAD view, slightly grown
mask = (np.abs(orig.astype(int) - 255).sum(2) > 30).astype(np.uint8)
mask = cv2.dilate(mask, np.ones((25, 25), np.uint8))
eo = edges(orig, 60, 160) * mask
# keep only long structural lines in the original (drop brick/grain texture)
def long_lines(e):
    out = np.zeros_like(e)
    ls = cv2.HoughLinesP(e, 1, np.pi/180, 60, minLineLength=int(orig.shape[1]*0.06), maxLineGap=6)
    if ls is not None:
        for x1,y1,x2,y2 in ls.reshape(-1, 4): cv2.line(out, (int(x1),int(y1)), (int(x2),int(y2)), 255, 2)
    return out
struct = long_lines(eo)
er = long_lines(edges(rend) * mask)            # only long straight lines count: texture/noise is ignored
tol = max(3, int(orig.shape[1] * 0.008))
er_d = cv2.dilate(er, np.ones((2*tol+1, 2*tol+1), np.uint8))
on = struct > 0
recall = float((er_d[on] > 0).mean()) if on.any() else 0.0
# per-band score (top to bottom thirds) to locate drift
h = orig.shape[0]; bands = []
for i in range(4):
    sl = slice(i*h//4, (i+1)*h//4); o = on[sl]
    bands.append(round(float((er_d[sl][o] > 0).mean()), 2) if o.any() else None)
ov = (rend * 0.45).astype(np.uint8)
ov[er > 0] = (255, 255, 0)
ov[on & (er_d == 0)] = (0, 0, 255)                 # original line missing in render
ov[on & (er_d > 0)] = (255, 255, 255)              # matched
cv2.imwrite(sys.argv[3], ov)
mb = min(b for b in bands if b is not None) if any(b is not None for b in bands) else 0
# calibrated on synthetic tests (Dec 2026); re-tune once real renders can be downloaded
if recall >= 0.60 and mb >= 0.45: verdict = "PASS"
elif recall < 0.45 or mb < 0.25: verdict = "FAIL"
else: verdict = "REVIEW"
print(f"edge_match={recall:.2f} bands(top->bottom)={bands} verdict={verdict}")
