# NLO map: Stage 2 layout plan (for approval with the blockout)

Source of truth: the master map prompt (`message.txt`). This file fixes the coordinates the blockout uses.
Units are studs. Ground top at Y = 0. Centre (0, 0). North = −Z, south = +Z, east = +X, west = −X.

## Names in the place

The prompt names anime landmarks ("Hokage", "Ichiraku", "Chunin", "Konoha"). The repo's rule is that all names in NLO are
original, so instances use NLO's own names. The prompt's folder structure is kept, with these renames:

| Prompt | In the place |
|---|---|
| `Hokage_Mountain` | `Leaders_Mountain` |
| Hokage Office | `Leader_Office` (in `Administrative_District`) |
| Ninja Academy | `Ninja_Academy` |
| `Chunin_Exam_Arena` | `Exam_Arena` |
| Ichiraku Ramen | `Ramen_Shop` |

The architecture still follows the references; only names, faces and emblems are original.

## Map frame

- Village interior: X −1000…1000, Z −850…1000 (the north edge moved in to −850 for the mountain), with a perimeter wall (`Village_Perimeter`) along it.
- **Main gate: south wall, centred at (0, 1000)**, 120 wide × 80 tall, 75-stud opening. Players spawn just inside at
  about (0, 960), facing north (−Z).
- Natural boundary ring outside the wall, 1000…1400 out: hills, cliffs and dense forest (`Natural_Boundaries`), high
  enough that nobody can walk out, with no visible flat barrier.

## Landmarks

| Thing | Centre (X, Z) | Footprint | Height | Notes |
|---|---|---|---|---|
| Leaders' Mountain | (0, −1000) | 750 wide × 300 deep | 450 | Front face at Z = −850 (pulled in 150 and raised to 450, approved). Four original faces on the south face, 190–300 up, each ~110 tall. |
| Leader Office | (0, −650) | 115 × 105 | 85 | Separate from the mountain, at the north end of the main road. |
| Ninja Academy | (−260, −680) | 130 × 95 | 45 | Courtyard on its south side with the tree and swing. |
| Library | (250, −650) | 65 × 55 | 40 | |
| Central Plaza | (0, 0) | 230 across | — | |
| Exam Arena | (−450, 700) | ⌀310, floor ⌀130 | walls 45 | **Left (west) of the road just inside the gate.** Own branch road at Z = 700. |
| Hospital | (250, −260) | 95 × 85 | 55 | |
| Ramen Shop | (73, 330) | 50 × 40 | 30 | On the main street frontage, east side. |

## Roads

- **Main road**, 70 wide: gate (0, 1000) → plaza → Leader Office forecourt at (0, −590).
- **Ring road**, 40 wide, around the plaza at radius 260 (clear of the hospital and Blossom Quarter), joining every district.
- **Side streets**, 30–40 wide: to the arena (Z = 700, west), Hound District (Z = 500, east), Ember District (Z = −50,
  east), Moonlit Compound (Z = −50, west), the administrative row (Z = −545, X −600…500, which also reaches the Shadow Quarter and the Deep Forest), and the northern quarters.
- Nothing stands within 75 studs of the main road's centre line except the plaza and the office forecourt.

## Districts and grounds

| Zone | X range | Z range | Size |
|---|---|---|---|
| Commercial District | −300…−40 and 40…300 | 150…600 | 6–10 shops each side of the main street |
| Ember Clan District | 500…950 | −250…150 | 450 × 400 |
| Moonlit Clan Compound | −980…−580 | −250…150 | 400 × 400 |
| Shadow Clan Quarter | −950…−600 | −840…−490 | 350 × 350 |
| Blossom Clan Quarter | −540…−240 | −500…−200 | 300 × 300 |
| Hound Clan District | 550…950 | 300…700 | 400 × 400 |
| Deep Forest Training Ground | 500…950 | −840…−390 | 450 × 450 |
| Training Ground 1 | −475…−325 | 275…425 | 150 × 150 |
| Training Ground 2 | 275…425 | −525…−375 | 150 × 150 |
| Training Ground 3 | −800…−650 | 300…450 | 150 × 150 |
| Residential | everything else inside the wall | | at least five house designs in three size classes |

Checked: no two zones are closer than 40 studs, and none sits within 75 studs of the main road.

## Entrance sightline (computed)

From eye height at the gate (0, 5, 960): the Leader Office roof reaches 2.8° above the horizon. The mountain faces sit
4.1°–10.4° above it, so the office frames the base of the mountain without hiding any face. Buildings along the main
street must stay under this line (≈ 10 % of their distance from the gate, plus 5). This gets checked with a fixed
screenshot from the gate in the blockout.

## Blockout (what Stage 2 builds)

Flat coloured masses only, in `Workspace.NLO_World`: ground, wall line, gate, road strips, every landmark and zone as a
semi-transparent box at its final size and height, the mountain as stepped masses with four face placeholders, and a
5-stud scale dummy. A fixed camera point at the gate and one overhead. No detail work until you approve.

## Changes after the first blockout review (2026-12-02)

- Mountain raised to 450 and pulled in so its face is at Z = −850: 13.8° above the horizon from the gate (was 11.7°).
  Raycasts: all four faces fully visible from the gate, mid-road, the plaza, the southwest homes and the Hound District.
- North wall moved to Z = −850; Shadow Quarter and Deep Forest shifted south at full size; residential areas 8–10 end at
  Z = −810, leaving a 40-stud strip at the mountain's foot. The administrative row ends at the Shadow Quarter's east edge.
- Training Ground 1's street runs east along Z = 346 to the main street (it used to cut through the arena).
- Default haze (Atmosphere density 0.3) washes the mountain out from the gate; to be tuned in the lighting stage.

## Stage 3 progress (2026-12-03)

