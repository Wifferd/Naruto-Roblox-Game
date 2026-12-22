# Academy, Library and Hospital in Blender (v1, 2026-12-22)

Full replacement shells for the three buildings graded C in `docs/NLO-model-audit.md`. Placing them is brief 10.

- **Meshes:** `assets/blender/buildings/<Name>/<Name>_v1.glb`
- **Collision:** `<Name>_Collision_v1.glb` in the same folder
- **Reference sheets** (front, side, back, three-quarter, player's view, dusk): `<Name>_sheet.jpg`
- **Numbers** (size, triangles, rooms, doorways, tests): `report.json`
- **Source:** `tools/blender/build_landmark_buildings.py`, with the shared parts in `nlo_arch.py` and `nlo_kit.py`

**Status: modelled and checked in Blender only. Not yet imported into Roblox Studio.**

## The designs

| | Ninja Academy | Library | Hospital |
|---|---|---|---|
| Idea | A school you can hear: bell turret on the ridge, porch open to the courtyard | A fireproof scroll store with a light on top | A healing house folded round a herb garden |
| Shape | Two-storey hall, hip-and-gable roof, lower dojo wing on the east | Tall white storehouse, low timber reading room on the east | Three-storey centre between two two-storey wings |
| Roof | Terracotta | Slate | Sage |
| Walls | Plaster, dark timber, board dado | Thick white plaster on a slate lattice base | White plaster, honey timber, board dado |
| What marks it | Village emblem on the porch gable, red posts and lanterns | Vault doors folded open, carved scroll sign, glowing roof lantern | Gourd sign (a medicine flask), linen on the balcony |
| Size, X × Y × Z | 135.5 × 60.5 × 71.7 | 65.4 × 51.0 × 63.8 | 101.3 × 58.5 × 74.6 |
| Triangles | 39,482 | 25,700 | 53,294 |
| Mesh parts | 7, largest 13,420 | 7, largest 6,252 | 7, largest 15,756 |
| Collision solids | 84 | 48 | 125 |

Sizes include eaves, steps and planting. The old records are: Academy 130 × 95 with its courtyard, Library 65 × 55,
Hospital 95 × 85. So the Library is about 9 studs deeper and the Hospital's eaves are about 6 wider. The Hospital is over
the usual hero weight because it is three joined buildings; brief 10 measures it before it is kept.

The emblem (three pale peaks under a crimson sun) and the gourd are original to NLO. There is no leaf symbol and no red
cross, which is a protected sign. The scroll sign has painted strokes, not writing.

## Ground floors

All floors are at 1.8 studs, reached by three steps with a smooth hidden ramp. Every doorway has a clear way at least 9.6
wide and 12 tall. Rooms are empty, so the furniture already in Studio can move in. Upper floors are shells, as today.

Positions are in Blender: +X is east and +Y is north when the building faces south.

| Building | Room | X | Y | Ceiling | Meant for |
|---|---|---|---|---|---|
| Academy | Classroom hall | −59 to 31 | −12 to 28 | 14.4 | Blackboard, 12 desks, teacher's desk |
| Academy | Dojo | 33 to 61 | −19 to 27 | 14.4 | Mats, practice posts, staff rack |
| Library | Scroll store | −25 to 7 | −15 to 23 | 14.4 | Shelf stacks, front desk |
| Library | Reading room | 9 to 28 | −10 to 20 | 12.3 | Four reading tables |
| Hospital | Reception | −20 to 20 | −7 to 33 | 14.4 | Desk, waiting benches, cabinets |
| Hospital | West and east wards | ±22 to ±44 | −27 to 33 | 14.4 | 7 beds each |

Doorways: Academy main (−14, −13), dojo (47, −20), hall to dojo (32, 8). Library main (−9, −16), store to reading room
(8, 4.5). Hospital main (0, −8), one into each ward (±21, 13).

## Model hierarchy in Studio

```
<Building>              Model, pivot at the origin of the file, front = −Z
├─ <Building>_Stone     plinth and steps
├─ <Building>_Timber    posts, beams, boards, floors
├─ <Building>_Plaster   walls and ceilings
├─ <Building>_Roof      tiles
├─ <Building>_Trim      ridges, eaves, red posts
├─ <Building>_Details   signs, cloth, plants, metal
├─ <Building>_Glow      paper windows and lanterns: CastShadow off, tag NLO_NightGlow
└─ Collision            Col_01…: Transparency 1, CollisionFidelity Hull, CanCollide and CanQuery on
```

- All visible meshes: Anchored, CanCollide, CanTouch and CanQuery off, `RenderFidelity` Automatic.
- One 512 × 512 palette (`NLO_Buildings_Palette.png`): the kit's 20 colours plus sage, pale wood, plaster shade and leaf
  gold. Roughness 0.92, no metal.
- Walls are separate from roofs and timber, so any part can take an NLO painted MaterialVariant instead of the palette.

## What was checked

| Check | Result |
|---|---|
| Closed surfaces, no zero-area faces | 3 of 3 |
| Every piece touches another and reaches the ground | 3 of 3 |
| No daylight between walls and roofs | gaps found in close-ups, closed with wall plates and fitted gables |
| No mesh over 20,000 triangles | 3 of 3 |
| Doorways clear, in the mesh and in the collision | 8 of 8 |
| Nothing hanging into the rooms | 6 of 6 rooms |
| No faces lying on each other (these flicker) | none found on a 0.31-stud grid |
| Roof collision against the visible roof | half the samples within 0.3 studs, 95% of matched ones within 1.1 |
| Exported file: size, triangle count, normals, UVs, one texture | 3 of 3 |
| Studio import, scale, facing, interiors, lighting, phone performance | **not done** |

- **Eave edges:** about 2–4% of the roof samples have no collision close under them. These are the outermost tile edges and
  lifted corner tips, so a player standing on the very edge can slip off.
- **Slopes:** the steepest walkable surface is 47° (Library roof). The other two stay under 40°.

## Changed in the village kit at the same time

The new checks were run on the 15 earlier props too, and they found real faults that the first pass had missed:

- `Fire_Watch_Tower` and `Lantern_Post`: the roof sat just above its supports without touching. Both now rest on them.
- 9 props had small overlapping faces that would have flickered: the tower, shrine, water tank, handcart, dummy, target,
  pond bridge, supply stack and tea bench. Moved apart.

Import the current files, not copies saved before this change.
