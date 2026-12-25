# Brief 13: Mist village kit and effects

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** a local session with Studio connected, the mist village place open, and brief 12 finished up to the approved
layout. Phases 1 and 2 below may run earlier as a trial, off to one side of the village.

**Load skills:** `nlo-style`, `roblox-studio-mcp`, `roblox-building`, `roblox-performance`.

**Read:** `docs/NLO-mist-kit.md`.

## Phase 1: import one piece and prove it

1. Import `Mist_Harbour_Lamp_v1.glb` and check its size against the spec. Fix the import scale once, then use it for all.
2. Import each piece with its `_Collision_v1.glb`. If the import drops the shared origin, use this table. Both columns read
   (to the right as you face the front, up, toward the front): the mesh's box centre from the origin, then how far the
   collision's box centre sits from the mesh's.

   | Model | Mesh centre | Collision from mesh |
   |---|---|---|
   | `Mist_Canal_Bridge` | (0, 2.40, 0) | (0, −3.30, 0) |
   | `Mist_Canal_Steps` | (0.03, −3.30, 1.83) | (−0.03, −1.65, −0.13) |
   | `Mist_Canal_Wall` | (0, −3.88, −1.00) | (0, −0.02, −0.12) |
   | `Mist_Harbour_Lamp` | (1.71, 8.46, 0) | (−1.71, −0.96, 0) |
   | `Mist_Jetty` | (0, −3.60, 0) | (0, 0, 0) |
   | `Mist_Net_Rack` | (0, 5.00, 1.23) | (0, −0.50, 0.22) |
   | `Mist_Rope_Walk` | (0, 1.25, 0) | (0, 0.02, 0) |
   | `Mist_Round_House_Low` | (0, 10.97, 0) | (0, −0.02, 0) |
   | `Mist_Round_House_Tall` | (0, 26.95, 0) | (0, −0.05, 0) |
   | `Mist_Sampan` | (0, 3.12, 0) | (0, −2.16, 0) |

3. Set each pivot to its origin: ground level for land pieces, the waterline for the boat.
4. Visible meshes: Anchored, no collision. Collision parts: Transparency 1, Hull fidelity, CanCollide on.
5. Tag each `_Glow` mesh `NLO_NightGlow` with the same attributes as the existing ones, if that script is in this place.
   If it isn't, tell the user. Don't copy it over without asking.

## Phase 2: scripts

1. Create the three scripts from `src/mist_village/` at the paths in the spec, using the Studio tools.
2. Place one bank part (about 60 × 6 × 60, Transparency 1, CanCollide, CanTouch and CanQuery off) and tag it `NLO_MistBank`.
3. Group one boat's visible meshes in their own Model, tag that `NLO_MistBoat`, and leave its collision outside.
4. Test in Play mode only when no other Claude is building. Look for script errors, mist too thick to see enemies through,
   and boats that show daylight or leave their collision behind. Tune in `MistConfig` only.

## Phase 3: place from the approved layout

1. Match canal edges to ground 0, water −4 and bed −10. If the place differs, move the pieces, not the water, and note it.
2. Turn houses so doors face paths. Vary turns, and don't put two of the same house side by side in the same direction.
3. Put lamps where paths turn or meet a bridge. Leave gaps of dim haze between them.
4. Join roofs with rope walks only where both ends are level. Keep other roof gaps at 10 to 25 studs.
5. Archive replaced pieces in `ServerStorage.NLO_Archive`. Never delete.

## Done when

`nlo-art-director` and `nlo-qa-tester` pass it, it runs smoothly on a phone, and the place is saved. Record the results in
`docs/NLO-mist-village.md`.
