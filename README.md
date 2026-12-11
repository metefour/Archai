# ArchAI: AI architectural renders that keep your design

ArchAI is a Claude plugin that turns what you modelled into renders a client
believes are photographs, without changing the design. Camera, geometry,
openings and layout come from your view; the AI adds materials, light,
context and realism.

## What it does

- **Render mode**: model viewports from **ArchiCAD** (primary), **3ds Max**,
  **SketchUp**, **AutoCAD**, Revit, Rhino, Blender and others.
- **Enhance mode**: make an existing render's materials and light photoreal,
  without touching the design.
- **Plan mode**: rendered plans and elevations (strict), perspectives from
  plans only as labelled concepts.
- **Numbered surfaces first**: the plugin recognises floors, walls, ceilings,
  built-ins and main furniture locally (free), numbers them on your image and
  asks about materials in two short rounds before spending any credits.
- **Image check**: size, clutter and framing are checked automatically, with
  program-specific export steps when an image is too small.
- **Realism looks**: Corona-style render, Unreal cinematic, real-photo looks
  (Canon tilt-shift, iPhone), and a cinematic film-still mode.
- **Edits and options**: change one material, compare material options
  A/B/C, use a photo of your own material sample, match a reference image.
- **Same project, many rooms**: keeps one look across all views.
- **Cinematic close shots**: proposed frames are drawn on your view first;
  you pick which ones and how the camera moves.
- **Geometry check**: compares the render with your view and flags drift.
- **Exact depth**: optional depth, edge and surface maps from IFC, OBJ, STL
  or glTF exports.

## Render engines

1. **Higgsfield (default)**, model Nano Banana 3. Needs the Higgsfield
   connector in Claude and a one-time network setup (the plugin walks you
   through it).
2. **Gemini (on request)**: Claude drives the Gemini website in your Chrome
   through the Claude in Chrome extension, or gives you a copy-and-paste
   pack as a fallback.

## Install

**Claude (claude.ai, desktop, Cowork)**: install the plugin from the
directory once it is listed, or download the skill folder
`skills/arch-render` as a zip and upload it under Customize → Skills.

**Claude Code**:
```
claude plugin marketplace add metefour/Archai
claude plugin install archai@archai-marketplace
```

## Requirements

- Claude with code execution (skills).
- Higgsfield connector, or a Gemini account plus the Claude in Chrome
  extension.
- The local scripts use Python with OpenCV and NumPy; the optional depth tool
  also needs `trimesh`, `embreex` and `ifcopenshell` (installed on demand).

## Usage

Send a model view and say what you want, e.g. "render this ArchiCAD view",
"make this render more realistic", "show three material options",
"make a cinematic close shot". The plugin asks the rest.

## License

MIT, see `LICENSE`.
