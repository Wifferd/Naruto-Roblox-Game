# NLO model and map audit (2026-12-22)

**What this is based on:** the build records in `docs/NLO-map-layout.md` and `docs/NLO-refine-pass.md` (up to v144).
**The place itself was not opened.** This was a cloud session with no Studio connection, so no model was looked at and no
mesh was measured. Treat every grade as "worth checking first", not as a review. Brief 09 starts by confirming it live.

Grades: **A** hero quality on record · **B** good, needs polish · **C** below the bar, or thin for its size.

## Landmarks

| Model | Record | Grade | Main weakness on record | What to do |
|---|---|---|---|---|
| Main gate and dressing | 50 + 153 parts | B | Roof is flat wedges with added flares | Curved tile roof and ridge ornaments as meshes. **Done in Blender, waiting for brief 11** |
| `Leader_Hall_V3` | about 2,400 parts | A | Heavy for one building | Merge the repeated roof ribs and posts into meshes |
| Ninja Academy | 83 parts for a 130 × 60 hall | C | Large plain walls, few details | **Remodelled in Blender**, waiting for brief 10 |
| Library | 29 parts for 65 × 55 | C | Reads as a plain box, shutters only | **Remodelled in Blender**, waiting for brief 10 |
| Hospital | 74 parts, three storeys | C | Repeated window bands, blank sides | **Remodelled in Blender**, waiting for brief 10 |
| Exam Arena | 596 + 479 parts | B | Faceted outer wall | Buttresses and roofline ornaments. **Done in Blender, waiting for brief 11** |
| Leaders' Mountain, Cliff Sanctuary | terrain + parts | A | Front foam dashes sink at the lip (open item) | Brief 03 |
| Perimeter wall, 12 towers | 560 parts | B | Same bay repeated for about 7,700 studs | Vary towers, add props at the foot |

## Village

| Model | Record | Grade | Main weakness on record | What to do |
|---|---|---|---|---|
| Ramen shop and cook | detailed | A | None recorded; this is the quality reference | Match the rest to it |
| 8 market stalls | detailed | A | None recorded | Keep |
| 11 street shops | 2 templates | C | Solid, so no interiors; two shapes for the whole street | Open fronts, more roof shapes |
| 141 houses | 5 templates | C | Solid; same five shapes everywhere | Roof add-ons, yard props, a few open interiors |
| 5 clan districts (133 homes) | same house templates + `Clan_Hall` | B | Districts differ by colour and banner more than by shape | One roof or gate detail per clan |
| 37 street lanterns | simple, dim | B | Lantern bodies don't glow at night (noted in v63) | Replace with a lantern mesh that has a glow part |
| Central plaza | tree, stalls, inlay | B | "Mostly open", on the open list | Rest spots, a bell or gathering point |

## Nature and training

| Model | Record | Grade | Main weakness on record | What to do |
|---|---|---|---|---|
| Trees, 13 templates | generated meshes | B | Canopies have no jump platforms | Brief 03 |
| Rocks, logs, ferns | generated meshes | B | `Rock_Standing` repeats | Add clusters |
| Terrain roads and paving | stock textures | C | Photographic next to painted buildings | Brief 03 |
| Training grounds 1–3 | posts, poles, towers | B | Thin on striking and throwing targets | Dummies and targets |
| Deep Forest | 420 trees, 1,188 props | B | Few landmarks to steer by | Shrines along the trail |
| Horizon peaks | 64 copies of one mesh | B | One silhouette repeated | A second peak shape |

## Emptiest areas, in order

1. **Lawns between districts**, listed as open more than once ("flat green", "open lawn between districts").
2. **The main road**: 70 wide and "very wide and empty".
3. **The plaza floor** outside the stall ring.
4. **Residential yards**: paths and flowers, but no signs of people living there.
5. **Rooftops**: the whole movement kit is about roofs, and nothing is recorded on them.
6. **People**: the cook is the only NPC on record. This is probably the biggest gap in how alive the village feels.

## Things in the docs that disagree

- Stage 7 says `NLO_DayNight` runs a day/night cycle. The v63 note says "when a day/night cycle exists". Check whether the
  script is still there and running.
- Lamps were tagged `NLO_NightGlow` in Stage 7, but the newer lantern bodies are recorded as not glowing at night. They
  probably need the same tag.
- `CLAUDE.md` and the Blender skill point to `tools/blender/build_rook_brazier.py`, `build_waterfalls.py` and
  `assets/blender/…`. None of them are in the GitHub repo. If they exist only on the Studio computer, commit them.
