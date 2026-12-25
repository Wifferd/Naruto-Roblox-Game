# NLO refine sessions: how to run them

Each file here is the opening message for one fresh session (Fable or any model). Open a new session in this
project folder, paste the brief's whole text (or say "Do docs/briefs/0N-....md"), and let it run.

## Order

Run them **one at a time**: only one session writes to Studio at once.

| # | Brief | Needs first | Depends on |
|---|---|---|---|
| 01 | Landmarks (hero buildings) | Blender MCP | none |
| 02 | Village buildings and streets | Blender MCP (optional) | 01 sets the bar |
| 03 | Nature, water and training grounds | none | none |
| 04 | HUD and UI | none | none |
| 05 | Movement and effects feel | your playtest notes | none |
| 06 | Soundtrack | ComfyUI + ACE-Step | none |
| 07 | Tutorial | your tutorial flow | 04, 05 |
| 08 | Family check and performance | none | all the others |
| 09 | Village kit: fill the empty areas | none (meshes are done) | run it before 08 |
| 10 | Academy, Library and Hospital: swap in the new meshes | none (meshes are done) | run it before 08; replaces those three in 01 |
| 11 | Main Gate and Exam Arena: swap in the new meshes | none (meshes are done) | run it before 08; replaces those two in 01 |
| 12 | Mist village: survey, layout plan and blockout | none | separate from the main village; the user approves the plan and the blockout |
| 13 | Mist village kit: import the ten models, add the mist and boat scripts | none (models and scripts are done) | after the layout in 12 is approved |

Setup for Blender MCP and ComfyUI: `docs/NLO-ai-toolchain.md`.

## What every session does (the shared contract)

Every brief starts with these steps; they aren't repeated in each file.

1. **Read:** `CLAUDE.md`, `docs/NLO-art-direction.md`, `docs/NLO-skills-playbook.md`, and the docs the brief names.
2. **Load skills before working:** `nlo-style` always, first. Then the skills the brief lists. Load each skill
   before the work it covers, and follow it over your own memory.
3. **Studio:** check the Studio MCP tools are connected, call `list_roblox_studios`, confirm the place is
   "NLO EXPERIENCE" (place 87798788519238). If Studio isn't connected, tell the user how to connect it and stop.
   Call `list_roblox_skills` and load Roblox's own skills when they fit (`rbx-scene-analysis`, `rbx-perf-profiling`).
4. **Survey before changing:** list what exists in your scope (names, sizes, counts, colours) and write a short plan
   in your first reply. Then build straight through without asking before each stage.
5. **Perfect each model, then the family:** the loop in `nlo-style` §3, for every model you touch.
6. **Use the studio agents:**
   - `nlo-art-director` after each model and at the end of the area (give it paths, not your verdict);
   - `nlo-qa-tester` before you call the area done;
   - `nlo-blender-artist` for any mesh asset (you place it in Studio; it never touches Studio);
   - `nlo-audio-director` and `nlo-narrative-designer` where the brief says.
   Fix what they find, or say why not.
7. **Safety rules:** archive, never delete; no global changes unless the brief allows them; no Play mode unless the
   brief allows it and no other session is building; never publish; never read or print keys.
8. **Save** with `save_place` after each phase, with a short version note.
9. **Document** what changed in the doc the brief names (keep its style: short sentences, lists, tables).
10. **Report to the user, text only, no screenshots:** what changed, where, what was verified, what's left, and any
    decision that is theirs.