- **Leaders' Mountain faces:** four AI-generated original relief busts (`Leader_Face_1_Elder` x=−240, `Leader_Face_2_Steward`
  x=−80, `Leader_Face_3_Matriarch` x=80, `Leader_Face_4_Young` x=240), each 134 wide, set into the niches with their back
  panels against the niche back (z ≈ −909) and edges buried in the rock. Textures removed; they use the mountain's Rock
  material and colour (158, 136, 112), so they read as carved, not as plaques. Contrast still suffers from the default haze
  (Stage 7). Two face prompts were refused by Roblox moderation (wording like "warrior"/"scar"/"stern"); plain wording passed.
- **Perimeter wall (`Village_Perimeter`):** six segments on the old wall lines: cobblestone footing, slate base (14 high),
  white plaster wall with timber posts every ~24 studs and a rail, top beam, tiled gable cap (ridge at 43). Twelve
  watchtowers (32-stud stone base, plaster upper with lookout slits, tiled gable roof, ridge at 57) at the corners, at
  x = ±530 on the south wall, z = 500 / −200 on the east and west walls and x = ±690 on the north wall. 560 parts.
  Roof slopes checked by raycast.
- **Next:** main gate (opening 75, ~100 tall with roof), then road paving, curbs and side streets.
- **Main gate (`Main_Entrance.Main_Gate`, 50 parts):** red timber posts on stone foundations, plaster side bays, lintels
  and frieze, two iron-banded plank doors swung open inward, tiled gable roof (ridge ≈ 100). Opening 75 between the posts;
  walk-through raycast clear.
- **Roads:** painted into the terrain (voxel material, surface still y = 0): main road Cobblestone, plaza Pavement
  (⌀230), ring road and side streets Ground (packed earth). Terrain colours set for those three materials. Slate curbs
  (1 high) along the main road with gaps at every junction; stone edging around the plaza. The flat blockout strips are
  parked invisible in `Blockout_Helpers.Road_Guides`. Road edges are 4-stud voxel steps: soften in the polish pass.
- **Note:** the `screen_capture` tool leaves the Studio edit camera in Scriptable mode (can't rotate). Reset with
  `workspace.CurrentCamera.CameraType = Enum.CameraType.Fixed` after captures.

## Stage 4 progress (2026-12-03): major buildings

All in Edit mode; roof slopes checked by raycast; blockouts removed. Place version 21.

| Building | Folder / model | Parts | Notes |
|---|---|---|---|
| Leader Office | `Administrative_District.Leader_Office` | 226 | Round, 3 tiers on a stone podium: terracotta plaster drums, 24/18 timber posts and windows, faceted tile cone roofs, balcony round tier 2, crown + gilt finial (top ≈ 106, under the face sightline), porch + stairs facing the main road. No emblem/text. |
| Ninja Academy | `Administrative_District.Ninja_Academy` | 83 + tree + swing | Two-storey timber-frame hall (130 × 60) with pent roof and terracotta gable roof, gabled entrance porch, single-storey east wing. Courtyard painted Ground; generated `Courtyard_Tree` (42 tall, trunk checked) with a part-built `Rope_Swing` hung where branches are 17–19 up. First generated tree (with swing in the prompt) was deformed and deleted. |
| Library | `Administrative_District.Library` | 29 | Storehouse style: thick white plaster, dark slate skirt, small shutter windows, heavy grey roof, porch. |
| Hospital | `Administrative_District.Hospital` | 74 | Three storeys, white plaster, light timber, window bands, sage-grey tile pent roofs and gable, wide porch facing +Z. |
| Ramen Shop | `Commercial_District.Ramen_Shop` | 42 | Faces the main road: open counter with 6 stools, sloped awning with plain indigo cloth strips (no lettering), two red lanterns (PointLight 0.25 / 16), kitchen block + upper floor. |
| Exam Arena | `Exam_Arena.Exam_Arena_Stadium` | 860 | 48 segments: stone/plaster/timber outer wall (45 tall, tiled eave), two-ring tiered stands with seat rows (front 6 → back 38), stone floor wall at r = 68, earth floor (terrain Ground, r ≤ 66). Gated covered tunnels east and west (walkway clear). |

Polish list for the refine pass: arena tunnels are plain boxes; shop blockouts on the main street still to be built (Stage 5); interiors; road edges; lighting/haze.
- **Arena revised at the user's request (2026-12-03):** fighting floor widened from ⌀130 to ⌀200 (terrain Ground, r ≤ 100;
  stone floor wall at r = 102); stands cut to one ring of four seat rows, r 104…150, rising 6 → 26; tunnels shortened to
  r 104…154. Outer wall and gates unchanged. 596 parts. This supersedes the ⌀130 floor in the landmark table above.

## Stage 5 progress (2026-12-03): districts

Place version 24. Whole map: 9,874 parts, 29 dim point lights.

- **Templates (`ServerStorage.NLO_Templates`):** House_Small_Townhouse, House_Small_Cottage, House_Medium_TwoStorey,
  House_Medium_L, House_Large_Veranda, Shop_Small, Shop_Large, Clan_Hall, Tree_Blossom (generated, trunk checked).
  Front = local −Z, pivot on the ground, `Footprint` attribute. Plaster/timber framing; first version had wood plates
  flush with the walls (z-fighting) and was fixed.
- **Main street:** 11 shops + Ramen Shop, 6 per side, fronts at |x| = 44. Shops E2/W2 removed (they sat on the ring
  road) and E4 moved to z = 455 (it blocked Hound Street). Every footprint checked against road terrain: 0 hits.
- **Residential:** 141 houses in areas 1–10 (≈45 % small / 35 % medium / 20 % large), 58-stud grid with jitter,
  16–34 studs between houses, facing the village centre, random roof/plaster colours; lots touching a road or a
  building skipped (13).
- **Clan districts** (each a walled compound, gate on its street, Clan_Hall at the back, courtyard of packed earth,
  plain-colour banners, no crests):
  Ember (34 houses, lit brazier), Moonlit (29, reflecting pond + lanterns), Shadow (20, lantern avenue),
  Blossom (20, garden beds + 6 blossom trees over the path), Hound (30, kennel row + fenced run). Gate paths clear.
