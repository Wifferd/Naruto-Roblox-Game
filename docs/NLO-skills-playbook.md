# NLO skills playbook (give this to any Claude building NLO)

You are building NLO in Roblox Studio through the Roblox Studio MCP server. Before you touch anything, read this
playbook, the workflow document the user gives you, and `CLAUDE.md`. The skills live in `.claude/skills/`. Load a skill
with the Skill tool **before** you start the work it covers, not after, and follow it over your own memory: Roblox
changes faster than training data.

## 0. Ground rules that apply to every skill

1. **Session start.** Call `list_roblox_studios`, confirm the right place is open, and call `list_roblox_skills` /
   `get_roblox_skill` for Studio's own built-in skills (`rbx-docs-search`, `rbx-scene-analysis`, `rbx-perf-profiling`,
   `rbx-unit-test`, `rbx-debug` …). They are current and come from Roblox; use them alongside the repo skills.
2. **Original only.** Inspired by a ninja village, but every name, face, emblem, crest, logo and symbol is NLO's own.
   Never recreate a specific anime's characters, art, places or symbols, even renamed.
3. **One writer per area.** Only one session writes to a given folder of the place. No play mode while another Claude
   is building; verify in Edit mode (raycasts, overlap checks, `screen_capture`).
4. **No global changes** (Lighting, workspace, StarterPlayer, Camera) unless the workflow assigns them to you.
5. **Report every stage**: what you built, where (folder), part/triangle count, what you verified, what is left.

## 1. First-time setup (do once, before any code)

| Skill | How to use it |
|---|---|
| `roblox-skills-setup` | Run first. This PC currently has **no** Rojo, Lune, Selene, StyLua, Wally or real Python (only the Windows Store stub). Blender 4.5 is installed in `C:\Program Files\Blender Foundation`. Portable Node.js is in `C:\Users\mumin\tools\node`. Let the skill install the missing tools (ask the user before each install) and write each skill's `LOCAL.md`. Finish with its smoke test. |
| `roblox-mcp` / `roblox-studio-mcp` | How to drive Studio: the tool map, `execute_luau` rules (stateless, chunk big work with `task.wait()`), captures, playtests, permission errors. Re-read before every building session. |
| `roblox-tooling` / `roblox-rojo` | Set up the Rojo project so code lives on disk and syncs into Studio (`rojo serve`). Use `rojo syncback` to pull existing Studio scripts (for example Glitchless) onto disk once. |

## 2. Luau coding: the rules

| Skill | How to use it |
|---|---|
| `roblox-code` | **The coding contract.** Code lives on disk, never edited inside Studio over MCP. Every change passes four gates before Studio sees it: `rojo build`, `lune run test`, `selene`, `stylua --check`. Pure rules go in `src/shared/Core/` with headless specs; every tunable in `src/shared/Config/`; all remotes declared in one `Net.luau`; cosmetics are pcall-isolated and can never break gameplay; the server owns all game state. |
| `roblox` | Router: when a task spans systems, load this first and let it point to the specialists. |
| `roblox-luau` | Script vs LocalScript vs ModuleScript, the `task` library (never `wait()`), strict typing, selene/luau-lsp checks. |
| `roblox-core` / `roblox-architecture` | Where each script runs and loads: containers, RunContext, startup order, `require` cycles, streaming. Decide this before writing a system. |
| `roblox-networking` + `roblox-security` | Every RemoteEvent: validate type → range → ownership on the server, rate-limit, never trust the client. Run a `roblox-security` audit before each publish. |
| `roblox-data` / `roblox-datastores` | Player saves (ninja rank, unlocked jutsu, clan, cosmetics): session locking, retries, migrations, Studio-vs-live data separation. |
| `roblox-input` | Keyboard, touch and gamepad for running, wall-run, double jump and abilities. Every action works on phone and controller. |
| `roblox-camera` | Fast third-person chase camera for running and rooftop jumping, occlusion handling, shake that never drifts. |
| `roblox-physics` | Movement feel (dashes, wall-run, grapple) with movers/constraints, network ownership, collision groups. |
| `roblox-npc-ai` / `roblox-npcs` | Villagers, shopkeepers, training dummies, enemies: PathfindingService, patrols, many-NPC cost. |
| `roblox-text` | Chat, filtering of anything a player types (names, signs). |
| `roblox-teleport` | Only if NLO splits into several places (missions, arenas). |

