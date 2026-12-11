# Material options A / B / C (client chooses)

Use when the user wants to compare material schemes for one view
("show me options", "client can't decide", "A/B/C").

## 1. Choose what varies (no Higgsfield)

Start from the numbered surfaces overlay (`surfaces-and-materials.md`).
Ask which surface numbers should change between options (multi-select);
everything else stays identical in all options. Default: floor, walls and
main furniture.

## 2. Propose 3 coherent schemes (no Higgsfield)

Write three schemes that each work as a whole, not random swaps, e.g.:

| Surface | A – Warm | B – Light | C – Dark |
|---|---|---|---|
| 1 Floor | Travertine, honed | Pale limestone | Dark grey basalt |
| 2–4 Walls | Warm oak panels | Limestone slabs | Smoked walnut |
| 8 Armchairs | Cognac leather | Cream bouclé | Charcoal velvet |

Draw a quick swatch board locally (colour chips + names per scheme) so the
user can judge before spending credits. Ask the user to approve or edit the
schemes (they can type their own).

## 3. Generate

- One job per option with `generate_image_batch`, same settings for all
  (default model, same resolution and ratio, same seed-free prompt base).
- Base image: the approved render (edit mode, `edits.md`), so geometry,
  light and camera are identical and only the materials differ.
- Prompt: "Change ONLY these surfaces: <list with the option's materials>.
  KEEP EVERYTHING ELSE EXACTLY THE SAME." For precise results use the
  surface masks from `seg/surfaces/` (role `mask`), one surface group at a time.
- Wait for all jobs, then show them together with `show_generation_by_ids`,
  in order A, B, C.

## 4. Comparison sheet

If finished renders can be downloaded (CDN domain allowed), build a
side-by-side sheet: the three images labelled A / B / C with the material
table under each, and offer it as a page or a slide for the client. If not,
show the three in the gallery and give the material table in the reply.

## 5. After the choice

Save the chosen scheme's materials to the scene card; it becomes the
approved version for all other views of the project.