- **Training grounds:** 1 striking (posts, ring targets), 2 agility (balance logs, jump poles, climbing wall),
  3 sparring (roped octagon, boulders). Earth fields, rail fences, timber entrances, shelters, log stacks.

Refine-pass notes: residential layout is gridded (add lanes, yards, fences, gardens); houses have no interiors;
compounds are dense; the Deep Forest training ground is Stage 6 (vegetation).

## Stage 6 progress (2026-12-03): vegetation and detail

Place version 26. Whole map: 13,171 parts (3,018 mesh parts sharing 10 meshes, so they instance), 70 dim point lights,
StreamingEnabled on.

- **Vegetation templates** (generated, ≤1,500 triangles, RenderFidelity Automatic, trunk continuity checked):
  Tree_Cedar (50 tall), Tree_Maple (30), Tree_Pine (26), Shrub (5), plus Tree_Shade (academy tree) and Tree_Blossom.
- **Boundary forest** (`Forest_Environment.Boundary_Forest`): ~2,200 trees between the wall and the cliffs — an even
  scatter, 140 groves concentrated within ~230 studs of the wall, and a hillside fill on slopes up to normal.Y 0.6
  (sunk deeper on slopes). Grass/ground only; clearing kept in front of the gate.
- **Deep Forest Training Ground** (`Forest_Environment.Deep_Forest_Training_Ground`): 420 trees, a winding earth trail
  from the administrative row (timber entrance at x = 503, z = −545) through three mud clearings with stumps, a
  rope-wrapped post and fallen logs. Trail raycast clear.
- **Village greenery** (`Environmental_Decoration.Village_Greenery`): plaza maple in the central planter, 18 maples
  round the ring road, 38 yard trees, 152 shrubs beside homes, 40 compound trees in clan styles.
- **Summit trees** (`Forest_Environment.Mountain_Summit_Trees`): 120 pines/cedars above y = 380 only. Gate sightline to
  all four faces re-checked: clear.
- **Props** (`Environmental_Decoration`): 37 street lanterns on the main road (dim paper lanterns, gaps at junctions),
  plaza stone lanterns, 8 benches, central planter, barrels and crates at every shop.

Refine-pass notes: tree styles are mixed (stylised cedar/maple vs textured shade/blossom); the steepest east foothill
is still bare; the main road reads very wide and empty; remove the spawn-area scale dummy and blockout helpers in QA.

## Stage 7 progress (2026-12-03): lighting and day/night

Place version 28.

- **Daytime look** (Lighting): LightingStyle Realistic, PrioritizeLightingQuality on, Brightness 2.6, GeographicLatitude
  35, ShadowSoftness 0.25, EnvironmentDiffuse 0.9 / Specular 0.8 with lower Ambient (38,40,48) and OutdoorAmbient
  (118,116,112). Atmosphere density 0.30 → 0.22, offset 0.25 → 0.08, haze 0.6, glare 0.15, so the four faces read from
  the gate. Bloom 0.6 (threshold 1.6), SunRays 0.06, one `NLO_ColorCorrection` (contrast 0.08, saturation 0.12).
  DepthOfField disabled (it blurred the mountain).
- **Day/night script** `ServerScriptService.NLO_DayNight`: attributes `CycleMinutes` (20), `StartClock` (9), `Paused`.
  Blends OutdoorAmbient, Ambient, exposure, atmosphere colour/decay and grade tint through night (0–5), dawn (6),
  day (7.2–16.4), sunset (17.6), night (19+). Sun sets at 18.0 and rises at 6.0 at this latitude.
  Lamps on at 17.7, off at 6.3, staggered over 2.5 s.
- **Night tags**: 76 PointLights tagged `NLO_NightLight`; 711 parts tagged `NLO_NightGlow` (paper lanterns, shop
  lanterns, fireboxes and window strips) with `DayColor` / `DayMaterial` / `NightColor` attributes. About two thirds of
  homes are lit; civic buildings, shops and clan halls are always lit. Street and plaza lamps raised to 0.6 brightness,
  range 20 (outdoor pools), shop lanterns 0.45 / 18.
- **Landmark lanterns** (`Environmental_Decoration.Landmark_Lanterns`): four bracket lanterns on the main gate posts
  (both faces) and two stone lanterns at the Leader Office stairs.
- Screenshots: `docs/blockout/stage7_day_gate.jpg`, `stage7_sunset_gate.jpg`, `stage7_night_gate.jpg`,
  `stage7_night_street.jpg`. Previewed in Edit by setting keyframe values by hand; the script itself compiles but has
  not run in play yet (Stage 9 traversal test covers it).

Refine-pass notes: window glow is a continuous strip per wall (split into panes); sunset could be warmer looking west;
check lighting at the lowest quality level and on a phone in QA.

## Stage 8 progress (2026-12-03): quality assurance

Place version 31. Whole map: 14,914 parts (3,012 instanced mesh parts), 138 lights (76 night-only, 62 always-on
interior), StreamingEnabled on (target radius 1,024).

| Check | Result |
|---|---|
| Floating objects | 2,799 placed models cast down: none floating (gate bracket lanterns and plaza tree sit on structures by design) |
| Unanchored parts | 0 |
| Scripts | Only Glitchless (telemetry) and `NLO_DayNight`; no scripts inside generated meshes or props |
| Clipping | 22 tree canopies clipped houses; 52 greenery trees moved clear, 3 removed. No building–building overlaps |
| Doors | 285 doors probed; 3 blocked by trees, trees removed |
| Road connections | Pathfinding from the spawn gate reaches the plaza, Leader Office, Academy, Library, Hospital, Ramen Shop, arena, all five clan compounds (outside and inside the gates), three training grounds and the Deep Forest entrance |
| Stairs | Leader Office 1-stud rises; clan hall porch steps were buried, raised to half-steps |
| Map boundary | Terrain ends about 1,450 studs out and hills are walkable, so invisible walls added in `Natural_Boundaries` at ±1,180 (−60 to 1,040 high) plus a ceiling; highest hill on the wall line is 290 |
| Mountain visibility | Faces readable from the gate at high quality. **At the lowest quality level the engine draws about 500 studs, so the mountain and hills are not visible from the gate** |
| Arena placement | Left of the main road when entering (x = −443) ✓ |
| Workspace organisation | Matches the plan's folder list; Blockout_Helpers moved to `ServerStorage.NLO_Archive`; no stray text, decals or highlights |

