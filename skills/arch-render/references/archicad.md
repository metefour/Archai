# ArchiCAD guide for arch-render

ArchiCAD is the skill's **primary program**, and an ArchiCAD 3D viewpoint is
the main input. Other programs (SketchUp, AutoCAD, others) are supported
through their own guides but are secondary.

**Never assume the program.** First try to identify it from clear evidence:
the user said it, the screenshot shows the program's interface, or the file
type gives it away (.pln/.pla = ArchiCAD, .skp = SketchUp, .dwg/.dxf =
AutoCAD). A clean exported image with no interface does not count as
evidence. If the program is still unclear, ask the user before giving any
program-specific steps: "Which program is this view from: ArchiCAD,
SketchUp, AutoCAD or another?"

Use this guide when the user works in ArchiCAD.

## 0. The viewpoint is the anchor

Every render, pass and variant of a view must come from the **same ArchiCAD
viewpoint**, so geometry, depth and the drift check line up.

Ask the user to lock the viewpoint before exporting:
1. Set up the 3D perspective they want.
2. Save it as a view (Navigator / View Map), named e.g. `R01_tower_forest`,
   so they can return to exactly the same camera for every pass and later
   revisions.
3. Optional, for exact depth with IFC: open the perspective / 3D projection
   settings and send the camera values (camera position, target position,
   view cone angle, camera and target heights). Save them in the scene card.

Never accept passes from different viewpoints for the same view. If two
images don't line up (compare outlines), ask the user to re-export from the
saved view. Show the user only the steps
they need, in their own language. Keep each instruction short and numbered.

## 1. Image quality targets (check every upload automatically)

| Check | Minimum | Ideal |
|---|---|---|
| Long side | 1500 px | 2500–3000 px |
| Format | PNG or high-quality JPG | PNG |
| Clutter | No toolbars, cursor, selection highlights, grid or section-box lines | Clean view only |
| Aspect ratio | Any | 16:9 for exteriors, 3:2 or 16:9 for interiors |

If the image is below the minimum, do not render yet. Tell the user the
current size (for example "1280 × 720 px") and give them the steps in
section 2.

## 2. How to export a high-resolution view

Important: ArchiCAD's *Save As* dialog from the 3D window has no pixel
setting. Its **Options…** button only shows Color and Quality. The saved
image takes the size of the 3D window on screen. So the user must set the
size **before** saving. Use Route A first; it works in all recent versions.

### Route A: PhotoRendering (recommended, any size)

1. Top menu: **Window → Palettes → PhotoRendering Settings**.
2. At the top of the palette there are two small buttons. Click the
   **right one (Size)**.
3. Set **Width: 3000** and **Height: 1688** (16:9). If a lock or
   "proportional" option is on, turn it off so both values can be typed.
4. Click the **left button (Settings)** and choose the **Basic** engine.
   It is fast and looks like the normal 3D window.
5. Click **Render**. A rendering window opens when it is finished.
6. In the rendering window: **File → Save As… → PNG**.
7. Send the PNG.

### Route B: save straight from the 3D window (quick, size limited)

Only use this if the user's screen is large. In ArchiCAD 28 and below, the
3D window's image size is limited by the monitor size.

1. Make the 3D window as large as possible (full screen, largest monitor).
2. Press **Esc** so nothing is selected.
3. **File → Save As… → PNG**. Ignore the Quality slider; PNG is lossless.
4. Check the size. If it is under 1500 px on the long side, switch to Route A.

Note for older versions: some forum answers mention right-clicking the 3D
window tab to set a window size. This option is not present in every
version. Do not send users looking for it; use Route A instead.

## 3. Extra passes (same camera, optional but recommended)

Export these with the **same camera and the same size** as the main image:

- **Hidden line view** (edges only): pins the geometry.
- **Material color map**: use Graphic Overrides to give each material one
  flat color (glass blue, stone beige, metal grey, wood brown), no shadows.

Ask the user to name the files clearly, for example
`view01_shaded.png`, `view01_lines.png`, `view01_materials.png`.

## 4. IFC export (exact depth, no add-on needed)

1. **File → Save As…**
2. Choose **IFC** as the format.
3. Save and send the .ifc file.

If the file is very large, ask the user to export only the relevant stories
or elements.

For the camera, ask the user for the camera position, target and view angle
from the 3D projection settings, or offer preset cameras (street level,
45° aerial, top-down).

## 5. Ask the version once

Ask which ArchiCAD version the user has (Mac: **Archicad → About Archicad**;
Windows: **Help → About Archicad**), because menus differ between versions.
