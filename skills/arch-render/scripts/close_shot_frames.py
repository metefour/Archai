#!/usr/bin/env python3
"""Propose close shots as numbered frames on the view (no AI service).
Usage: close_shot_frames.py view.png frames.json outdir
frames.json: [{"name": "Lounge vignette", "box": [x0, y0, x1, y1]}, ...]
(boxes in pixels of view.png; keep the aspect the user chose, e.g. 4:5)
Writes outdir/shots_overlay.png (numbered frames + legend) and
outdir/shot_XX.png crops: the crop is the composition guide for the shot."""
import sys, os, json, cv2, numpy as np
src, fj, out = sys.argv[1:4]; os.makedirs(out, exist_ok=True)
img = cv2.imread(src); H, W = img.shape[:2]; frames = json.load(open(fj))
pal = [(230,25,75),(0,130,200),(60,180,75),(245,130,48),(145,30,180),(70,240,240)]
dim = cv2.addWeighted(img, 0.45, np.zeros_like(img), 0.55, 0); ov = dim.copy()
for n, f in enumerate(frames, 1):
    x0, y0, x1, y1 = [int(v) for v in f['box']]
    ov[y0:y1, x0:x1] = img[y0:y1, x0:x1]                      # frame area stays bright
    cv2.imwrite(os.path.join(out, f'shot_{n:02d}.png'), img[y0:y1, x0:x1])
for n, f in enumerate(frames, 1):
    x0, y0, x1, y1 = [int(v) for v in f['box']]; col = pal[(n-1) % len(pal)][::-1]
    cv2.rectangle(ov, (x0, y0), (x1, y1), col, max(3, W // 250), cv2.LINE_AA)
    r = max(16, W // 40); cx, cy = x0 + r + 6, y0 + r + 6
    cv2.circle(ov, (cx, cy), r, (255,255,255), -1, cv2.LINE_AA); cv2.circle(ov, (cx, cy), r, col, 3, cv2.LINE_AA)
    t = str(n); fs = r / 22; th = max(2, int(r/9))
    (tw, tht), _ = cv2.getTextSize(t, cv2.FONT_HERSHEY_DUPLEX, fs, th)
    cv2.putText(ov, t, (int(cx-tw/2), int(cy+tht/2)), cv2.FONT_HERSHEY_DUPLEX, fs, (20,20,20), th, cv2.LINE_AA)
lw = max(420, int(W*0.62)); panel = np.full((H, lw, 3), 255, np.uint8); fs = max(0.6, H/1400); y = int(60*fs)
cv2.putText(panel, 'Close shots', (20, y), cv2.FONT_HERSHEY_DUPLEX, fs*1.2, (20,20,20), 2, cv2.LINE_AA); y += int(60*fs)
for n, f in enumerate(frames, 1):
    col = pal[(n-1) % len(pal)][::-1]
    cv2.rectangle(panel, (20, y-int(28*fs)), (20+int(36*fs), y+int(6*fs)), col, -1)
    cv2.putText(panel, f"{n}  {f['name']}", (30+int(40*fs), y), cv2.FONT_HERSHEY_DUPLEX, fs, (20,20,20), 1, cv2.LINE_AA); y += int(52*fs)
cv2.imwrite(os.path.join(out, 'shots_overlay.png'), np.hstack([ov, panel])); print('ok', len(frames))
