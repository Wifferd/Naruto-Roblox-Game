# NLO deep refine pass (2026-12-04, saved up to v117)

This pass made the world feel alive and anime: animated water, trees, wind, grass, particles, a ramen shop with a
cook NPC, and painted materials. Everything was built in Studio through the MCP. Old versions are kept in
`ServerStorage.NLO_Archive`.

A later night pass (v89 to v99) off-centred the houses, rebuilt the leader office as `Leader_Hall_V3` and polished
the ramen shop. See [Night pass](#night-pass-v89-to-v99) at the end. After that came the rook brazier, the cook's
wrinkles and chin beard, and the smooth waterfall meshes with their motion (v101 to v117).

## Ambience system (client only, look only)

| Piece | Path |
|---|---|
| Tuning | `ReplicatedStorage.NLO_AmbienceConfig` |
| Runtime | `StarterPlayer.StarterPlayerScripts.NLO_Ambience` (LocalScript) |

It works by CollectionService tags, so it streams in and out with StreamingEnabled. Moving parts use
`Workspace:BulkMoveTo` in `PreRender`, and nothing changes on the server.

| Tag | What it does |
|---|---|
| `NLO_Sway` | Foliage sways from its base. `Layer_*` children ride along. Gusts make it lean further |
| `NLO_FallSheet` | Waterfall and stream surfaces. Animated `FlowGui` (bands, streaks, froth crests) plus 3D flow dashes. Since the meshes went in, only the two `Stream_Surface` channels use it |
| `NLO_FallMesh` | The smooth waterfall meshes. Streak textures scroll and foam dashes ride the curved water on every side (see [Waterfall meshes](#waterfall-meshes-v103-to-v117) and [every side](#waterfalls-from-every-side-and-grounded-pool-rocks-v126-to-v133)) |
| `NLO_Fringe` | Waterfall edge columns shiver (all archived with the old sheets) |
| `NLO_Froth` | Froth balls boil (size and position pulses) |
| `NLO_Cloth` | Noren curtains swing about their top edge, more in gusts |
| `NLO_Cook` | Procedural cook animation and greeting bubble (see the ramen shop) |

The script also spawns these, with no tag needed:
- **Wind streaks (reworked 2026-12-04, saved by v144):** long white blades shaped like the grass: wide near the tail, a sharp tip and a gentle bow, 14–26 studs long (`GustLength`).
  - Each glides in a straight line downwind with a slow, even ripple (`GustBow`, `GustRipple`) instead of the old random wander. All of them share the wind's heading, with only a faint spread so they don't look ruled.
  - A blade draws out from its tip, holds at full length for 0.2–0.6 s (`GustHold`), then its tail sweeps away.
  - Sometimes (`GustPairChance` 0.4) a shorter blade rides alongside, like a second brush stroke.
  - Still rare on purpose: one every 1.6–3.6 s (`GustInterval`), at most 6 in the air (`GustMaxActive`).
- **Falling leaves and petals:** coloured by each tree's `LeafColor` attribute. A part with the `NoLeaves` attribute drops none.
- **Pool ripples:** rings at the waterfall pools.
- **Motes:** one emitter follows the camera and changes with the zone.

| Zone | Motes |
|---|---|
| Central Plaza | Golden dust |
| Training Grounds 1–3 | Pollen |
| Blossom Quarter | Pink motes |
| Deep forest | Green and gold glints |
| Elsewhere | Faint pollen |

Turn motes off with `Motes = false`, or thin them with `MoteDensity`.

## Waterfalls

- The jagged side strips were replaced with smooth edge columns (`Fall_Edges`).
- Sheets are opaque and carry the animated `FlowGui`. A SurfaceGui on a transparent part renders faded, so the sheets stay at Transparency 0.
- There are a lip roll, froth clusters, a mist source at the pool, face spray, pool foam and rim stones.
- The V1 streak parts are in `NLO_Archive.Waterfall_Streaks_V1`.
- These sheets were replaced by smooth meshes later the same day; see [Waterfall meshes](#waterfall-meshes-v103-to-v117).

## Trees

- **Every textured tree:** two painted clone layers (`Layer_Crown` and `Layer_Side`). This gives dark-base to light-top depth.
- **Blossom trees (65):** replaced by the layered pink-cloud design. Each has a `Petal_Carpet`, a SurfaceGui of fallen petals.
  - Attribute `Remodel = BlossomV2`.
  - The template is `NLO_Archive.Templates.Blossom_Anime_v2`.
  - The old trees are in `NLO_Archive.Trees_V1`; each keeps its `OrigPath` attribute.
- **Courtyard tree and the 5 shade trees:** the same design in a green palette (`Remodel = GreenV2`).
- **Roof clipping:** 16 trees whose canopy clipped a roof were scaled down around their base.

## Grass

- Terrain Grass is now `#628C3A` and LeafyGrass `#507C38`. These are richer and cooler than the old olive.
- `GrassLength` went from 0.7 to 0.5, for a tidier anime lawn.
- The old values are kept as `Prev_*` attributes on `Workspace.Terrain`.

## Ramen shop: Hoshibi Ramen (星火), Commercial District, main street (76, 0, 330)

The design is original: name, emblem and cook are all our own.

**Structure**
- Charcoal ribbed gable roof, plaster gables and a timber frame.
- Navy noren reading らーめん, with an original bowl-and-steam emblem.
- A name board on the roof, a tall らーめん sign and two red chochin lanterns.

**Kitchen and counter**
- Hinoki counter with six red stools.
- Two stockpots and a noodle boiler, all steaming, plus a fire glow under the pots.
- Toppings trays, bowl stacks and shelves with jars.
- Menu tags: 醤油 味噌 塩 豚骨 辛味 特製.
- A chimney with steam, and a warm hanging lamp.
- Three finished bowls on the counter, steaming (rebuilt in the night pass).

**Cook NPC (`Ramen_Cook`)**
- Built as an R15 rig from a HumanoidDescription. The look is our own: an old ramen master with a towel headband on a bald head, white brows and moustache, round brass glasses, a white jacket with rolled sleeves, a navy apron with a crimson disc, and a ladle. The grandpa look came in the night pass.
- The root is anchored and the joints are kinematic AnimationConstraints, so `NLO_Ambience` drives the `Transform` values on each client:
  - stirring circles over the pot;
  - every 9 s, a noodle-basket flick;
  - the head turns to a nearby player.
- **Speech bubble:** within 24 studs it shows a line from the `Lines` attribute, separated by `|`.
- `ModelStreamingMode = Atomic`, so the rig streams in whole.

The old blocky stall is `NLO_Archive.Ramen_Shop_V1`.

## Particles and props

- **Ember Clan brazier:** remodelled as tiered smooth stone, a crimson collar, a bronze-rimmed iron bowl and glowing coals. It has three emitters: flame core, embers and heat smoke. The old one is `NLO_Archive.Ember_Brazier_V1`.
- **Steam:** on the ramen pots, bowls and chimney.

## Painted materials (the anime material pass)

AI-generated MaterialVariants replace the photographic textures. They are assigned per part inside `NLO_World` only, with no global MaterialService override.

| Base | Variant | Colour lift |
|---|---|---|
| WoodPlanks | `NLO_Anime_WoodPlanks2` | ×1.7 |
| Wood | `NLO_Anime_Wood1` | ×1.7 |
| Slate | `NLO_Anime_Slate1` | ×1.45 |
| ClayRoofTiles | `NLO_Anime_RoofTiles` | ×1.6 |
| Fabric | `NLO_Anime_Fabric1` | ×1.3 |

- 13,641 parts were changed (206 market-stall parts, then 13,435 across the rest of `NLO_World`).
- The variants' colour maps are darker than the stock textures, so each part's colour was lifted. Its original colour is kept in the `OrigColor` attribute.
- **To revert a part:** set `MaterialVariant = ""` and `Color = OrigColor`.
- **Not changed:** the terrain road (Cobblestone) and the plaza paving (Pavement). The generated road and paving variants were unusable (aerial-map patterns and near-black colour maps), so they were deleted.

## Checked in play

- **Trees and grass:** blossom sway runs; the grass colour and length read well.
- **Waterfall:** smooth edges, streaks, froth and mist.
- **Cook:** stirs, and the ladle reaches the broth. The bubble is enabled, but Studio captures can't show AlwaysOnTop billboards, so it was never seen on screen.
- **Particles:** the brazier flame, and plaza motes with the zone switching.
- **Console:** no script errors, only the known Studio DataStore notes.

## Not verified

- The cook and noren on other clients (Test → Server & Clients). Both are client-side, so each player animates them locally.
- Phone performance with the mote field and the cook. Both are light: one emitter, and one rig within 150 studs.

## Night pass (v89 to v99)

### Residential houses off-centred (v89)

- All 141 houses were nudged and turned slightly so the streets stop reading as a grid.
- Each move was checked against ground height, water, roads and nearby trees. No house ended up closer to a tree trunk than before.
- Each house keeps its old spot in the `OrigPivot` attribute and its nudge in `Jitter`. To revert one: `house:PivotTo(house:GetAttribute("OrigPivot"))`.

### Leader Hall V3 (v94)

`Workspace.NLO_World.Administrative_District.Leader_Hall_V3` (about 2,400 parts) replaces the square keep. The keep is archived whole as `NLO_Archive.Leader_Office_V2`.

The user asked for the round leader building from their reference, with its two smaller drums moved in front of the main one. A near-copy of that anime building was declined. This is an original hall with the same general massing and our own emblem, with no crest from the reference.

| Part | What it is |
|---|---|
| Terrace | Three stepped stone rings; the hall floor is at y 3.6 |
| `Main_Drum` | Radius 36, two red storeys with shoji windows, a pent roof between storeys and a cream frieze |
| `Side_Drum_East` / `West` | Radius 14, in front of the main drum and turned toward the plaza, each with its own conical roof and a navy banner |
| `Main_Roof` and `Crown_Drum` | A low ribbed main roof, then a radius-16 crown drum with a window band and the emblem |
| `Crown_Roof` | A second ribbed roof up to a gold finial at about y 113 |
| `Entrance` | A porch with a gable roof, emblem, plaque (導館), open doors, a noren and two red lanterns |
| `Interior` | A cream plaster lining, a dais with the leader's desk and chair, scroll shelves, a round rug and cushions, and warm paper lanterns |

The builder helpers (faceted rings, roof bands, ribs, annuli, emblem cloning) are in `ServerStorage.NLO_Tools.HallBuilder`.

### Ramen shop polish (v99)

**Bowls**
- Real CSG ramen bowls replace the flat discs. Each bowl is a thick glazed shell with a foot ring, a red band and an indigo band.
- Toppings: amber broth with oil drops, wavy noodles, two chashu slices, a soft egg half, a fishcake, nori, menma, green onions, and chopsticks across the rim.
- Three steaming bowls sit at alternate seats, with tea cups at the other three. Nested stacks of empty bowls sit on both shelves and the prep table.
- Templates: `NLO_Archive.Templates.Ramen_Bowl_Full`, `Ramen_Bowl_Empty` and `Tea_Cup`. Placed copies are in `Kitchen.Ramen_Bowls`.
- The old discs and serve-bowl toppings are in `NLO_Archive.Ramen_Bowls_V1`, each with an `OrigPath` attribute.

**Kitchen and counter**
- The toppings trays are now hollow steel pans holding nori sheets, chashu slices, marinated egg halves and chopped green onions (`Kitchen.Toppings`). The old slabs and trays are in `Ramen_Bowls_V1`.
- The lower row of jars poked through the upper shelf, so those jars are now shorter. Every jar has a lid, and the upper jars also have knobs. Each jar has a paper label with a kanji: 塩 酢 葱 糖 酒 鰹, and 醤油 味噌 昆布 胡麻 辛子 (`Kitchen.Jar_Details`).
- Three condiment caddies sit along the back of the counter (`Kitchen.Condiments`). Each holds a soy cruet, chili oil with a spoon, and a wooden spice gourd, plus a chopstick holder.

**Materials**
- 88 shop parts were moved from SmoothPlastic to the painted NLO materials:
  - roof: `NLO_Anime_RoofTiles`
  - plinth and kitchen floor: `NLO_Anime_Slate1`
  - deck, counter front and prep table: `NLO_Anime_WoodPlanks2`
  - counter top and beams: `NLO_Anime_Wood1`
  - walls: Plaster
  - pots and stove: Metal
  - noren: `NLO_Anime_Fabric1`
- Each changed part keeps `OrigMaterial` and `OrigColor`. To revert: set `Material` from `OrigMaterial`, `MaterialVariant = ""`, and `Color = OrigColor`.
- The two gable tie beams poked through the roof, so they were trimmed from 21 to 14.9 studs. The originals are in the `OrigSize` and `OrigCFrame` attributes.

**Cook: grandpa look**
- The spiky hair is gone. He now has:
  - a bald crown with a thinner towel headband;
  - grey side and back hair;
  - bushy white brows and a drooping white moustache;
  - round brass wire glasses;
  - rosy cheeks;
  - smiling, nearly closed eyes, set with the head's `FaceControls`.
- The goatee was dropped and the frames were made thin and brass so he doesn't read like a famous fast-food mascot.
- All new parts are welded to the head, massless, and carry the `GrandpaLook` attribute. The old hair and headband are in `NLO_Archive.Ramen_Cook_Look_V1`.
- New greeting lines in his voice are in the `Lines` attribute, for example "Ho ho! Sit, sit, young one!" and "Forty years I've stirred this broth."

### Rook brazier (v101)

The MCP upload was refused ("not inside a directory approved for uploads"), so the user brought in `assets/blender/rook_brazier/NLO_Rook_Brazier.glb` with Studio's Import 3D.

- `Centrepiece.Ember_Brazier` is now the rook brazier:
  - a crenellated round bowl;
  - a girthy stone column that flares into a stepped square foundation;
  - a crimson collar, and a dark iron hoop with bronze studs;
  - a coal bed that is orange only (v102, at the user's request; it was black, white and orange). The pebbles (`Coal_Black`, `Coal_Ash`, `Coal_Ember`) are all SmoothPlastic (238,116,36). The bed under them is a deep orange (168,70,20), so the gaps don't read as black coal. The few hot coals (`Coal_Hot`, Neon (205,88,16)) and the centre glow (`Coal_Glow`, Neon (190,78,14)) glow. Their dark values keep the bloom orange instead of washing out to yellow. Each part keeps its v101 look in the `OrigColor`, `OrigMaterial` and `OrigReflectance` attributes, and the model has `CoalLook = OrangeOnly`. These Studio colours now differ from `PALETTE` in the Blender script, so don't reapply the script's coal colours.
- It has 10 MeshParts, all anchored, and only the stone collides. It measures 12.8 × 11.2 × 12.8, with its bottom at y 0.0156 and its centre at (690.5, −50).
- The importer drops glTF base colours. The colours were re-applied from `PALETTE` in `tools/blender/build_rook_brazier.py`.
- The fire still comes from `Centrepiece.Brazier_Embers` (flame, flame core, embers, heat smoke and a light). Three changes were made to it, with the originals kept in the `OrigSize`, `OrigCFrame` and `OrigTransparency` attributes:
  - its emitter disc was narrowed from 8.6 to 6.4 to fit the new coal bed;
  - it was raised 0.04;
  - it was hidden (Transparency 1), because its red Neon top showed between the pebbles.
- The previous brazier is archived as `NLO_Archive.Ember_Brazier_V2`.

### Cook: wrinkles and chin beard

The user asked for face wrinkles and a small chin beard, so he feels straight out of an anime. Both came from Blender and the user brought them in with Import 3D (`assets/blender/cook_face/NLO_Cook_Face.glb`).

- **Beard:** `Ramen_Cook.Cook_Beard`, built by `tools/blender/build_cook_beard.py`.
  - Shape: five tapered locks on a root under the lower lip: a long centre lock with a slight forward curl, two side locks sweeping in, and two short wisps.
  - Look: (226,229,236) SmoothPlastic.
  - Fitting: welded to the Head, massless, with no collision, query, touch or shadow, and the `GrandpaLook` attribute. Its CFrame is `Head.CFrame * CFrame.new(0, -0.66, -0.712) * CFrame.Angles(0, math.pi, 0)`.
  - It replaces the goatee that was dropped in v99. It stays small, soft and white, which with the round brass glasses keeps him from reading as the fast-food mascot.
- **Wrinkles:** Decal `Head.Face_Lines` (rbxassetid://113167952853846), painted by `tools/blender/paint_cook_face.py`.
  - It draws closed smiling eye arcs, lower-lid curves, crow's feet, smile folds, cheek creases and a crease under the lip.
  - On a MeshPart a Decal follows the mesh UVs, so the lines sit on the skin. The UV map was calibrated with a labelled grid decal (the `MAP` constant in the script).
- **Eyes:** the eyes are fully closed (`FaceControls` LeftEyeClosed and RightEyeClosed = 1; the old 0.92 is in `OrigLeftEyeClosed` and `OrigRightEyeClosed`), so the painted arcs read as the eyes. The eyeball block of the head's UV atlas is painted lid-coloured to hide the gap.
- The texture-carrier quad from the GLB is archived as `NLO_Archive.Import_Helpers.Cook_Face_Lines_Helper`.

### Waterfall meshes (v103 to v117)

The user's spec: one smooth mesh per fall, a single width rounded on the edges, that looks like water and follows the shapes around it. The user brought in `assets/blender/waterfalls/NLO_Waterfalls.glb` (built by `tools/blender/build_waterfalls.py`) with Import 3D.

**Placement and look**
- The meshes are `Cliff_Sanctuary.Waterfall_East.Fall_Water` and `Waterfall_West.Fall_Water`. Each is one closed, rounded slab that follows the cliff; the East one has a cascade at y 184 to 222.
- Import 3D turns the whole scene 180° about Y, baked into the vertices. So CFrame = `CFrame.new(authored bounding-box centre) * CFrame.Angles(0, math.pi, 0)`:
  - East: (242.5, 180.365, −844.04)
  - West: (−237.5, 180.355, −846.805)
- SmoothPlastic (165,225,240) with the baked albedo. No collision, query, touch or shadow; RenderFidelity Precise. Each has a `FallSide` attribute and the `NLO_FallMesh` tag.
- The old sheets are in `NLO_Archive.Waterfall_Sheets_V1`: `Fall_Sheet` ×4, `Fall_Edges` ×2, `Ledge_Froth` ×2 and `Lip_Roll` ×2, each with an `OrigParent` attribute.
- **Lip:** `Lip_Froth` is now a foam band, all tagged `NLO_Froth` so it boils:
  - the original row of balls, pulled in to the 23.5-wide crest, with a little size and position jitter;
  - two end caps;
  - a shaded spill cluster tumbling over the curl, and droplets below it;
  - balls on the crest top, and flattened foam patches gathering before the drop.
  - The added pieces carry a `CrestLayer` attribute (`Spill`, `Drop`, `Top`, `Patch`), and the original balls keep `OrigPos`.
- `Stream_Surface` (both sides) was shortened from 106 to 98, so it ends under the start of the mesh at z −857. The originals are in `OrigCFrame` and `OrigSize`. It is still tagged `NLO_FallSheet`, so its old flow dashes carry the motion from the channel to the lip.
- Each fall has three invisible `Spray_Band` parts carrying the face-spray emitter.

**Motion**
- `ReplicatedStorage.NLO_FallPaths` holds points on the front of each fall: 47 rows × 8 lanes, from the stream start over the lip to the pool. It is generated by `tools/roblox/pack_fall_paths.py` into `assets/blender/waterfalls/NLO_FallPaths.module.luau`. v126 added the back and both edges; see [every side](#waterfalls-from-every-side-and-grounded-pool-rocks-v126-to-v133).
- `ReplicatedStorage.NLO_FallFlow` turns a mesh and its rows into motion:
  - two streak Texture layers per mesh scroll down: `Flow_Streaks_Broad` (26 × 104 studs, 34 studs/s) and `Flow_Streaks_Fine` (11 × 44, 66 studs/s), set by the `ScrollSpeed` attribute;
  - 46 foam dashes per fall ride the curved water. They move slowly on the stream and speed up as they fall, and shorten on tight bends so they never leave the water.
- `NLO_Ambience` builds one flow per `NLO_FallMesh` part:
  - it loads the two modules off the main thread;
  - it updates a flow only within `FlowRadius` plus the fall's reach;
  - it adds a pool ripple source where the curtain lands in terrain water (both pools hit water).
  - Tuning is in the `FallMesh*` keys of `NLO_AmbienceConfig`.
- Both falls together cost about 0.17 ms per frame (Edit-mode measurement).

**Learned**
- A Texture on a MeshPart is a planar projection per face (Front is the part's −Z face), not UV-mapped.
  - `StudsPerTile` is in studs, and the tiles are anchored at the face centre.
  - A higher `OffsetStudsV` moves the texture up, so scroll down by lowering it.
  - A Decal on a MeshPart does follow the UVs.
- `screen_capture` with a camera far from the editor camera renders terrain at coarse LOD.
  - That produced a fake rock "crack" across the West fall and the fake gap at the East boulder.
  - Before judging anything that touches terrain, park `workspace.CurrentCamera` at the shot and wait about 3 s.
  - The East `Boulder_Froth` that covered the fake gap floated mid-fall, so it is archived as `NLO_Archive.Boulder_Froth`.
- The capture tool can leave the edit camera Scriptable. Set `CameraType = Fixed` before saving.

**Not verified in Play:** no play test while another Claude may be building. In Edit mode, the flows were built from the same modules and stepped, the ripple raycasts were checked, and the edited `NLO_Ambience` compiles.

### Waterfalls from every side and grounded pool rocks (v126 to v133)

The user asked for the falls to move when seen from any side, and for the rocks floating at the falls to rest on something.

**Every side moves (v126)**
- Each `Fall_Water` has eight streak Textures: `Flow_Streaks_Broad` and `Flow_Streaks_Fine` on each of its Front, Back, Left and Right faces (the new ones end in `_Back`, `_Left`, `_Right`). The edges use narrower tiles (12 × 104 and 5 × 44); the speeds stay 34 and 66 studs/s.
  - The part is turned 180° about Y: its Front face looks to world +Z, its Back face is the cliff side, its Left face is the world +X edge and its Right face is the world −X edge.
- `NLO_FallPaths` holds four sheets per fall: the Blender front (47 rows × 8 lanes) plus `Back` (45 × 8), `Left` (45 × 6) and `Right` (45 × 6).
  - The three new sheets are baked from the placed meshes by `tools/roblox/bake_fall_sheets.luau` (EditableMesh raycasts across each front row) into `assets/blender/waterfalls/NLO_FallSheets.lua`. They start beside front row 3 (`FIRST`).
  - `tools/roblox/pack_fall_paths.py` packs the front and the sheets into the module text through `tools/roblox/fall_paths_template.luau`. The Studio module matches `assets/blender/waterfalls/NLO_FallPaths.module.luau` (22,315 bytes, checksum 1827319172).
- `NLO_FallFlow` moves dashes on every sheet:
  - rows are refined with a centripetal Catmull-Rom curve where the water turns (one row for every 6° of turn);
  - dashes grow out of the top of a sheet and shrink into the pool;
  - each dash lies flat between its two nearest lanes and points the way those lanes run (v133). The tightest lane sets how long a dash may be on a bend;
  - dashes are shared out by area: 46 on the front, 45 on the back and 6 per edge, so 103 per fall;
  - the water is opaque, so a back or edge sheet moves only while the camera is on its side;
  - back and edge dashes speed up like front dashes at the same height.
- `NLO_Ambience` passes the camera position to `flow.update(dt, camPos)`.
- The Studio copies of `NLO_FallFlow` and `NLO_Ambience` are the only copies; the repo has no file for them.

**Rocks grounded (v130)**
- The five `Pool_Stone`s per pool floated over the pool bed. Each was scaled about its top so its base sits 0.35 below the lowest bed under it (attributes `OrigSize`, `OrigCFrame`, `GroundedWhy`).
- Each `Rim_Rock` is a wide, thin skirt with a dome in the middle, so most overhangs had nothing under them. 78 `Rock_Footing` boulders (40 East, 38 West, in `Pool_Rim.Rock_Footings`) stand on the bed and touch the overhangs from below:
  - clones of the rim rock, upright, random yaw, width twice the height (3.5 to 11 studs);
  - tag `NLO_RockFooting`; `FootingFor` names the `RockId` of the rim rock above (49 of the 50 rim rocks have one);
  - where no rim rock covers a footing, its top stays at least 0.88 under the water.
- Measured: 1.8% of the pool stones' underside is more than 0.35 above the bed (largest 0.45), and every footing base is within 0.35 of the bed. The gaps still left under rim rocks are all underwater, where the murky water hides them.
- Three footings reach into a fall's bounding box (`E13`, `E14`, `W31`). None of them touches the water mesh, and the mesh near them is under the pool surface.

**Checked in Edit mode**
- Both flows were built from the modules and stepped with the camera on four sides. The front always moves, the back and each edge move only from their side, and all eight textures scroll.
- Dash height over the water with the real settings (lift 0.18 plus 0 to 0.3): back and edges 0.07 to 0.56 (5th to 95th percentile), under 1% of samples outside 0 to 0.8. Front: about 4% outside, all near the lip.
- Cost: about 0.1 to 0.17 ms per frame per fall.

**Known limit: the front lip.** The front rows are about 8 studs apart where the water bends over a lip of radius about 5. The baked rows lie within 0.13 of the mesh, but the curve between them cuts inside the lip: dashes there sink up to 1.5 studs into the water, and on the stream they ride up to 0.9 above it. The bottom 110 studs show a smaller error of the same kind. The fix is to bake denser rows snapped to the mesh (an extension of `bake_fall_sheets.luau`), keeping `FIRST` on the old row 3.

**Learned**
- `EditableMesh:RaycastLocal` returns the face id first, then the hit position.
- The rim rock mesh (`rbxassetid://76506725269185`) fails `CreateEditableMeshAsync`. Raycast the rock's collision geometry instead: turn `CanQuery` on for the query, then off again.
- To test whether a point is inside a fall mesh, count crossings along +Z and −Z (both odd means inside). The mesh is open at the bottom, so vertical rays give wrong answers.