**Interiors added** (ground floors hollowed; the solid body became 1-stud walls plus a ceiling, trim cut back so
nothing pokes inside, doors became open doorways with walk-through curtains, interior lamps always on):
- Leader Office: round hall (60-segment ring wall, floor at porch level), desk and chair facing the door, 14 scroll
  shelves, plain hanging scrolls, two meeting tables, rug, plants, seven hanging lanterns.
- Ninja Academy: classroom (blackboard, 12 desks with benches, teacher's desk) and training area (mats, practice
  posts, staff rack).
- Library: wall and freestanding shelf stacks with book rows, four reading tables, front desk.
- Hospital: reception desk, waiting benches, 14 beds with curtained bays, medicine cabinets.
- Ramen Shop: kitchen behind a serving hatch over the counter, side doorway, stove with stock pots, bowl shelves,
  noodle rack.
- Five clan halls: tatami floor, raised dais with low table, plain scrolls, cushions, lanterns.
All 10 interiors reachable by pathfinding from the spawn gate. Upper storeys stay solid.

Screenshots: `docs/blockout/stage8_clan_hall_interior.jpg`, `stage8_clan_hall_doorway.jpg`,
`stage8_leader_office_interior.jpg`, `stage8_lowest_quality_gate.jpg`.

Refine-pass notes: Leader Office interior walls are the exterior red (add plaster and wood panelling); windows are
dark bands with no openings (interiors rely on lamps); low-quality horizon needs a solution (a far-horizon skybox
painted with an original mountain silhouette, or Model LevelOfDetail/StreamingMesh for the mountain); houses and
shops are still solid.

## Stage 9: traversal testing

Not run. The workflow says traversal is only marked complete when tested with the real movement system, and that
system doesn't exist yet. The day/night script also still needs one play-mode run.

## Refine pass (started 2026-12-03)

Palette rule from the user: tree foliage only in **orange and yellow-green** tones (the red/blue-patched maple is gone).

- **Trees** (templates in `ServerStorage.NLO_Templates`; old ones in `NLO_Archive.Old_Tree_Templates`): new stylised
  types: Tree_Gold_Cedar (yellow-green), Tree_Larch_Orange (same mesh, orange), Tree_Round_Lime, Tree_Golden_Oak,
  Tree_Amber_Birch (orange), Tree_Willow, Bamboo_Cluster, Shrub_Green, Shrub_Orange. Colours come from a
  SurfaceAppearance tint over the generated texture (the generator kept drifting to red/peach/cream). 2,988 trees and
  shrubs swapped in place (cedar → 70% gold cedar / 30% larch; pine → round lime / birch / willow; maple → oak /
  birch / round lime; shrubs 60/40 green/orange), keeping each tree's height. Re-checked: 17 nudged off buildings,
  5 removed (clipping or blocking doors), none on roads. Shrubs no longer collide. 61 bamboo clusters in Deep Forest
  groves, 18 around the Shadow clan quarter. Kept: the academy shade tree and the pink blossom trees (Blossom clan theme).
- **In progress when Studio dropped:** the tint also coloured trunks (olive/orange trunks). Cedar and birch meshes were
  split into trunk + foliage with `segment_mesh`; templates still need rebuilding (foliage tinted, trunk brown/white) and
  re-swapping the placed Gold_Cedar / Larch / Birch trees.
- **Leader Office interior**: cream plaster lining, dark wood wainscot, posts every 30°, picture rail, door jambs,
  plaster ceiling; scrolls darkened with indigo backing (also clan hall scrolls).
- **Arena tunnels**: stand segments that cut into the tunnels carved out with CSG (full-width tunnels now); plaster
  walls, stone base course, cobbled floor, six timber rib frames each, two hanging lanterns each.

Still to do: trunk fix, window panes, residential lanes/yards/fences, main road dressing, east foothill, low-quality
horizon (try SLIM level of detail on the mountain).

### Tree set v2: reference-style (2026-12-03)
The user supplied two tree references (`docs/references/tree_ref_anime_grove.jpg`, `tree_ref_stylised_lineup.jpg`):
clumpy stylised canopies on smooth tapered trunks, plus branchy anime broadleafs. The palette stays orange, gold and
yellow-green only (no red, blue or pure green).
- Seven meshes were generated with trunk and foliage as separate parts, so only the leaves are tinted and the trunks
  keep their own bark colour. This fixes the olive and orange trunk problem in v1.
- Asset ids: Tufted 89715495068235, Stacked 86405389592818, Puff 96907460977941, Cone 125600892218884,
  Broadleaf 135594131429075, Tiered 73957490775097, Bush 84051292432554.
- The tint test (`docs/blockout/refine_tree_tint_test.jpg`) showed that Tufted and Cone textures go olive under green,
  so those two are orange or gold only.
- 13 templates (`docs/blockout/refine_tree_lineup_v2.jpg`):
  - Tufted: Amber, Gold
  - Stacked: Gold, Lime
  - Puff: Orange, Lime
  - Cone: Amber
  - Broadleaf: Lime, Gold
  - Tiered: Amber, Lime
  - Bush: Gold, Lime
  - Tints: amber (255,158,58), gold (255,200,90), lime (176,214,84).
  - Foliage does not collide (Box fidelity). Trunks use Hull collision.
- Scripts:
  - `nlo_scripts/refine_tree_templates.luau` builds the templates with InsertService.LoadAsset (proven in a scratch place).
  - `nlo_scripts/refine_tree_swap.luau` swaps the v1 trees (Gold_Cedar, Larch, Round_Lime, Amber_Birch, Golden_Oak,
    shrubs), keeping each tree's position, yaw and height and choosing the replacement deterministically.
  - Willow, bamboo, the blossom trees and the Academy Tree_Shade stay as they are.
