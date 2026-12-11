# Other programs (Revit, Rhino, Blender, Vectorworks, Twinmotion, ...)

Use when the program isn't ArchiCAD, 3ds Max, SketchUp or AutoCAD. Ask the
program name and version, then give the generic steps below. If the user
can't find a menu, ask for a screenshot rather than guessing names.

## What the skill needs (same for every program)

1. **A saved camera / view** so every export lines up (named view, camera,
   scene or bookmark, whatever the program calls it).
2. **A high-resolution image of that view**: at least 1500 px on the long
   side, ideally 2500–3000 px, PNG, no interface, no selection highlights.
   Most programs set the size in their image/render export dialog; a quick
   low-quality render at the right size is better than a small screenshot.
3. **Optional passes** from the same camera and size: edges/hidden-line,
   flat material colours, depth (Z-depth / mist) if available.
4. **Optional 3D export for exact depth**: IFC (BIM programs), OBJ, FBX,
   glTF/GLB or STL, plus the camera position, target and field of view.

## Notes per program (general, not exact menus)

- **Revit**: export views as images with a set pixel size; IFC export is
  built in; a saved 3D view is the camera anchor.
- **Rhino**: named views; viewport capture to file with a custom size;
  OBJ/FBX/STL export.
- **Blender**: camera object; render resolution in output properties;
  Mist/Z passes; OBJ/glTF export.
- **Twinmotion / Enscape / Lumion / D5**: their images are usually already
  renders → enhance mode.
