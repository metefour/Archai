# Reference images from the user ("make it like this")

When the user sends a reference render or photo for a view:

1. **Upload it automatically** like any input (`upload-workflow.md`).
2. **Compare it with the model view** and list the differences in plain
   words: materials (e.g. carpet vs stone floor, wood vs metal shelving,
   object colours), light (dim/bright, warm/cool), grading, framing.
3. **Ask what to take from it** (one question, recommended option first):
   - Mood + materials (recommended): reference light, grading and
     materials; model geometry and camera.
   - Mood only: reference light and grading; the model's own materials.
   - Copy closely: get as near to the reference as possible.
   If the project already has approved renders, also ask whether this view
   should follow the reference or stay consistent with them.
4. **Generate with two images and explicit roles:**
   - "Image 1 = the model view: keep its geometry and camera exactly."
   - "Image 2 = the reference: take <mood / grading / materials> from it."
   - Then a "FROM IMAGE 1 (keep exactly)" list and a "FROM IMAGE 2" list
     naming each material and the light/grading to copy.
   Geometry always comes from the model view, even in "copy closely" mode,
   unless the user explicitly says the reference geometry is correct.
5. Save the chosen reference as a style preset in the scene card (e.g.
   "meeting room – client reference, dark warm sepia") so other views can
   reuse it.

Tested Dec 2026: 3ds Max meeting room + client reference render
(mood + materials taken, geometry kept), Nano Banana 3.
