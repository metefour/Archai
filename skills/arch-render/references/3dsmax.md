# 3ds Max guide for arch-render

Use when the user says the view comes from 3ds Max (or the file is .max).
Show only the steps the user needs, in their language.

## Typical input

A viewport screenshot (flat or default shading, no GI, plain grey/white
outside the windows). That is a **CAD/3D viewport → render mode**. A
finished V-Ray/Corona frame from 3ds Max is a **render → enhance mode**.

## High-resolution export (when the image is under 1500 px)

Viewport screenshots are limited to the screen size, so render the view out:

1. Open **Render Setup** (F10).
2. **Common** tab → **Output Size**: set e.g. **2000 × 3000** (portrait) or
   **3000 × 1688** (landscape). Keep the same aspect as the viewport.
3. Choose the renderer the user already has. Any is fine, because the AI
   does the realism: a fast/low-quality setting is enough; we need clean
   geometry, not a final render.
4. Render the active camera view, then **Save Image** (disk icon in the
   frame window) as **PNG**.
5. Send the PNG as a file. If sending by WhatsApp/Telegram, send it as a
   **document/file**, not as a photo, or it gets compressed.

## Viewpoint anchor

Ask the user to create a **camera** (or use the existing one) and render
every pass from that camera, so the shaded image, any line pass and later
revisions line up.

## Optional passes

- Edges / hidden-line style render from the same camera.
- Material ID / object colour pass (flat colours per material, no lighting):
  render elements such as a Material ID or similar element, if their
  renderer offers it.
- Z-depth render element, if available: gives an exact depth map.

## 3D export for exact depth

File → Export → FBX or OBJ (Export Selected for only the relevant part).
Camera values for the depth tool: camera position, target and FOV from the
camera's properties.
