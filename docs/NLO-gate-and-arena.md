# Main Gate and Exam Arena in Blender (v1, 2026-12-22)

Full replacement meshes for two structures graded B in `docs/NLO-model-audit.md`. Placing them is brief 11.

- **Meshes and collision:** `assets/blender/landmarks/<Name>/`, each `<Module>_v1.glb` with a `<Module>_Collision_v1.glb`
- **Reference sheets:** `<Name>_sheet.jpg`. **Numbers and turn angles:** `report.json`
- **Source:** `tools/blender/build_landmark_grounds.py`, with the large and curved parts in `nlo_grand.py`

**Status: modelled and checked in Blender only. Not yet imported into Roblox Studio.**

## Main Gate

The first thing every player sees, so it reads from both sides: the outside greets arrivals, the inside faces the spawn.

- **Shape:** eight round red columns on stone feet, stone and plaster piers, two curved terracotta roofs, and a bell-shaped
  gable over the opening on each face. The gable holds the village emblem.
- **New places to go:** a guard room in each pier (doors on the passage side) and a lookout with a walk-round gallery at
  59.6 studs. The gate has no stairs, so the gallery is a jump or wall-run goal.
- **Kept from the old gate:** 75-stud clear road, 120-stud width at the wall, ridge at about 99, leaves open inward,
  crimson banners and giant lanterns.
- **Headroom:** 24 studs across the full road, 38.5 between the lanterns.

| Size X × Y × Z | Triangles | Mesh parts | Collision solids |
|---|---|---|---|
| 143.3 × 82.1 × 99.0 (eaves and open leaves included) | 52,144 | 7, largest 17,964 | 96 |

## Exam Arena

- **Outside:** battered stone base, plaster band, slatted windows that glow at night, tiled buttresses and one continuous
  slate roof that follows the circle.
- **Entrances:** two tiled gatehouses with a bell-gable porch, iron-banded doors, the tunnel to the ring, and stairs from the
  tunnel to the seats. An examiners' box with a table and three seats sits over each tunnel mouth.
- **Stands:** four rows at 6, 12.65, 19.3 and 26 studs. The lower three have benches, and the top one is a covered gallery
  that runs round each half and through both gatehouses. Every bay has its own stair.
- **Kept from the old arena:** packed-earth floor, fight ring and emblem inlay (nothing in the new model is inside radius
  100), ring wall at 102, rows from 104 to 151. The tunnel walkway is 21.6 wide.

**It is modular.** Each file is modelled where it stands at the front of a circle round the origin. Clone it and turn the
clone about the arena centre:

| Module | Copies | Turns (degrees, counter-clockwise from above) | Triangles each | Largest mesh |
|---|---|---|---|---|
| `Arena_Gatehouse` | 2 | 0, 180 | 24,708 | 6,580 |
| `Arena_Bay` | 20 | 22.5 to 157.5 and 202.5 to 337.5, every 15 | 4,092 | 1,260 |
| `Arena_Mast` | 4 | 45, 135, 225, 315 | 1,830 | 1,522 |

Placed total: 138,576 triangles from only 18 different meshes, so Roblox can reuse them and skip bays that are off screen.

**Larger footprint than before:** 327 across the eaves (the old one was 310) and 359 from porch to porch.

## Setup in Studio

Same hierarchy, palette and mesh settings as `docs/NLO-landmark-buildings.md`: parts split by material, `_Glow` tagged
`NLO_NightGlow`, visible meshes without collision, collision solids invisible with Hull fidelity.

## What was checked

| Check | Result |
|---|---|
| Closed surfaces, no zero-area faces, every piece connected | 4 of 4 modules |
| No mesh over 20,000 triangles | 4 of 4 |
| No faces lying on each other | none found (0.4-stud grid on the gate, 0.62 on the arena) |
| Road, guard room doors, tunnel and tunnel stair clear, in mesh and collision | all clear |
| Walking routes on the collision: 6 in the gate, 5 in the arena | all pass |
| Arena ring closes with no missing bay | yes |
| Fight floor untouched inside radius 100 | yes |
| Roof collision against the visible roof | half the samples within 0.42 studs (gate), 0.28 (arena) |
| Exported files: size, triangle count, normals, UVs, one texture | 4 of 4 |
| Studio import, scale, facing, wall join, lighting, phone performance | **not done** |

- The arena checks ran on one gatehouse and its neighbours. The other bays are exact copies. Routes ran on the full ring.
- The end faces between arena modules touch by design. They are hidden once both neighbours are placed.
- **Eave edges:** 2.5% of the gate's roof samples and 1% of the arena's have no close collision. These are outer tile edges
  and corner tips.
- **Steepest walkable roof:** 55° on the gate, 51° on the arena.
