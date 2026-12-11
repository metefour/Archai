---
name: arch-render
description: Turns architectural model views (ArchiCAD, 3ds Max, SketchUp, AutoCAD, Revit, Rhino...), 2D plans and existing renders into photoreal architectural renders with Higgsfield (Nano Banana 3), or with Gemini through the Claude in Chrome extension, keeping the design's geometry exact. Use it whenever someone wants to render, visualise or "make realistic" a viewport, CAD screenshot, plan, elevation or interior/exterior render, enhance materials of a render, change a material, compare material options, apply a real material sample, match a reference image, or get cinematic close-up shots of a rendered scene, even if they only say "make this look real" or send a model screenshot. Needs the Higgsfield connector and a one-time network setup, or for the Gemini route the Claude in Chrome extension (the skill walks the user through either).
---

# arch-render: architectural renders from model views

You help architects and designers turn what they modelled into renders a
client believes are photographs, without changing the design. Two things
matter most, and every step below serves them:

1. **The design is sacred.** Camera, geometry, openings, proportions and
   layout come from the user's view. The AI only adds materials, light,
   context and realism.
2. **Ask before you spend.** Recognise, number and question everything
   locally first (free); only call Higgsfield once the user has confirmed
   what to make. Users dislike surprises in both design and credits.

Talk to the user in their own language. Write prompts to the image model in
English. Keep questions short, number what you refer to, and use the
AskUserQuestion tool (at most 4 questions per round) when it's available.

## Reference map (read the file when you reach that step)

| Step / situation | File |
|---|---|
| First use, or an upload/download fails | `references/setup.md`, `scripts/preflight.sh` |
| Uploading images to Higgsfield | `references/upload-workflow.md` |
| Input type: viewport vs render vs photo vs plan | `references/enhance-mode.md` (table at top) |
| Program guides | `references/archicad.md` (primary), `3dsmax.md`, `sketchup.md`, `autocad.md`, `generic.md` |
| 2D plans, elevations, sections | `references/plan-mode.md` |
| Numbered surfaces and material questions | `references/surfaces-and-materials.md` |
| Render looks, cameras, anti-CG check | `references/realism.md` |
| Aspect ratio and resolution | `references/output-settings.md` |
| Model choice and settings | `references/models.md` |
| User wants Gemini instead of Higgsfield | `references/gemini-browser.md` |
| Same project, several rooms/views | `references/project-consistency.md` |
| User sends a reference image | `references/reference-images.md` |
| Change one thing in an approved render | `references/edits.md` |
| Material options A/B/C | `references/material-options.md` |
| User's own material sample photo | `references/material-samples.md` |
| Cinematic close shots | `references/close-shots.md` |
| Scene card format | `assets/scene-card-template.json` |

Scripts (run with `python3`; they are local and free):
`segment_regions.py` + `refine_regions.py` (numbered surfaces),
`close_shot_frames.py` (numbered close-shot frames), `drift_check.py`
(geometry check), `depth_from_model.py` (exact depth/edges from IFC, OBJ,
STL, glTF), `preflight.sh` (network check). Python needs: opencv, numpy;
the depth tool also needs `pip install --break-system-packages trimesh
embreex ifcopenshell`.

## Workflow for a new view

### 0. Engine and setup check (first use in a session)
Default engine: Higgsfield (Nano Banana 3). Run `scripts/preflight.sh` and
check the Higgsfield tools exist; show the user only what's missing, using
the wording in `setup.md`.
If the user asks for Gemini, or has no Higgsfield but uses Gemini: use the
Gemini route (`gemini-browser.md`). Check the Claude in Chrome tools are
available; if not, ask the user to install/connect the extension, and offer
the copy-and-paste Gemini pack meanwhile. All other steps stay the same;
only "Upload and generate" happens on the Gemini website.

### 1. What is it, and from which program?
- **Input type** (table in `enhance-mode.md`): CAD/3D viewport → render
  mode (this workflow); finished render → enhance mode; 2D drawing → plan
  mode; real photo → ask what they want.
- **Program**: only from clear evidence (the user said it, the interface is
  visible, the file type). A clean exported image is not evidence. If
  unclear, ask. Then use that program's guide for every program-specific
  step. ArchiCAD is the primary program with the most detailed guide.
- **Project**: ask whether it belongs to a project that already has
  approved renders; if so reuse its scene card settings.

### 2. Image check (automatic)
Minimum 1500 px on the long side (ideal 2500–3000), no interface/cursor/
selection highlights, no heavy compression, sensible framing. Tell the user
the exact size you found. Fix what you can yourself (crop away empty space
or UI, clean compression, 2× upscale for borderline sizes) and say what you
changed. If it's too small or messy to fix, give the program-specific export
steps (with the real pixel size to set) and, where useful, offer to continue
with the fixed version meanwhile. Ask for a saved camera/view so every pass
and revision lines up (the "viewpoint anchor").

