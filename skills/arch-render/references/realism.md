# Realism module (always on)

Every render goes for photographic super-realism by default. The goal is an
image that a viewer believes was rendered in Corona / Unreal Engine 5 or
photographed with a real camera, not "AI art". Build every prompt from the
four layers below, then run the anti-CG check.

Brand and engine names are used only as style descriptors in prompts.

## Layer 1: Render-engine look (pick one, default Corona)

| Preset | Use for | Prompt block |
|---|---|---|
| **Corona (default)** | Arch-viz stills, interiors, exteriors | "physically based render in the style of Corona Renderer, unbiased global illumination, soft realistic light bounce, accurate material reflectance, filmic tone mapping, subtle glare and bloom on light sources, high dynamic range, ultra-detailed textures" |
| **Unreal Engine 5** | Cinematic, moody, atmospheric scenes | "Unreal Engine 5 path-traced render, Lumen global illumination, volumetric fog and light shafts, cinematic contrast, Nanite-level geometric detail, physically accurate reflections" |
| **Cinematic film still** | "Most cinematic" requests; done as an edit of the approved render (render as image 1, model view as image 2 for geometry), changing only light and mood | "like a frame from a high-end feature film shot on an ARRI Alexa with anamorphic lenses: balanced warm amber versus cool blue colour contrast, gentle highlight bloom around light sources, subtle horizontal anamorphic flares only from the brightest lights, soft atmospheric depth, rich natural shadows, fine film grain, straight verticals, no oversaturation". Ask the mood first: blue hour with lights on (recommended), golden hour drama, or night arrival. Tested Dec 2026 on the Baku Yacht Club entrance (blue hour, damp plaza reflections) |
| **V-Ray / Enscape-clean** | Bright client presentations | "clean V-Ray style render, neutral white balance, crisp shadows, bright even exposure, magazine-ready" |

## Layer 2: Camera emulation (pick one, default Canon architectural)

The camera preset changes the **look** (color science, lens character,
grain, depth of field), never the user's geometry or viewpoint.

| Preset | Prompt block | Notes |
|---|---|---|
| **Canon architectural (default)** | "shot on Canon EOS R5 with Canon TS-E 24mm f/3.5L tilt-shift lens, f/8, ISO 100, tripod, perfectly straight verticals, natural Canon color science, exposure-bracketed HDR, crisp edge-to-edge sharpness" | Standard for professional arch photos |
| **Canon editorial interior** | "Canon EOS R5, RF 15-35mm f/2.8 at 20mm, f/5.6, ISO 200, soft window light, balanced interior and exterior exposure" | Interiors |
| **iPhone (real-life / social)** | "photo taken on iPhone 16 Pro main camera, 24mm, Smart HDR, natural smartphone processing, slight sharpening, deep depth of field, handheld, authentic everyday look" | For "real photo" feel, Instagram, client WhatsApp previews |
| **Drone** | "shot on DJI Mavic 3 Pro Hasselblad camera, 24mm, f/5.6, aerial architectural photography" | Aerial views |
| **Film / editorial** | "Fujifilm GFX 100 II, 32-64mm, medium format, gentle film-like color, fine grain" | Premium magazine look |

## Layer 3: Real-world imperfection (always add, scaled to the scene)

CG looks fake because it is too clean. Add, matched to material and age:
- Brick: slight colour variation between bricks, uneven mortar, faint dirt
  and splash marks near the ground, subtle efflorescence.
- Timber: grain variation, weathering on horizontal ledges, darker water
  marks at joints.
- Glass: real reflections with depth (sky, trees, opposite objects), slight
  dust, interior visible but darker than outside in daylight.
- Ground: irregular edges, leaves, small stones, moss, tyre or foot wear on paths.
- Vegetation: varied species and sizes, imperfect natural shapes, never
  mirrored or copy-pasted.
- Light: interior light spill on the ground at dusk, soft contact shadows,
  correct light falloff.

## Layer 4: Photographic finishing

"subtle sensor grain, very slight vignetting, natural lens flare only from
real light sources, true-to-life white balance, no oversaturation, no
plastic sheen, no AI smoothing".

## Anti-CG check (run on every result before showing it as final)

Reject or fix with an edit pass if any of these show:
1. Plastic or waxy surfaces, uniform textures with no variation.
2. Oversaturated sky or HDR halos around the building.
3. Blown-out interior lights at dusk (lamps must have detail).
4. Symmetric or cloned trees, melted plants, nonsense details.
5. Wrong scale: furniture, doors, plants or people too big or small.
6. Bent verticals (with the Canon tilt-shift preset they must be straight).
7. Light direction that doesn't match shadows and reflections.

Tell the user which items passed and fix the failures before delivering.

## Asking the user

In the scene questionnaire, ask once: "Which look: Corona render (default),
Unreal cinematic, or a real photo (Canon or iPhone)?" Save the answer in the
scene card so every view of the same project uses the same look.
