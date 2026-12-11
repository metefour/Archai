# Step 1 of every viewport: recognise surfaces locally, then ask materials

Do this **before any Higgsfield call**. It is free, takes about 2 seconds,
and makes the material questions clear for the user.

## 1. Recognise areas (no AI service)

```
python3 scripts/segment_regions.py <view.png> <workdir>/seg --k 9 --min 1.0
```
Look at `seg/regions_overlay.png`. The raw colour regions are a first
guess: one material colour can cover several things (e.g. black ceiling and
black chairs), and one object can be split in two.

## 2. Name and fix the regions

Write `spec.json` with one entry per surface worth asking about. Merge raw
regions with `from`, split one with a `box` (pixel rectangle), or draw a
hand-placed outline with `poly` (list of [x, y] points). List furniture
first, then the floor/walls behind it with `subtract` (surface list
positions) so they don't overlap. Use `label` to number surfaces in a
logical order for the user: floor, walls, ceiling, glazing, built-ins, then
furniture.

When colour clustering fails (light, similar greys with gradients, as in
bright lobbies), skip `from` and outline the surfaces with `poly` from
what you see in the image: it is fast and gives clean areas.

Then run:
```
python3 scripts/refine_regions.py <view.png> <workdir>/seg spec.json
```
Check `seg/surfaces_overlay.png` (numbered highlights + legend) and send it
to the user with SendUserFile. The masks in `seg/surfaces/` are reused
later for masked edits of a single surface.

## 3. What to number and ask about

**Ask only about:**
- Floor, walls, ceiling (and any feature wall or column)
- Built-ins: shelving, wall panelling, kitchen, vanity, wardrobes, reception desk
- Main furniture: tables, chairs, sofas, beds, armchairs
- Windows, doors and their frames, glazing, partitions
- Exterior: facade materials, roof, ground/landscape

**Never ask about** (and leave them out of the numbered overlay): screens and
TVs, laptops and devices, books, small decorations, vases, sculptures,
towels and accessories. Render them realistically as modelled, matching
the room's style.

## 4. Questions: first the type, then details for that type

Round 1, per numbered surface: which **type** of material (with a
"same as modelled" option when the model already shows one).
Round 2, follow-up only for what was chosen:

| Type chosen | Follow-up questions |
|---|---|
| Carpet | Loop pile / cut pile / patterned; colour; tiles or broadloom |
| Stone / porcelain tiles | Stone type or look (marble, travertine, concrete look); colour; finish (polished, honed, matte); tile size |
| Wood (floor or panels) | Species/tone (oak, walnut, smoked, natural); pattern (plank, herringbone, chevron); finish (matte, oiled, lacquered) |
| Plaster / paint | Colour; texture (smooth, microcement, limewash) |
| Metal | Finish (black matte, brushed steel, brass, bronze) |
| Fabric / leather | Type (bouclé, linen, velvet, leather); colour |
| Glass | Clear, tinted, fluted, frosted |

Use the AskUserQuestion tool, at most 4 questions per round, and name the
surface number in every question ("Surface 3, FLOOR: …").

If the user skips a question, assume: the material as modelled, or the
material of their reference image if they gave one. List the assumptions
in one line so they can correct them.

## 5. Save to the scene card

Store each surface number, name, chosen material and its mask path. The
render prompt's MATERIALS block is written from this list.