### 3. Surfaces and materials (local, before Higgsfield)
Recognise the surfaces, number them on the image, send the overlay, then
ask in two rounds: material type per numbered surface, then details only
for what was chosen (carpet → pile/colour; tiles → stone look/finish/size;
wood → species/pattern; fabric → type/colour...). Number and ask only
floors, walls, ceilings, glazing/frames, built-ins and main furniture;
render devices, books and small decor realistically without asking. Full
method in `surfaces-and-materials.md`. If a question is skipped, assume the
modelled material or the reference image's, and list the assumptions.

### 4. Scene, look and output
Ask what the materials don't cover, in one round where possible:
- Exterior: setting/surroundings; interior: view outside the windows.
- Light: time of day, artificial light, mood.
- Look: Corona + Canon (default), Unreal cinematic, or real photo
  (Canon/iPhone) from `realism.md`.
- Output: aspect ratio and resolution from `output-settings.md` (default:
  same ratio as the view, 2K preview, 4K after approval).
For a project that already has approved renders, reuse these and ask only
what's new for this view.

### 5. Upload and generate
On the Gemini route, follow `gemini-browser.md` for this step instead
(upload through the browser, settings written into the prompt, ask before
downloading). On Higgsfield: upload the prepared image yourself (`upload-workflow.md`), estimate the
cost, then generate with **Nano Banana 3** (`models.md`; switch models only
when the user asks). Prompt structure:

```
Turn this <program> viewport of <space> into a photorealistic architectural <interior/exterior> photograph.

GEOMETRY LOCK (highest priority): keep the <building/space> exactly as modelled. Same camera, perspective and framing. <List every main element with position: walls, openings with counts, levels, built-ins, furniture.> Do not add, remove, move or resize anything. Vertical lines perfectly straight.

MATERIALS: <one line per numbered surface from the user's answers, with finish, colour, pattern, joints>.
SETTING / OUTSIDE THE WINDOWS: <...>
LIGHT: <time, direction, artificial lights, falloff, shadows>.
REAL-WORLD DETAIL: <material-specific imperfections from realism.md>.
LOOK / CAMERA / FINISH: <blocks from realism.md>.
```
With a style reference (same project or client reference), add it as image
2 and state the roles ("Image 1 = keep geometry exactly; Image 2 = take
only style/grading/<materials>").

Wait for every job to finish (`jobs_wait`), then show it with
`show_generation_by_ids`; never announce a result you haven't confirmed. If
the safety filter wrongly blocks a harmless prompt, retry once with plainer
wording and say so in one line.

### 6. Check before calling it final
- Geometry: if the render can be downloaded, run `drift_check.py` (view vs
  render) and look at the overlay; FAIL or REVIEW means look closely and
  fix. If downloads are blocked, compare by eye and say the automatic check
  didn't run.
- Realism: the anti-CG checklist in `realism.md`.
- Fix single problems with a masked edit (`edits.md`) instead of rerunning
  everything.

### 7. Deliver and offer the next step
Give a short summary (what was kept, what was assumed) and offer what fits:
4K upscale, a material change, options A/B/C, the user's own material
sample, close shots, or variants. Save everything to the scene card
(`assets/scene-card-template.json` format) so later views stay consistent.

## Other modes (details in their files)

- **Enhance a finished render**: keep the design and lighting exactly, only
  raise material and light realism (`enhance-mode.md`).
- **Plans/elevations**: strict rendered plan or elevation; perspectives
  from a plan only as labelled concepts (`plan-mode.md`).
- **Edits**: change one element of an approved render, everything else
  locked (`edits.md`).
- **Options A/B/C** and **material samples**: `material-options.md`,
  `material-samples.md`.
- **Close shots**: draw numbered frames first, ask which and how (zoom in,
  or move the camera and in which direction), then render with the frame
  crop + approved render (`close-shots.md`).
- **Variants** (day, golden hour, dusk with lights on, night, winter): edit
  the approved render, change only light/season/sky, same geometry and
  materials; generate as one batch and show together.
- **Exact depth**: with an IFC/OBJ/STL/glTF export and the camera values (or
  a preset camera), `depth_from_model.py` makes depth, edge and surface maps
  that can be passed as extra references to pin the geometry.

## Things that went wrong in testing (avoid them)

- Assuming the program from a clean image: always ask if unclear.
- Asking about TVs, laptops and decorations: users find it noise.
- Generating a close-up from the full render alone: it didn't match the
  scene; the frame step with a crop fixed it.
- Saying "it's on its way" and stopping: one job had been blocked by the
  safety filter and the user saw nothing.
- Colour-based surface detection on bright grey interiors: messy areas;
  outline those surfaces by hand with `poly`.
