# SketchUp guide for arch-render

Use when the user says the view comes from SketchUp (or sends a .skp).
Show only the steps the user needs, in their language. Menu names can
differ slightly between SketchUp versions; if the user can't find an item,
ask for a screenshot rather than guessing.

## Typical input

A SketchUp viewport (styles with edges, flat or textured faces, no GI) is a
**CAD/3D viewport → render mode**. A V-Ray/Enscape/Twinmotion image from
SketchUp is a **render → enhance mode**.

## Viewpoint anchor

Ask the user to save the camera as a **Scene** (Scenes panel → add scene,
e.g. `R01_lounge`). Every export and pass comes from that scene, so images
line up and later revisions match.

## High-resolution export

1. Pick the saved scene.
2. **File → Export → 2D Graphic…**, choose **PNG**.
3. **Options…**: untick "Use view size", set **width 3000 px** (height
   follows the view ratio), turn **anti-aliasing on**.
4. Export and send the PNG as a file (on WhatsApp/Telegram send it as a
   document, not a photo).

## Useful passes (same scene, same size)

Change the style, export again with the same settings:
- **Shaded with textures** (main image).
- **Hidden line** style: edges only, pins the geometry.
- **Monochrome** or a flat-colour style per material: clean material areas
  for the surface overlay.
- Quick depth hint: the **Fog** setting (white fog, adjusted distance) gives
  a rough depth-like image. Optional.

## 3D export for exact depth (depends on the SketchUp plan)

- Pro / Studio: IFC, glTF/GLB or OBJ export (File → Export → 3D Model).
- Go: OBJ is available.
- SketchUp Free (browser): STL only. That still works for depth (no
  materials needed).
Camera for the depth tool: give the camera position, target and field of
view (Camera → Field of View) or use a preset camera.