- To do once NLO is open:
  1. Run the templates script, then the swap.
  2. Re-run the canopy clash and door checks.
  3. Screenshot, then save.

### Natural-look pass (2026-12-03, paused by the user)
The user asked for natural-looking trees, scattered by colour so the map isn't a rainbow.
- Smooth "balloon" canopies (Puff, Stacked) and a test oak were dropped. Only leafy shapes are kept.
- Two new meshes were added:
  - Spire (112722262831083): tall jagged leaf tufts with a natural yellow-green texture.
  - Poplar (84601367738818): slim pale trunk with airy clusters.
- A teal test tree (135251624877843) was rejected.
- Colour families:
  - Lime: Broadleaf, Tiered, Spire.
  - Gold: Broadleaf, Tufted, Spire, Poplar.
  - Amber: Tufted, Tiered, Cone, Poplar.
- Bushes follow the colour of their patch.
- `refine_tree_swap.luau` now places trees naturally:
  - Colour comes from a broad noise field (patches of about 300 studs with soft borders).
  - Each patch holds groves of a single species, with 25% of trees mixed in.
  - Per tree: random yaw, ±15% height, a tilt of up to 2.5°, a small brightness and warmth jitter, and the base sunk 0.4 studs.
  - Tested on 1,633 stand-in trees in a scratch place: about 66% yellow-green, 17% gold, 17% amber (`docs/blockout/refine_tree_natural_ground.jpg`).
- **Resume here:** open NLO EXPERIENCE, then:
  1. Run `refine_tree_templates.luau`, then `refine_tree_swap.luau`.
  2. Re-run the canopy clash and door checks.
  3. Screenshot, then save.

### Tree set v2 is live in NLO (2026-12-04, saved as version 40)
- **Sources:** the sandbox assets could not be loaded into NLO ("not authorized"; the place does not own them), so all
  seven shapes were regenerated inside NLO with the same prompts.
  - The source models are in `ServerStorage.NLO_TreeSources` (Src_Tufted, Src_Spire, Src_Poplar, Src_Cone,
    Src_Broadleaf, Src_Tiered, Src_Bush), and the 13 templates are built from them.
  - Asset ids:
    - Tufted 107262568569068
    - Spire 102869295921180
    - Poplar 105398035728837
    - Cone 131741929763897
    - Broadleaf 76250098306936
    - Tiered 95891949455540
    - Bush 109935001488377
- **Swap:** 2,770 v1 trees and shrubs, plus the 213 faceted willows, are now on natural colour patches: about 65%
  yellow-green, 22% gold, 13% amber.
  - Old templates went to `NLO_Archive.Old_Tree_Templates`, and the `_Seg` sources to `NLO_Archive`.
- **De-reddening:** the Tufted texture is red-heavy, so its colours are set directly:
  - Tufted_Amber (255,240,120) and Tufted_Gold (240,255,130).
  - Cone_Amber uses (255,200,90), Tiered_Amber (255,190,78) and Poplar_Amber (255,228,112).
- **Checks:**
  - 0 canopy clashes (13 trees moved), 0 trunk clashes, 0 door blocks.
  - Every trunk is seated on the lowest ground under its footprint, with a cliff guard. 318 hillside trees that had
    dropped below their slope were restored.
- **Screenshots:** `refine_trees_v2_aerial.jpg`, `refine_trees_v2_west_hills.jpg`, `refine_trees_v2_deep_forest.jpg`.
- **Kept on purpose:** bamboo, the pink blossom trees (clan theme) and the Academy Tree_Shade.
- **Next polish, judged against `docs/NLO-art-direction.md`:**
  - Forest floor: ground cover, fallen-leaf decals, low mist in the Deep Forest.
  - Tree-jump platforms once the movement system exists.
  - Bloom threshold 1.6 → about 1.4 after checking the windows.
  - The village lawns still read as flat green between districts.

### Forest floor pass (2026-12-04, saved as version 42)
- **Terrain:** noise-shaped patches of Ground (6,457 cells) and Mud (331, at tree bases) replace LeafyGrass/Grass under
  forest trees. Terrain colours were not changed (that would be a global change).
- **New props** were generated in NLO; sources are in `ServerStorage.NLO_PropSources`. Templates:
  - Litter_Gold and Litter_Amber (leaf piles)
  - Fern_Lime
  - Rock_Standing (collides) and Rock_Small
  - Log_Fallen and Stump_Cut (both collide)
  - Mushroom_Cluster
  - Rejected first tries: a flat litter that came out wreath-shaped and an egg-shaped boulder.
- **Scatter:**
  - `Forest_Environment.Forest_Floor` holds 1,045 props around trees, coloured by the tree's family: leaf piles under
    autumn trees, ferns under green ones.
  - `Forest_Floor.DeepForest_Cover` holds 1,188 undergrowth props on a noise grid, keeping 26 studs clear around
    the clearing props.
  - All small cover is non-colliding with no shadows. Solid props avoid trunks, buildings and roads (0 on roads).
- **De-reddening:** Bush_Gold is now (235,255,130) and mushrooms (255,235,150).
- **Mist:** 14 local ParticleEmitters (`Deep_Forest_Training_Ground.Ground_Mist`) with the smoke texture,
  LightEmission 0, transparency about 0.72, slow drift. No global Lighting change.
- **Screenshots:** `refine_forest_floor_cover.jpg`, `refine_forest_floor_mist.jpg`. Total parts in NLO_World: 20,133.

### Village streets and lawns pass (2026-12-04, saved as version 45)
All of it is under `NLO_World.Environmental_Decoration`.
- **`Avenue_Dressing.Boulevard_Trees`:** 18 tree pits, each a 9x9 slate edging with a soil bed and ferns, at x ±29.
  - The trees are set between the street lanterns.
  - Gate approach (z 754–898): Broadleaf Gold, muted to (232,205,120) with per-tree jitter. They frame the
    mountain carving from the spawn.
  - North avenue (z -314 to -506): Broadleaf Lime.
  - The trees carry the attribute `Avenue=true`.
