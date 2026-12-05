---
name: nlo-blender-mcp
description: Model, paint and export NLO hero assets in a live Blender through the Blender MCP server (mcp__blender__* tools), then get them into Roblox Studio at the right scale, palette and anchoring. Use when a prop, landmark piece, character part or mesh can't be built well from Roblox parts; when the user says Blender, mesh, GLB, sculpt or model; and before any upload or Import 3D. Also covers the fallback when Blender MCP isn't connected (scripted Blender runs from tools/blender/).
---

# NLO assets through Blender MCP

Load `nlo-style` first. For engine-side export rules (scale, axis, triangle budgets, collision) also load
`roblox-skills:roblox-blender-export` if it's available.

## 0. Check the connection

- Tools named `mcp__blender__*` must be in the session. If not, tell the user to start Blender, click **Connect to
  Claude** in the BlenderMCP panel (N key), and restart the session. Setup steps: `docs/NLO-ai-toolchain.md` §3.
- Fallback with no MCP: write a script in `tools/blender/` (see `build_rook_brazier.py`, `build_waterfalls.py` for
  the house style) and run it headless:
  `& "C:\Program Files\Blender Foundation\Blender 4.5\blender.exe" -b -P tools/blender/<script>.py`.
  Render a check image every time; you can't see the result otherwise.
- One session drives Blender at a time.

## 1. Before modelling

1. Write the three-line spec (purpose, silhouette, colours and materials) from `nlo-style` §3.
2. Measure the destination in Studio: footprint, height, what it sits on, neighbours' colours. Read them with
   `execute_luau`; never guess from chat history.
3. Budget: a hero prop under about 5,000 triangles, a repeated prop under 1,500, any one mesh under 20,000.

## 2. Modelling rules

- Units: 1 Blender metre = 1 stud in NLO's pipeline (check the export scale on the first asset of a session by
  importing and measuring; fix once, then keep it).
- Origin at the base centre, so it pivots and places cleanly. Apply rotation and scale before export.
- Front faces −Y in Blender (it lands as −Z in Roblox). Check the facing on import.
- Low-poly, chunky shapes with bevels big enough to read. Colour by **vertex colour or a small painted texture** in
  the NLO palette; no photo textures.
- Bake 2–3 tone steps into the paint (dark base, mid, light top). Add a dark rim or trim on silhouette edges.
- Split into named parts when pieces need different materials or animation (`Body`, `Roof`, `Trim`, `Glow`).

## 3. Look at it in Blender

Use the MCP viewport screenshot after each major step. Check the front, three-quarter and side views and a
low player-eye view. Run the perfecting loop from `nlo-style` §3 here, before anything goes to Roblox.

## 4. Export and bring into Studio

1. Export GLB to `assets/blender/<asset>/<asset>_vN.glb` (keep old versions).
2. Upload: try the Studio MCP / Open Cloud upload **once**. Uploads are permanent and owned by the game owner.
3. If it fails, give the user the GLB path and ask them to use **Import 3D** in Studio. Don't retry, and don't copy or
   move files to get around a permission error.
4. In Studio: set `Anchored`, a sensible `CollisionFidelity` (or invisible box colliders under detailed meshes,
   `CanCollide=false` on the mesh), reapply palette colours or `MaterialVariant`s, set the PrimaryPart and pivot,
   place by raycast, archive whatever it replaces.
5. Run the family check against its neighbours, then save the place.

## 5. Report

What it is, where it is (path), triangle count, file path of the GLB, what was checked, what's left.
