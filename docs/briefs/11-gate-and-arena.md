# Brief 11: Main Gate and Exam Arena

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** Studio connected. The meshes are finished: `assets/blender/landmarks/`. Replaces items 1 and 4 in brief 01.

**Load skills:** `nlo-style`, `roblox-building`, `nlo-blender-mcp`, `roblox-performance`.

**Read:** `docs/NLO-gate-and-arena.md`, `docs/NLO-map-layout.md` (Landmarks, Perimeter wall, arena rows).

## Goal

Both structures are swapped, the wall still closes, and the spawn, road and fight floor work as before.

## Phase 1: survey (read-only)

- **Gate:** pivot, both faces, wall ends and thickness at x = ±60, everything between z = 945 and 1035, scripts and tags.
- **Arena:** the exact centre (the records say both x = −450 and −443), scripts, tags, the fight-ring curb, the emblem
  inlay, and everything within 185 studs of the centre. The new porches reach 180 studs out along the entrance line, and
  the eaves reach 164.

If anything important stands in the larger footprint, stop and report it before moving it.

## Phase 2: import

1. Import `Main_Gate_v1.glb`. It must measure 143.27 × 82.09 × 99.04 studs (X, Y, Z in Blender). If not, fix the import scale
   once and use it for all eight files.
2. Each file has a shared origin that the import may drop. The table gives the box centres measured from that origin, as
   (to the right as you face the front, up, toward the front):

   | Module | Building | Collision |
   |---|---|---|
   | `Main_Gate` | (0, 49.32, −8.71) | (0, 47.67, −9.35) |
   | `Arena_Gatehouse` | (0, 34.50, 138.86) | (0, 33.14, 138.51) |
   | `Arena_Bay` | (−1.68, 24.70, 132.42) | (−1.29, 24.12, 132.55) |
   | `Arena_Mast` | (1.83, 70.85, 148.00) | (0, 68.00, 148.00) |

   Set each model's pivot to that origin before cloning. For the arena this is the **arena centre at floor level**.
3. Check one column, one doorway and one ridge: collision and mesh must line up.

## Phase 3: gate

1. Place the origin at (0, ground, 1000), front facing **south** (+Z), away from the spawn.
2. The 43-stud wall cap must die into the piers on both sides. Extend the wall if there is a gap. Watch the tie beam: its gold
   ends reach x = ±65, 16 studs in front of and behind the centre line, 41 to 45 studs up.
3. The open leaves reach 50 studs inside the wall at x = ±39. Keep them clear of the spawn and roadside props.
4. Keep the four stone lanterns on the approach. Archive the old gate, its dressing and the four bracket lanterns on its
   posts. Add lights inside the four giant lanterns.

## Phase 4: arena

1. Place one gatehouse with its front facing **east**, toward the branch road at Z = 700.
2. Clone and turn about the centre by the angles in `report.json`. Clone, don't re-import, so the meshes are shared.
3. Keep the terrain floor, the fight-ring curb and the emblem inlay. Archive the old walls, stands, tunnels, roof and masts.
4. Re-hang the two crossing lantern lines between opposite masts, at about 82 studs. Keep only every sixth one lit.
5. Lay the old cobbles in both tunnels; the new tunnels have no floor of their own. Bring the road up to the porch.
6. Add lamps inside the tunnels, upper halls and gallery.

## Phase 5: check

- Walk the gate, both guard rooms, both tunnels, a tunnel stair to the top row, and the gallery through a gatehouse.
- No light shows between neighbouring bays.
- `LevelOfDetail = StreamingMesh` on both, as on the old ones. The gate must not pop in for a new player.
- Triangles and frame time from the centre of the arena, on a phone. If it costs too much, lower `RenderFidelity` on
  `Arena_Bay_Timber` first.
- `nlo-art-director` on each, then `nlo-qa-tester` on both.

## Done when

Both agents pass them and the place is saved. Move the old versions to `ServerStorage.NLO_Archive`. Document it in
`docs/NLO-refine-pass.md`, and correct the grades in `docs/NLO-model-audit.md`.
