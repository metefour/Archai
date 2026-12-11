# Output settings: resolution and aspect ratio (always ask)

Ask both before the first render of a view, together with the look
question. Offer the recommended option first. Save the answers in the scene
card so later views and variants reuse them.

## Question 1: Aspect ratio

| Option | Use for |
|---|---|
| **Same as my viewport (Recommended)** | Safest for strict geometry |
| 16:9 | Screens, presentations, YouTube |
| 3:2 | Classic architectural photo |
| 4:5 | Instagram feed |
| 9:16 | Stories, Reels, TikTok |
| 2:3 / 3:4 | Tall buildings, towers, portrait boards |
| 1:1 | Square posts, competition boards |
| 21:9 | Panoramic / cinematic exteriors |

**Geometry rule:** never let the model re-frame the building. If the user picks
a ratio different from the viewport, prepare the canvas **before** rendering:
- Target is narrower or taller: crop around the building (keep a margin of
  at least 8% on every side, never cut the building).
- Target is wider: extend the canvas evenly with plain background, then
  describe in the prompt what fills the new space (trees, sky, street).
- Tell the user in one line what was cropped or extended.
- Best quality: ask the user to set the same ratio in the CAD program's
  export (e.g. ArchiCAD PhotoRendering Size), so no padding is needed.

## Question 2: Resolution

| Option | Pixels (long side) | How it is made |
|---|---|---|
| **Preview (fast, cheap)** | ~2000 px (2K) | Direct render, used for choosing the direction |
| **Final, screen (Recommended for delivery)** | ~4000 px (4K) | Render at 2K, then upscale the chosen image to 4K |
| **Print** | 5000–8000 px | 4K render/upscale; for big prints use a model that offers 8K output |

Print helper (300 dpi): A4 = 3508 × 2480 px, A3 = 4961 × 3508 px,
A2 = 7016 × 4961 px, A1 = 9933 × 7016 px. Tell the user which size their
choice covers.

Workflow default: always render **previews at 2K** while choosing the
direction (cheaper, faster), then make only the approved image at the final
resolution. Say so when asking.

## Model limits (check `models_explore` before promising)

Default engine is Nano Banana 3 (see `models.md`); the others apply only if
the user asked for them.

- Nano Banana 3 (default): 1k / 2k / 4k / 8k; ratios auto, 1:1, 3:2, 2:3, 4:3, 3:4, 4:5, 5:4, 9:16, 16:9, 21:9, 4:1, 1:4, 8:1, 1:8.
- Seedream 5.5: 1k / 1.5k / 2k / 4k; ratios auto, 1:1, 4:3, 3:4, 16:9, 9:16, 3:2, 2:3, 21:9.
- GPT Image 2.6: 1k / 2k / 4k; adds 4:5, 5:4 and more.
- Upscaler (bytedance): 2k or 4k from any finished image.
If the chosen ratio isn't offered by the model, pick the nearest one and
crop the result to the exact ratio afterwards.
