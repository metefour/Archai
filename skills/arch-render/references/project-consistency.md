# Same project, many rooms: keeping one look

When a new view belongs to a project that already has an approved render
(ask: "Is this the same project as <previous view>?"):

1. **Reuse the scene card settings**: look, camera preset, output resolution
   and ratio, shared materials (e.g. the same floor stone across rooms).
   Ask only what is new for this room (light if different, room-specific
   materials such as wall panels).
2. **Pass the approved render as a second reference image** after the new
   view, and name the roles in the prompt:
   - "Image 1 is the view to render. Keep its geometry exactly."
   - "Image 2 is an approved render of the same building: use it ONLY for
     photographic style, colour grading and <shared materials>. Never copy
     its geometry, objects or layout."
3. Add "matching the grading of image 2" to the look block.
4. After approval, add this room's render and materials to the scene card,
   so later views can reference it as well.

Tested Dec 2026: lobby (3ds Max) → meeting room (3ds Max), same project,
Nano Banana 3 with the lobby render as image 2.
