# AutoCAD guide for arch-render

Use when the user says the drawing comes from AutoCAD (or sends a
.dwg/.dxf). Most AutoCAD input is **2D** (plans, elevations, sections):
use `plan-mode.md`. A 3D AutoCAD model in a visual style is a viewport →
render mode.

## 2D: export a clean, large image

1. Turn off layers that shouldn't show (dimensions, text, hatch clutter,
   grid) unless the user wants them in the result.
2. **PLOT** (Ctrl+P), printer **"PublishToWeb PNG.pc3"**.
3. Paper size: choose or create a large pixel size, e.g. **3000 × 2000**
   (custom sizes can be added in the plotter's properties).
4. Plot area: **Window** around the drawing, "Fit to paper", centred,
   plot style monochrome or as designed.
5. Save the PNG and send it as a file.
A PDF export is also fine: the skill can convert it to an image.

## 3D models

1. Set the view (named view via VIEW so it can be repeated).
2. Visual style: **Realistic** or **Conceptual** for the main image,
   **Hidden** for a line pass (VSCURRENT / visual styles control).
3. Export a high-resolution image (RENDER to file, or plot the viewport as
   above), same view and size for every pass.
4. Exact depth: **FBXEXPORT** to FBX (or an OBJ/STL export if available)
   for the depth tool, plus the view's camera values.

## Viewpoint anchor

Named views keep plans framed identically between revisions; for 3D,
save the camera as a named view and export every pass from it.
