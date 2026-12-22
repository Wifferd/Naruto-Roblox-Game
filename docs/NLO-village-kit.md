# NLO village kit v1 (2026-12-22)

15 original props for the empty areas listed in `docs/NLO-model-audit.md`. Placement is brief 09.

- **Meshes:** `assets/blender/village_kit/<Asset>/<Asset>_v1.glb`
- **Reference sheets** (front, side, back, three-quarter, with a 5-stud figure): `<Asset>_sheet.jpg` in the same folder
- **All together:** `assets/blender/village_kit/Village_Kit_family.jpg`
- **Source:** `tools/blender/build_village_kit.py` and `nlo_kit.py`. Everything is generated, so a change is an edit and a re-run.

**Status: modelled and checked in Blender only. Not yet imported into Roblox Studio.** Import scale, facing, collision, look
under the game's lighting and performance are untested until brief 09 runs.

## Assets

Sizes are Roblox X × Y × Z in studs. All 15 together are 39,096 triangles.

| Asset | Purpose | Size | Triangles | Colliders to build in Studio | Glow part |
|---|---|---|---|---|---|
| `Fire_Watch_Tower` | Tall timber lookout with a bronze bell. A skyline marker and a jump target for the open lawns. | 19.7 × 47.9 × 19.8 | 4,920 | 4 leg boxes, 1 platform, 3 rail boxes, roof wedges. Ladder: invisible `TrussPart` on the front | yes (lantern) |
| `Roofed_Well` | Stone well with a tiled gable roof, pulley and bucket. A small centre for each residential lawn. | 13.4 × 13.3 × 9.6 | 4,664 | 1 cylinder for the well, 2 posts, 2 roof wedges | no |
| `Wayside_Shrine` | Little raised shrine with a rope, paper streamers and an offering box. Marks lanes and forest paths. | 11.2 × 12.3 × 11.6 | 3,722 | 2 step boxes, 1 body box, 2 roof wedges | no |
| `Stone_Lantern` | Carved six-sided garden lantern with a warm fire chamber. | 4.8 × 8.2 × 4.3 | 870 | 1 box, 2.4 × 7 × 2.4 | yes |
| `Lantern_Post` | Street post with a curved arm, small tiled cap and one hanging paper lantern. | 5.5 × 12.6 × 3.8 | 1,490 | 1 box on the post only | yes |
| `Roof_Water_Tank` | Round stave water tank on stilts. Breaks up flat rooflines and gives rooftop runners cover. | 8.4 × 13.8 × 8.8 | 2,952 | 1 cylinder for the tank, 4 leg boxes, 1 cylinder for the roof | no |
| `Market_Handcart` | Two-wheeled handcart loaded with rice sacks, a barrel and a crate. | 6.8 × 5.8 × 12.0 | 3,480 | 1 box for bed and load; handles don't collide | no |
| `Training_Dummy` | Straw striking dummy with rope binding, padded arms and a plain painted target disc. | 5.4 × 6.9 × 4.4 | 2,288 | 1 box, 2.4 × 6.9 × 2.4 | no |
| `Throwing_Target` | Leaning A-frame with a layered straw target and three stuck throwing blades. | 4.8 × 7.3 × 6.7 | 1,388 | 1 tilted box behind the disc | no |
| `Garden_Pond_Bridge` | Koi pond ringed with stones under a small vermilion arched bridge. The lawn centrepiece. | 32.4 × 9.4 × 20.5 | 4,182 | 5 tilted boxes along the deck, 2 side rails; stones Hull if split, otherwise none. Water does not collide | no |
| `Supply_Stack` | Barrels, crates and sacks grouped as one prop for shop sides and training sheds. | 8.0 × 4.8 × 6.2 | 2,380 | 3 boxes: crates, big barrel, small barrel | no |
| `Tea_Bench_Parasol` | Low bench with a crimson cloth and a big paper parasol. A rest spot for the plaza and avenue. | 11.2 × 10.9 × 11.2 | 2,324 | 1 box for the bench, 1 for the pole; canopy doesn't collide | no |
| `Bamboo_Fence` | 12-stud fence module. Posts sit on the module ends, so sections tile without gaps. | 13.1 × 5.6 × 1.1 | 1,244 | 1 box, 12.7 × 5.2 × 0.8 | no |
| `Laundry_Line` | Two bamboo poles with hanging cloth. Puts signs of daily life in the residential yards. | 14.8 × 8.7 × 4.8 | 2,680 | 2 pole boxes; cloth doesn't collide | no |
| `Mossy_Rock_Cluster` | Three leaning faceted boulders with moss caps. Breaks up flat lawns and hides terrain seams. | 8.9 × 5.6 × 5.6 | 512 | Hull, or 3 boxes | no |

Triangle limits come from `nlo-blender-mcp`: hero under 5,000, repeated under 1,500. The two lanterns, target, fence and
rocks meet the repeated limit. The handcart, supply stack, dummy, tank, bench and laundry line are between the two, so use
them in the counts given in brief 09, not by the hundred.

## Shared look

- **One 512 × 512 palette texture** for the whole kit. Each of the 20 colours runs from a cool shadow to a warm light in
  soft steps, which gives the 2–3 painted tones the style contract asks for.
- **Painted shading is baked in:** contact shadows, lighter tops and lighter bevelled edges.
- **Materials:** roughness 0.92, metal 0. Nothing shines, including iron and brass.
- **Roofs** share one generator: concave sweep, lifted corners, round cover tiles, ink ridges.
- **New ornament:** ridge ends carry a rising wave that curls over a gold bead. It is original to NLO.
- No text, crests or symbols anywhere. The target rings are plain circles.

## Model hierarchy in Studio

```
<Asset>            Model, pivot at the base centre, front = −Z
├─ <Asset>_Body    MeshPart, Anchored, CanCollide/CanTouch/CanQuery off, palette texture
├─ <Asset>_Glow    lanterns only: MeshPart, CastShadow off, tag NLO_NightGlow
└─ Colliders       invisible boxes from the table, CanQuery on so wall-run and climb can see them
```

- `Body` is the PrimaryPart. `RenderFidelity` Automatic.
- **Glow:** set `DayColor`, `DayMaterial` and `NightColor` like the existing `NLO_NightGlow` parts. Add a PointLight only on
  every second or third lantern (brightness about 0.5, range 16–20), as on the street today.
- **Laundry cloth** is part of `Body`, so it doesn't move. Splitting it out for the `NLO_Cloth` sway is a good v2.
- **Pond water** is a flat painted surface, not Terrain water.
- **Fence runs:** space `Bamboo_Fence` modules 12.7 studs apart, so end posts stand side by side. At 12 the posts share the
  same space and flicker.
- No rig: these are static props.

## What was checked

| Check | Result |
|---|---|
| Closed surfaces (no holes), no zero-area faces | 15 of 15 |
| Every piece touches another and reaches the ground | 15 of 15 (two roofs fixed on a second, stricter pass) |
| No faces lying on each other, which would flicker (sampled on a fine grid) | 15 of 15 |
| Triangle budget | 15 of 15 |
| Exported file: size, triangle count, normals, UVs, one texture, no leftover scale or rotation | 15 of 15 |
| Looked at from the front, side, back and three-quarter, and together on one lawn | done, 3 rounds of fixes |
| Studio import, scale, facing, collision, game lighting, phone performance | **not done** |
