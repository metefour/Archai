# Edits after a render (material swaps and fixes)

When the user wants to change one thing in an approved render ("change brick
material", "make the glass darker", "remove the plant"), do not re-render
from the CAD view. Edit the approved render so everything else stays the same.

## Workflow

1. **Clarify the change** if it is open-ended. For a material swap, offer 3–4
   concrete options with a short description (e.g. dark charcoal brick,
   whitewashed brick, sand/beige brick, reclaimed brick) and ask which
   render to edit if there are several candidates.
2. **Edit with the default model** (Nano Banana 3), passing the approved
   render's job id as the first `image_references` item.
3. **Prompt pattern:**
   - "Edit this image. Change ONLY <element> from <old> to <new>: <full
     material description: colour range, variation, finish, joints/pattern,
     weathering>."
   - "KEEP EVERYTHING ELSE EXACTLY THE SAME: <list geometry, camera, other
     materials, setting, light, grading>. Do not add or remove anything."
   - One line on how the existing light should fall on the new material.
   - The same look/camera block the original render used (from the scene card).
4. **If the edit leaks** into other areas (other materials or the background
   change), redo it as a masked edit: build a mask of the element (white =
   change, black = keep) and pass it with role `mask`.
5. **Update the scene card**: the new material replaces the old one for every
   later view of the same building, and the edited render becomes the new
   approved reference.
6. Run the drift check and anti-CG check on the edit as on any render.
