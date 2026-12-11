# Cinematic close shots from a rendered scene

When the user has an approved render and asks for close-ups, details,
"another angle" or "cinematic shots" of the same scene.

## 1. Draw the proposed shots first (no Higgsfield, no credits)

Before any generation, pick 3–4 frames from the view and draw them as
numbered rectangles (in the aspect the user wants, default 4:5):
```
python3 scripts/close_shot_frames.py <view.png> frames.json <workdir>/shots
```
`frames.json`: `[{"name": "Lounge vignette", "box": [x0, y0, x1, y1]}, ...]`.
Use the model view (same camera as the render, since geometry is locked) or
the render itself if it can be downloaded. Send `shots_overlay.png` with
SendUserFile and ask, naming the numbers:
- Which shots (multi-select).
- How: **zoom in** (same camera, tighter frame: most exact) or **move
  closer / new angle** (cinematic; ask the direction, e.g. "slightly from
  above", "low angle").

Frame ideas, each naming real elements in the view:
- **Vignette**: low angle on a furniture group (chairs + table), props sharp.
- **Built-in detail**: counter/vanity edge, joinery, lights above, shallow focus.
- **Material close-up**: one material against another (fabric vs stone,
  wood grain vs metal), texture and grazing light.
- **Architectural detail**: column, stair, facade junction, window reveal.
- Exterior: entrance at eye level, facade texture, corner detail, landscape foreground.

## 2. Ask the format (one question)

- **4:5, 85mm portrait feel** (recommended): editorial / Instagram, strong blur.
- **3:2, 50mm natural**: magazine detail shot.
- **16:9, 35mm cinematic**: film-still look.
(Resolution follows the project's output settings, 2K preview first.)

## 3. Generate

Default model (Nano Banana 3), one job per shot (`generate_image_batch` for
several), with TWO references:
- Image 1 = the crop `shots/shot_XX.png` (cut from the high-res view):
  "shows exactly which part of the scene to photograph".
- Image 2 = the approved full render: "take all materials, colours and light
  from it".
Prompt blocks:

Keep the wording plain and factual (flowery wording can trip the safety
filter).

1. "Interior design photograph of <subject> in a <room type>."
2. "Image 1 is a crop of the 3D model showing exactly which part of the
   scene to photograph: <list the objects in the frame>. Image 2 is the
   approved full render of this <room>: take all materials, colours and
   light from it."
3. **Camera**: zoom in ("same camera position, longer lens, frame exactly
   as image 1") or move ("move closer than in image 2 and look slightly
   down from about 1.7 m" / "low angle at seat height"); lens and aperture
   (35mm f/4, 50mm f/2.8 or 85mm f/2); what is sharp, what is softly out
   of focus. "Same objects and arrangement as image 1; nothing added or
   removed."
4. **Materials (as in image 2)**: one line per visible material, from the
   scene card.
5. **Light (as in image 2)**: where the light comes from and how it falls
   on the subject (soft window light, warm spots, soft shadows).
6. **Style**: "high-end architectural interior photography, Canon EOS R5,
   natural colours, subtle grain, realistic materials, no text".

## 3b. Always confirm the job finished

Never tell the user a shot is "on its way" and stop. Poll with `jobs_wait`
until the job is terminal, then show it with `show_generation_by_ids`.
If a job comes back `nsfw` / "flagged by the safety system" (false positives
happen on harmless interior prompts), retry once at once with plain, neutral
wording: describe the furniture, material, camera and light in simple terms,
drop flowery words (e.g. "creamy", "photographer walks up", extreme
apertures), and tell the user in one line that the first attempt was
blocked and was redone. Applies to every render, not only close shots.

## 4. Check

Compare each close shot with the source: same materials and colours, light
from the same side, no new objects. Reject and regenerate (or fix with an
edit) if a material or colour drifted. Save approved shots in the scene card.

## Optional (only if the user asks)

- A short camera move (push-in, slow pan) made from a close shot with a
  video model: see Higgsfield video tools.
- Higgsfield's multi-shot model (`nano_banana_2_shots`) expands one image
  into several shots at once; use it only when the user asks for it (the
  default model rule in `models.md` applies).

Tested Dec 2026 (approved by the user): lobby lounge, frame 1 "lounge
vignette" (cognac armchairs, black marble table, Calacatta counter), camera
moved closer and slightly from above, 4:5, 35mm f/4, Nano Banana 3 with the
model crop + approved render. An earlier single-reference attempt without
the frame step did not match the scene and was rejected.
