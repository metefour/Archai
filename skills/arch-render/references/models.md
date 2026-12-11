# Render engine (Higgsfield models)

## Default: Nano Banana 3 (`nano_banana_3`)

Use Nano Banana 3 for every render unless the user explicitly asks for a
different model. Do not switch models on your own, not even to save credits
or time. If another model seems better for a task, you may suggest it in one
line, but keep using Nano Banana 3 until the user says to change.

Chosen after the Dec 2026 test (brick-and-timber tower, forest, dusk,
Corona+Canon and iPhone looks) against Seedream 5.5 and GPT Image 2.6.

### Settings

| Setting | Value |
|---|---|
| `model` | `nano_banana_3` |
| `resolution` | `2k` for previews; `4k` for final; `8k` for large prints |
| `thinking_level` | `high` (better geometry; slower, about 1–3 min) |
| `aspect_ratio` | from `output-settings.md`; supports auto, 1:1, 3:2, 2:3, 4:3, 3:4, 4:5, 5:4, 9:16, 16:9, 21:9, 4:1, 1:4, 8:1, 1:8 |
| `medias` | the prepared view as `image_references` (first image = the view to render); extra passes (lines, materials, approved render for consistency) as further `image_references`, max 14 |
| masked edits | for fixing one area (e.g. a bent window), pass a `mask` (white = edit, black = keep) with the view as the first reference |

Cost reference (Dec 2026): about 0.75 credits per 2K image. Always run
`estimate_image_cost` before a batch and tell the user the total.

## Changing the default

Only when the user asks (for example "use Seedream from now on"):
1. Confirm the new model exists with `models_explore` (`action: get`).
2. Use it for this and later renders in the session, and save the choice in
   the scene card.
3. Note: the skill file itself only changes when the user asks for the skill
   to be updated.

## Other engine: Gemini (only on request)

If the user asks to use Gemini instead of Higgsfield, follow
`gemini-browser.md`: Claude in Chrome drives the Gemini website
automatically (preferred), or a copy-and-paste Gemini pack as fallback.
Everything before and after generation (surfaces, questions, checks) stays
the same. Remember the choice in the scene card until the user switches back.

## Alternatives (only on request)

| Model | Strength |
|---|---|
| Seedream 5.5 (`seedream_5_5`) | Edits that must keep everything else unchanged; fast (~30 s); 1.5 credits at 2K |
| GPT Image 2.6 (`gpt_image_2_6`) | Higgsfield's default model; strong text and detail; 2 credits at 2K |

## Upscaling

Final 4K delivery: render at 2K, then `upscale_image` (provider bytedance,
`resolution: 4k`), passing the source width and height in pixels. Or render
directly at 4K/8K with Nano Banana 3 when the user wants it in one step.