- **`Avenue_Dressing.Festival_Strings`:** 6 strings of paper lanterns between the market shop fronts, at
  z 185/310/392/455/540/598.
  - Lantern colours are parchment, crimson and amber, with ink caps.
  - Every 4th lantern has a PointLight (0.5 brightness, range 9).
  - All of it is non-colliding.
- **`Yard_Dressing`** (141 houses):
  - 831 stepping stones run from each front door.
  - 219 flanking shrubs and 140 flower patches.
  - Terrain under the paths is Ground and under the flower beds is Mud, because the Grass decoration blades hid
    the stones.
- **Residential lanes:** an MST per district joins each house's path end. Edges that cross houses cost more,
  so lanes route around lots.
  - About 3,771 terrain cells were painted Ground, 6–9 studs wide.
  - Areas 2 and 3 are linked to the main avenue.
  - The far districts are not linked yet.
- **`Village_Groves`:** 243 trees and 290 bushes in clumps between lots (noise at 75 studs).
  - Colour comes from the shared family noise (seed 17.3), so the village matches the nearby forest patches.
  - The scatter avoids houses and canopies, and doors by at least 8 studs.
- **Bush retint:** the bush texture is orange-heavy, so the tint multiplier now keeps red low:
  - Bush_Lime (128,222,92)
  - Bush_Gold (188,226,96)
  - Applied to all 1,109 bushes and to both templates.
- **Heads-up:** `refine_tree_swap.luau` renames by template name across the whole workspace. Re-running it would
  re-pick the avenue, yard and grove trees too. Exclude `Avenue_Dressing`, `Yard_Dressing` and `Village_Groves`
  first.
- **Screenshots:** `refine_village_gate_boulevard.jpg`, `refine_village_festival_street.jpg`,
  `refine_village_front_yard.jpg`, `refine_village_groves_aerial.jpg`, `refine_village_lane_eye.jpg`.
- **Next:**
  - Lanes for the far districts (1, 4–10).
  - Landmark silhouettes.
  - More logs and stumps in the Deep Forest.
  - The open lawn between districts.

### Landmark silhouettes pass (2026-12-04, saved as version 47)
**NLO emblem (original):** three parchment peaks under a crimson sun, in an ink field with a parchment ring and a
gold rim. It is used on the gate plaque, the banners, the office roundel and the arena floor.

- **`Main_Entrance.Gate_Dressing`** (153 parts):
  - Ink eave fascia.
  - Four upswept tile eave flares with gold tips.
  - Curled ink ridge finials and a gold ridge band.
  - An emblem plaque on both faces.
  - Four crimson emblem banners.
  - Two giant crimson lanterns with tassels.
  - Four stone lanterns on a new cobble approach, painted into the terrain at x ±36, z 1024–1088.
- **`Leader_Office.Office_Crown_Dressing`** (128 parts):
  - Gold trims under both eaves.
  - Upswept flares: 8 per eave.
  - An octagonal crown pavilion with a hip roof and gold-tipped corner flares.
  - A spire with seven gold rings, a gold orb and a crimson flame, topping out at y 140.
  - An emblem roundel facing the avenue, and two porch banners.
  - **Originality note:** the round red office in front of a carved-face cliff sits close to a famous anime
    layout. The crown, flares and emblem push it toward NLO's own look. A fuller redesign is the user's call.
- **`Exam_Arena.Arena_Dressing`** (479 parts):
  - A slate fight-ring curb (r 70, 48 segments, collides).
  - The emblem inlaid at centre, reading correctly from the east entrance.
  - Four rim banner masts with crimson streamers.
  - Two crossing lantern lines over the ring, about 90 lanterns in total, with every 6th lit.
- **Leaders_Mountain:** a Slate ledge band (583 cells at y 136–176) was repainted Rock. A faint grey streak is
  still visible at that ledge from the avenue, so it needs a closer look later.
- **Screenshots:** `refine_landmark_gate.jpg`, `refine_landmark_gate_approach.jpg`,
  `refine_landmark_leader_office.jpg`, `refine_landmark_arena_aerial.jpg`, `refine_landmark_arena_lanterns.jpg`,
  `refine_landmark_arena_emblem.jpg`.

### Plaza and deadwood pass (2026-12-04, saved as version 49)
- **`Central_Plaza.Plaza_Centrepiece`:**
  - The Elder Tree: Broadleaf ×1.55, about 42 tall, tint (240,205,112).
  - A two-tier slate dais (dia 36 and 28, collides).
  - A sacred rope around the trunk with zigzag paper streamers.
  - Four stone lanterns.
  - The old puffball `Plaza_Tree` was moved to `NLO_Archive`, not deleted.
- **Plaza floor:** a cobble ring (r 42–50) and four spokes painted into the Pavement terrain (320 cells).
- **`Plaza_Centrepiece.Planter_Groves`:** 4 slate-edged planters on the diagonals at r 74, each with a Tiered or
  Spire Lime tree and three bushes.
- **`Plaza_Centrepiece.Mission_Board`:** a roofed notice board with parchment notices and crimson seals, at
  (26, 0, -30) facing the centre. Attribute `Purpose`: a placeholder for the campaign's mission board.
- **`Forest_Floor.DeepForest_Deadwood`:**
  - 30 fallen logs: 23 scaled ×1.9 and the rest ×1.4 or ×1.0 where space was tight.
  - 40 stumps and 56 ferns.
  - Everything is seated on the terrain normal, clear of trunks and colliders, and at least 22 studs from the
    clearing props.
- **Screenshots:** `refine_plaza_elder_tree.jpg`, `refine_plaza_aerial.jpg`, `refine_forest_deadwood.jpg`.
- **Still open:**
  - The plaza pavement is mostly open: market stalls or event props could go there, depending on gameplay.
  - The cobble inlay is subtle (grey on grey).

