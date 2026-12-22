# Brief 10: Academy, Library and Hospital

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** Studio connected. The meshes are finished: `assets/blender/buildings/`. Replaces the Academy, Library and
Hospital items in brief 01.

**Load skills:** `nlo-style`, `roblox-building`, `nlo-blender-mcp`, `roblox-performance`.

**Read:** `docs/NLO-landmark-buildings.md`, `docs/NLO-map-layout.md` (Landmarks, Interiors added).

## Goal

The three buildings are swapped for the new shells, with their interiors, paths and courtyard working as before.

## Phase 1: survey (read-only)

For each old building in `Administrative_District`, record the pivot, facing, floor height, doorway positions, the full
list of interior furniture and lamps, scripts, tags, and everything within 20 studs. For the Academy, also record the
positions of `Courtyard_Tree` and `Rope_Swing`. **Both stay where they are.**

## Phase 2: prove the Library first (it is the smallest)

1. Import `Library_v1.glb`. It must measure 65.44 × 50.96 × 63.81 studs (X, Y, Z). If not, fix the import scale once and
   use it for all six files.
2. Import `Library_Collision_v1.glb` with the same settings. It must line up with the building. Check a wall corner, a
   porch post and the ridge. The two files have different bounds, so centring one on the other is wrong. If the import
   doesn't keep the shared origin, move the collision model's box centre from the building's box centre by:

   | Building | Sideways, to the building's right as you face it | Up | Toward the front |
   |---|---|---|---|
   | Academy | −0.62 | −1.51 | +0.48 |
   | Library | +0.20 | −0.62 | +0.96 |
   | Hospital | −0.01 | −2.07 | −0.69 |

3. Check that the front faces the right way, there are 7 mesh parts, and the palette texture is there.
4. Set it up as in the spec doc. Place it next to a finished street shop and compare colour and roughness before going on.

## Phase 3: swap each building

1. Place the new shell so its **back wall** lines up with the old back wall and its main door faces the same way. The old
   centres are Academy (−260, −680), Library (250, −650), Hospital (250, −260).
2. The Academy porch reaches about 18 studs forward of the hall. If it comes within 6 studs of the tree trunk or the
   swing's arc, move the building north, never the tree.
3. The Hospital's eaves are about 6 studs wider than the old record. Keep them clear of the ring road.
4. The floor is at 1.8 studs. Move the old furniture into the rooms listed in the spec, and raise or lower it to that floor.
5. Keep the walk-through curtains only if they still fit; the new doors already have a short one.
6. Add interior lamps as before. The rooms are dark without them.
7. Move the old shell to `ServerStorage.NLO_Archive`. Don't delete it.
8. Copy `LevelOfDetail = StreamingMesh` from the old Academy, and use it for the other two if they pop in from the plaza.

## Phase 4: check

- Eye height from the avenue, the plaza and a rooftop, at midday and dusk.
- Pathfinding from the gate reaches all six rooms.
- Roof-to-roof jumps still work, and the roof edges feel solid. The outermost tile edge has no collision by design.
- Triangles and frame time near the Hospital (53,294 triangles) against the old version. If it costs too much on a phone,
  lower `RenderFidelity` on `Timber` first.
- `nlo-art-director` on each building, then `nlo-qa-tester` on all three.

## Done when

Both agents pass them, the interiors work, and the place is saved. Document it in `docs/NLO-refine-pass.md` under
"Landmark buildings pass", and correct the grades in `docs/NLO-model-audit.md`.
