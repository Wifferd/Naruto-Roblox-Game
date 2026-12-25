# Mist village kit (v1, 2026-12-25)

Ten reusable models and two effects scripts for the mist village. They fit any canal layout, so they don't decide the
plan. That still comes from the survey and layout in brief 12. Importing them is brief 13.

- **Models:** `assets/blender/mist_kit/<Name>/`: mesh, collision file, reference sheet and `report.json`
- **Scripts:** `src/mist_village/`. **Tests:** `tests/run_mist_tests.py`
- **Source:** `tools/blender/build_mist_kit.py`

**Status: modelled in Blender and tested outside Roblox. Nothing has been imported or run in Studio.**

## The look

- **Shape:** round, stacked houses with tiled rain skirts. The leaf village is square and gabled, so the outlines differ at a
  glance.
- **Colours:** pale weathered plaster, slate-blue tile, dark driftwood, sea green. Amber windows and lamps are the only warm
  accent, so they lead players through the haze.
- **Rain and water everywhere:** drain pipes into barrels, rain bowls on the roofs, hoods over the windows, worn canal piles.
- **Same game:** same brushed palette method, dark trim, chunky shapes and door sizes as the leaf village.
- **Original:** there is no emblem yet. Name boards are blank until you choose a village name and mark.

## Models

| Model | Size X × Y × Z (studs) | Triangles | Collision solids |
|---|---|---|---|
| `Mist_Canal_Bridge` | 49.5 × 18.7 × 24.8 | 6,804 | 40 |
| `Mist_Canal_Steps` | 24.1 × 10.8 × 13.4 | 1,996 | 7 |
| `Mist_Canal_Wall` | 24.0 × 5.2 × 12.2 | 1,678 | 5 |
| `Mist_Harbour_Lamp` | 6.9 × 3.5 × 16.9 | 504 | 2 |
| `Mist_Jetty` | 13.8 × 23.9 × 12.8 | 1,700 | 5 |
| `Mist_Net_Rack` | 14.8 × 8.2 × 10.1 | 1,776 | 3 |
| `Mist_Rope_Walk` | 30.8 × 7.6 × 6.9 | 1,332 | 12 |
| `Mist_Round_House_Low` | 42.6 × 42.5 × 21.9 | 4,938 | 55 |
| `Mist_Round_House_Tall` | 37.8 × 37.8 × 53.9 | 10,540 | 115 |
| `Mist_Sampan` | 7.2 × 24.4 × 8.2 | 1,540 | 12 |

- **Houses:** the ground floors are open, empty rooms about 24 and 28 studs across. Upper storeys are shells. Every roof can
  be run on, 33° at the steepest.
- **Canal wall and steps:** both are 24 studs long and swap freely. Ground is at 0, water at −4 and the canal bed at −10.
- **Bridge:** for canals up to 28 wide. A gap 12 wide and 5 above the water is kept clear for boats.
- **Jetty:** repeats every 24 studs. **Rope walk:** joins two roofs about 24 studs apart at the same height.

## Scripts

| File | Goes in Studio | Does |
|---|---|---|
| `MistConfig.luau` | `ReplicatedStorage.NLO_MistVillage.MistConfig` (ModuleScript) | All settings |
| `MistMath.luau` | `ReplicatedStorage.NLO_MistVillage.MistMath` (ModuleScript) | Distance, rate and boat calculations |
| `MistVillage.client.luau` | `StarterPlayer.StarterPlayerScripts.NLO_MistVillage` (LocalScript) | Runs the mist and the boats |

They work by tags, so placing something is enough to switch it on:

- **`NLO_MistBank`** on an invisible, anchored part: fills that area with drifting mist. Only the nearest 8 run (4 on touch
  devices).
- **`NLO_MistBoat`** on a boat's visible model: makes it rock gently. It stays still for players who use reduced motion.

The scripts don't touch Lighting, Atmosphere, the camera or any shared setting. They send nothing to the server.

## What was checked

| Check | Result |
|---|---|
| Closed surfaces, nothing floating, no flickering faces, triangle budgets | 10 of 10 models |
| Doors clear and walkable in, in mesh and collision | 2 of 2 houses |
| Walking routes: bridge (middle and edge), wall, steps, jetty, rope walk | all pass |
| Boat gap under the bridge | clear |
| Tall house roofs solid under the tiles | 7 of 18,268 samples missed. Collision runs about 0.4 studs past the eaves, so nobody falls through the edge |
| Exported files match their reports | 10 of 10 |
| Script types against Roblox's published API list | no errors |
| Script logic against stand-in objects | 14 of 14 tests |
| Look of the mist, import scale, facing, phone performance | **not done, needs Studio** |

## Not made yet, on purpose

The leader's tower, the entrance gate and any district landmark depend on the layout and on what already stands in Studio.