### Far lanes, clan districts and training grounds (2026-12-04, saved as versions 52 and 53)
- **Far lanes:**
  - Areas 4 and 6–10 are linked to the nearest Cobblestone/Pavement road (244–413 studs; 1,227 cells).
  - Area 1 is linked to Area 2 (482 studs) and Area 5 to Area 3 (173 studs). The routes avoid compounds and
    the arena.
- **Clan districts** (all five):
  - `Yard_Dressing/Clan_<name>`: 782 stepping stones, shrubs, 129 flower beds.
  - Lanes: an MST joins each house to the gate–centre–hall axis (5,462 cells painted).
  - `Clan_Dressing.Clan_Groves`: clan-themed trees and bushes, keeping a 14-stud corridor clear along the axis.
    - Blossom: blossom trees.
    - Shadow: tiered and spire lime trees, plus bamboo.
    - Ember: amber trees.
    - Hound: gold trees.
    - Moonlit: poplar and spire trees.
  - `Clan_Dressing.Clan_Banners`: nobori banners along the axis. Each clan has an original symbol and a field
    colour from the palette:

    | Clan | Field | Symbol |
    |---|---|---|
    | Blossom | parchment | crimson five-petal flower |
    | Shadow | ink | cyan slash and dot |
    | Ember | crimson | amber rising flame |
    | Hound | jade | parchment three dots |
    | Moonlit | cobalt | parchment crescent |
- **Training grounds** (`Ground_Dressing` in each):
  - A two-deck wooden training tower with climbable TrussPart ladders, a tile roof and an emblem flag.
  - TG1 and TG3 get a 12-pole stepped jump field (TG2 already had poles).
  - Three standing boulders for cover in each ground.
  - About 30 frame trees outside each fence, plus emblem banners at the entrance.
- **Screenshots:** `refine_clan_ember_lane.jpg`, `refine_clan_blossom_lane.jpg`, `refine_clan_moonlit_lane.jpg`,
  `refine_training_ground_1.jpg`.
- **Next:**
  - Building detail: window panes.
  - The east foothill and the horizon.
  - A performance pass.
  - Then the Leader Office redesign talk, and the description, thumbnails and video.

## Windows, horizon, performance and Leader's Keep V2 (v55 to v58, 2026-12-04)

- **Windows:**
  - Paper bands (395 parts) now use the generated MaterialVariant `NLO_Shoji_Clean` (base SmoothPlastic, 6 studs per
    tile, colour 255,250,236). Upper floors use `NLO_Shoji_Clean3`, which has a cross bar.
  - The earlier `NLO_Shoji_Paper` variants looked stained, so they are no longer used.
  - Slat bands (555 parts) use `NLO_Koshi_Slats` on Wood.
  - All window bands are non-colliding, non-query and cast no shadow (they sit inside the walls).
- **Horizon:**
  - `Natural_Boundaries.Horizon_Ranges`, a Persistent model, holds 64 copies of the generated peak mesh
    (`ServerStorage.NLO_Templates.Horizon_Peaks`, asset 87818273861196).
  - Near ring: 30 peaks at r 2300–2600. Far ring: 34 peaks at r 3000–3500.
  - Heights are about 600–1,900 studs, with taller peaks in the north arc. Bases sit 14% below y 0.
  - The peaks don't collide, can't be queried and cast no shadow. The existing Atmosphere hazes them, and Lighting was
    not changed.
- **Performance** (per-part settings only, no global settings):
  - CanTouch is off on all 15,661 parts that had it; there are no scripts in NLO_World.
  - 961 tiny decor parts (size magnitude under 3, training grounds excluded) are non-colliding, non-query and cast no
    shadow.
  - 395 more small parts no longer cast shadows.
  - 3,006 foliage and bush meshes are non-query.
  - 3,294 colliding meshes (trunks, rocks and logs) moved from Default to Hull collision fidelity.
  - Leaders_Mountain face models are Persistent.
  - These models use `LevelOfDetail = StreamingMesh`: Exam_Arena_Stadium, Leader_Office_V2, Main_Gate, Gate_Dressing
    and Ninja_Academy. This keeps them visible beyond the 1,024-stud streaming radius.
  - Totals went from 15,878 to 14,397 colliding parts, 18,951 to 14,464 queryable and 21,659 to 19,353 shadow-casting.
  - The lights were already lean (192, no light shadows, range 20 or less), so they were left alone.
- **Leader's Keep V2:**
  - `Administrative_District.Leader_Office_V2` replaces the round tower with a three-tier square keep:
    - A slate podium (136 square) with front stairs.
    - Tier 1 (half 58, y 4–40) with timber posts, shoji bands, a crimson door frame, a noren curtain and a porch with
      a gable, the plaque 導館 and two lanterns.
    - A walkable balcony at y 52, then tier 2 (half 44, y 52–78).
    - A front gable carrying the original village roundel, which was re-used from V1.
    - A second balcony at y 88.75, then the tier 3 crown room (half 22).
    - A crown roof with a gold fascia, and a spire up to about y 141.
    - All roofs are true hip roofs (4 wedges and 4 corner wedges each) with hip ridges and broad upswept corner flares
      with gold tips. Four corner lanterns sit under the first roof.
  - The original ground-floor interior is cloned inside, and the floor levels match V1.
  - About 520 parts.
  - **V1 is archived, not deleted:** `ServerStorage.NLO_Archive.Leader_Office_V1_Round`. To swap back, move it into
    Administrative_District (renamed `Leader_Office`) and move V2 out.
- **Still open:**
  - The carved faces on the Leaders_Mountain cliff are the remaining strong echo of a famous anime village layout. This
    is a redesign talk for the user.
  - The cliff streak at y ≈ 155.
- **Screenshots:**
  - `refine_windows_shoji_close.jpg`, `refine_windows_festival_street.jpg`
  - `refine_horizon_aerial.jpg`, `refine_horizon_street.jpg`
  - `leader_keep_v2_front.jpg`, `leader_keep_v2_porch.jpg`, `leader_keep_v2_aerial.jpg`
  - Thumbnail drafts in `docs/marketing/thumbnails/`; the description draft is in
    `docs/marketing/NLO-experience-description.md`.