## 3. Hyper-realistic world design

Realism on Roblox comes from **lighting, materials and silhouette**, not part count. NLO must still run on phones, so
every realism choice is checked against `roblox-performance`.

| Skill / tool | How to use it |
|---|---|
| `roblox-building` | Load before every build phase. Its traps are mandatory: snap sizes to 0.125/0.25/0.5, inset coplanar faces 0.01 to stop flicker, invisible box collision under detailed meshes, anchor props, inspect every store asset's full hierarchy for hidden scripts. |
| **Lighting (realism core)** | `LightingStyle = Realistic`, `PrioritizeLightingQuality` per the skill, raise `EnvironmentDiffuseScale`/`EnvironmentSpecularScale` and lower Ambient to match, `Atmosphere` (Density/Offset/Haze/Glare) for depth, one `ColorCorrectionEffect`, subtle `Bloom` and `SunRays`, a `ColorGradingEffect` (never the Retro tonemapper). Keep PointLights dim (≈0.25 brightness, range ≈16) and merge clustered bulbs. Lighting is a global change: only the session the workflow names may touch it. |
| **Materials** | Real materials (Wood, WoodPlanks, Slate, Cobblestone, Brick, Fabric, Grass…) plus `MaterialVariant`s with PBR maps from `generate_material`; read back the variant name it returns. `SurfaceAppearance` on meshes for roughness/metalness/normal detail. |
| `roblox-texture-gen` | AI textures for specific props (weathered wood, cloth banners with NLO's own emblems, stone carving). |
| Studio generators | `generate_mesh` (one textured hero prop; bound size and triangles), `generate_procedural_model` (buildings and blockouts with meaningful part names), `generate_scene` (fill a bounding box), `generate_material`. If a job ID comes back, `wait_job_finished`. Look at every result from top, bottom and the facing side before keeping it. |
| `search_asset` / `insert_asset` | For common props (trees, rocks, lanterns). Prefer the user's own inventory; for store assets read the whole hierarchy, and get the user's consent for paid or other-owner assets. |
| Terrain | Hills, cliff behind the monument, river, grass and paths with Terrain materials where it looks better than Parts; place props by raycast one frame after writing terrain. |
| `roblox-performance` | Budgets: draw calls, triangles (split mesh groups over 20,000 triangles), streaming (`StreamingEnabled`, sensible radius), mobile memory. Check the lowest and highest Editor Quality Level before signing off any scene. Use Studio's `rbx-scene-analysis` and `rbx-perf-profiling`. |

## 4. Reference points (so nothing drifts)

- **The coordinate contract.** The workflow's fixed numbers (ground height, zone rectangles, entrance points, origin)
  are law. Read positions back from Workspace every call; never trust coordinates from chat history.
- **Scale.** The default avatar is ~5 studs tall (eye ~4.5). NLO's own rules: doorways ≥ 10 × 12, main street 60–80
  wide, side streets 30–40, rooftops 10–25 studs apart for jumping. Keep a 5-stud **scale dummy** (anchored,
  non-colliding, in your own folder) next to whatever you are building and screenshot against it.
- **Anchors.** Every Model has a PrimaryPart; build sub-parts as offsets from that anchor's CFrame, never from guessed
  world coordinates. `Model:GetBoundingBox` is pivot-oriented: measure world extents from part corners.
- **Visual references.** Before building a zone, write a short reference sheet: silhouette, 3–5 colours, materials,
  roof style, height range, and the real-world architecture it draws on (Edo-period machiya, temples, torii, castle
  walls) rather than any anime frame. Check progress with `screen_capture` from fixed camera points (an overhead view,
  the main-gate view, a street-level view) so every stage is compared from the same spot.
- **Animation references.** `roblox-animation` can match a reference pose; poses must be generic or original, never
  traced from a specific anime character's signature moves.

## 5. Characters, motion, effects, sound, UI

| Skill | How to use it |
|---|---|
| `roblox-animation` | Run, sprint (arms-back ninja run as a generic style), wall-run, flips, hand-seal poses (original sequences), idles, emotes. Authored headlessly in Blender from a JSON pose spec; review the contact sheet/GIF before upload. |
| `roblox-animation-vfx` | Playing those animations correctly in game: Animator, priorities, blending, replication; particles, trails, Highlight cleanup. |
| `roblox-vfx` | Jutsu-style effects (fire, wind, lightning, water, smoke clones), dash trails, impacts, auras: author in its simulator, polish pass, export as a Studio kit. All effects original; tune particle counts for phones. |
| `roblox-sfx` / `roblox-audio` | Footsteps per material, wind, village ambience, cicadas, wooden doors, effect sounds, music. `roblox-sfx` proves each sound loads and has a real length before it is used; `roblox-audio` wires spatial audio and the audio graph. |
| `roblox-ui` | HUD (health, chakra-style energy bar with an original name, stamina), menus, shop, inventory, settings (include Glitchless's "Share performance data" toggle). Made from a JSON spec with a PNG mockup first; mockup and in-game build come from one tree. |
| `roblox-user-interfaces` | Responsive layout for phone/tablet/PC/console, world-space UI (shop signs, NPC name tags). |

## 6. Orchestrating the build

| Skill | How to use it |
|---|---|
| `roblox-build-orchestrator` | Run the build as logged stages with the 30-minute stall rule and a debts gate (the run cannot finish with known defects). **Fan out the asset block** (meshes, materials, UI, animation, VFX, SFX) to subagents; **keep every Studio write on one thread.** It needs real Python and its agents installed (via `roblox-skills-setup`). It mentions `create-roblox-game`, `roblox-3d-model` and `roblox-map`, which this repo does not have: use `roblox-building` and the Studio generators for those stages, and say so in the ledger. |
| `roblox-game` | Genre playbook and game-design checklist: core loop (explore → train → missions → rank up), onboarding, retention hooks. Use it to write the design spec before code. |

## 7. Testing, launch and growth

| Skill | How to use it |
|---|---|
| `roblox-testing` / `roblox-debugging` | Unit specs under Lune for pure Core modules; TestEZ/`rbx-unit-test` for engine code; reproduce bugs, read `LogService`/Output, prove a fix. |
| Glitchless (installed) | Already in the place. Add `Glitchless.setZone(player, …)` for each district, `levelStart`/`levelComplete` for missions and training, `track` for key moments; check its dashboard after playtests. |
| `roblox-analytics` | AnalyticsService funnels (onboarding, first mission) and economy events, matching the Glitchless events by name. |
| `roblox-publish-checklist` | Before every publish: save vs publish, server restarts, assets visible on live servers, age rating. Publishing is the user's call; never publish without them saying so. |
| `roblox-monetization` / `roblox-gamepasses` | Only when the user wants it: passes, developer products, server-side receipt handling. |
| `roblox-cloud` / `roblox-open-cloud` | Automation outside Studio (publishing by API, uploads). API keys come from the user, live in environment variables, never in files or chat. |
| `roblox-growth` | After launch: thumbnails, icons, retention numbers, updates and events. |

## 8. Order for a new map

1. Setup (§1), then `roblox-game` design spec and a reference sheet per zone (§4).
2. Blockout: ground, roads, zone outlines and building masses only, from the workflow's coordinates. Edit-mode checks.
3. Realism pass per zone (§3): materials, real buildings, props, terrain, then lighting by the one session that owns it.
4. Code (§2): movement and camera first, then interaction, NPCs, missions, saves. All four gates on every change.
5. Asset block in parallel (§5): animation, VFX, SFX, UI.
6. Performance pass, security audit, Glitchless events, full playtest (only when nobody else is building).
7. `roblox-publish-checklist`, then the user publishes.