## Cliff Sanctuary: the carved faces are replaced (v59 to v61, 2026-12-04)

- **Archived, not deleted:** the four `Leader_Face_*` models are now in
  `ServerStorage.NLO_Archive.Leaders_Mountain_Faces_V1`. The four alcoves they sat in are reused:
  - Alcove openings: x −300…−175, −140…−15, 20…145 and 180…305.
  - Floor y 177, ceiling y 338, back wall at z −909. The cliff base is at z −849.
- **`Leaders_Mountain.Cliff_Sanctuary`:**
  - **Waterfall_West and Waterfall_East** (x −237.5 / 242.5):
    - Two-stage falls: from the terrace lip (y 363) to the cave ledge (y 177), then down to the ground.
    - Parts: a deep back column, a translucent sheet, a veil, white streaks and edge fringe, ripple bands, a lip
      roll, ledge and base foam, and mist ParticleEmitters.
    - The lower column is opaque and stands 12 studs proud of the rock so cliff bulges can't hide it.
    - A terrain gorge with a stream on the terrace feeds each fall. Each has a terrain-water pool with a rock bed at
      the base.
    - The cave behind each fall holds a spirit shrine: an altar, a cyan neon orb with a light, and two stone lanterns.
  - **Temple_West and Temple_East** (inner alcoves, x −77.5 / 82.5):
    - Timber floor at y 177.4.
    - A two-tier hall: tier 1 is 92×38 with crimson veranda columns, shoji and a hip roof with flares; tier 2 is 60×22
      with a hip roof, gold ridge and flame finials.
    - Four lanterns and two 66-stud banners hanging from the alcove ceiling.
  - **Gallery:** a cantilevered walkway (x −140…145, z −849…−829) on diagonal struts, with a crimson railing and
    lanterns.
  - **Pillar_Emblem:** the village roundel at 28 studs across on a slate boss with a gold ring, on the central pillar at
    y 268.
  - **Switchback_Stair:** a timber scaffold tower (x ±28, z −829…−815) with 10 flights in two lanes. Each flight has an
    invisible collision ramp, decorative steps and stringers, a handrail on the open lane, and landings at x ±24. The top
    lands on the gallery at x −24. Raycast check: no gaps.
  - **Rope_Bridges:** sagging plank-and-rope bridges from the gallery ends to the cave lips. Rock was carved along their
    paths, and a carved rock ledge continues behind each fall into the shrine cave.
- **Terrain:**
  - Limestone in the cliff region (x −400…424, z −1100…−760) is now Rock. This removed the pale "cliff streak" smears.
  - Rock was carved in front of the gallery band and the hall fronts.
- Two Tiered_Lime trees moved from the stair footprint to x −58.
- **Screenshots:** `cliff_sanctuary_wide.jpg`, `cliff_sanctuary_temples.jpg`, `cliff_sanctuary_waterfall.jpg`,
  `cliff_sanctuary_stair.jpg`, `cliff_sanctuary_gallery.jpg`. New thumbnail draft:
  `marketing/thumbnails/thumb_keep_sanctuary.jpg`.

## Base polish pass (v63, 2026-12-04)

- **Cliff Sanctuary:**
  - Rock was cleared around both temple halls (x ±62 of each hall, y 201–247, z −916…−850). The west hall's roof
    corner no longer touches the central pillar.
  - `Lantern_Cascade_West` and `Lantern_Cascade_East` fill the dark upper alcoves:
    - 8 cords per alcove, 30–72 studs long, hanging from the alcove ceiling.
    - 66 crimson, parchment and amber lanterns in total.
    - 2 warm lights per alcove.
- **`Central_Plaza.Market_Stalls`:**
  - 8 original stalls at r 84, at 24° and 66° in each quadrant. The 45° spots belong to the planter groves.
  - Each stall faces the Elder Tree.
  - The 8 kinds:

    | Stall | Sign | Goods and extras |
    |---|---|---|
    | Tea | 茶 | Teapots, stools, a parasol |
    | Sweets | 菓子 | |
    | Fruit | 果物 | |
    | Scrolls | 巻物 | |
    | Masks | 面 | Pinwheels |
    | Lanterns | 灯 | |
    | Tools | 道具 | |
    | Fish | 魚 | Ice tray |

  - Every stall has a deck, posts, a counter, a back board with shelves and a front beam.
  - Roofs are either tile or a striped awning in the palette.
  - Each has noren curtains, a gold-framed kanji sign board and a corner lantern (lit on every second stall), plus
    crates beside it.
  - The structure collides; small goods don't.
- **`Central_Plaza.Plaza_Inlay`:** 222 flush non-colliding parts:
  - A dark slate ring at r 102.5 with a brass line at r 105.
  - A slate ring at r 21 with a brass line at r 23 around the dais.
  - Eight tapered slate sun rays (r 24.5–41) with brass tips, set between the axis roads and the diagonals. They echo the
    sun in the village emblem.
- **Not done:** the bloom change (Lighting.Bloom threshold about 1.2–1.5). It's a global change and still needs the
  user's OK.
- **Screenshots:** `polish_alcove_lanterns.jpg`, `polish_market_stall_tea.jpg`, `polish_plaza_market_inlay.jpg`.
- **Bloom (approved by the user, 2026-12-04):**
  - `Lighting.Bloom` changed from threshold 1.6, intensity 0.6, size 28 to threshold 1.3, intensity 0.5, size 24.
  - The old values are stored on the effect as the `Prev_Threshold`, `Prev_Intensity` and `Prev_Size` attributes, so
    the change can be undone.
  - Daytime (ClockTime 14) shows no washout. A temporary dusk check at ClockTime 19.2 showed warm porch and lantern
    pools; ClockTime was set back to 14.
  - Screenshot: `polish_bloom_dusk_keep.jpg`.
  - Note for day/night later: the lantern bodies are SmoothPlastic, so they don't self-glow at night. Swap them to dark
    Neon at night when a day/night cycle exists.
