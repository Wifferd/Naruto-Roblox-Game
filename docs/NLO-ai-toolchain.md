# NLO AI toolchain: setup and use (2026-12-05)

This page covers the five tools from the list you sent. It says, for each one, whether it fits NLO, what **you** do once
to set it up, and how the Claude sessions then use it. The NLO skills that teach Claude to use them live in
`.claude/skills/nlo-*`. The Fable session briefs in `docs/briefs/` tell each session which skills to load.

Your PC (checked 2026-12-05): Windows 11, AMD Radeon 860M graphics (no NVIDIA card), Blender 4.5 installed,
Git installed. No `uv`, no real Python (only the Windows Store stub), no Node on PATH.

| # | Tool | Fits NLO? | Status |
|---|---|---|---|
| 1 | Claude Code Game Studios (agent roster) | Yes, adapted | **Done**: NLO's own roster is in `.claude/agents/` |
| 2 | Unreal Engine plugin | No | Skip: NLO is a Roblox game |
| 3 | Blender MCP | Yes, high value | **You**: 10-minute setup below |
| 4 | NVIDIA Audio2Face | Later, maybe | Parked until the campaign has voiced lines |
| 5 | ACE-Step (music) | Yes | **You**: install ComfyUI Desktop (AMD route) below |

---

## 1. Claude Code Game Studios → NLO studio roster (done)

The original project ([Donchitos/Claude-Code-Game-Studios](https://github.com/Donchitos/Claude-Code-Game-Studios), MIT)
is a template of 49 agent roles for Godot, Unity and Unreal projects, with its own hooks and settings. Copying it
into this repo would bring in hooks that run commands and dozens of roles that don't apply to Roblox. So the
useful idea, a studio hierarchy where specialists report to a lead and reviewers check the work, is rebuilt for NLO
as five focused agents:

| Agent | Job | Writes to Studio? |
|---|---|---|
| `nlo-art-director` | Reviews any build, UI or effect against the art direction and the family rules; returns a pass/fix list | No (read and capture only) |
| `nlo-qa-tester` | Checks a finished area: collisions, gaps, traversal, console, performance numbers | No |
| `nlo-blender-artist` | Models and paints hero assets in Blender through Blender MCP, exports GLB | No (hands files to the lead) |
| `nlo-audio-director` | Plans music and sound, writes ACE-Step prompt sheets, checks loudness and loops | No |
| `nlo-narrative-designer` | Tutorial and campaign script, original names, dialogue | No |

The session itself is the lead (the only Studio writer). It calls these agents with the Agent tool. If you ever
want to try the full 49-agent template, clone it into its **own folder**, never into this repo.

## 2. Unreal Engine plugin (skip)

NLO is built in Roblox Studio. The Unreal plugin and the `unreal-engine-skills` plugin enabled in your Claude app
don't help here. You can turn that plugin off in the app to keep the skill list shorter.

## 3. Blender MCP (you: about 10 minutes)

Lets Claude drive your Blender directly: build meshes, paint vertex colours, render previews and export GLB files.
Before, Claude had to write a Blender script, run it blind and render a check image. Now it can work live and look
at each step, which is what "perfect each model" needs.

The project has been renamed from `blender-mcp` to `mcp-for-blender` ([repo](https://github.com/ahujasid/blender-mcp)).

1. Install `uv` (the tool that runs the server). In PowerShell:
   ```powershell
   winget install --id=astral-sh.uv -e
   ```
   Close PowerShell and open a new one, then check it with `uvx --version`.
2. Install the Blender add-on:
   ```powershell
   uvx mcp-for-blender install-addon
   ```
   If that command isn't found, use the old route: download `addon.py` from the repo, then in Blender go to
   **Edit → Preferences → Add-ons → Install from Disk** and pick it.
3. In Blender: **Edit → Preferences → Add-ons**, enable **Blender MCP**. In the 3D view press **N**, open the
   **BlenderMCP** tab and click **Connect to Claude** (start the add-on server). Leave Poly Haven and Hyper3D
   **off** (NLO uses its own models and palette).
4. Add the server to Claude Code, from this project folder:
   ```powershell
   claude mcp add blender -- uvx mcp-for-blender
   ```
   (If you're on the older package name: `claude mcp add blender -- uvx blender-mcp`.)
5. Restart the Claude app. A session should now list `mcp__blender__*` tools.

Rules: start Blender and click Connect **before** opening the session. Only one session talks to Blender at a time.
The skill is `nlo-blender-mcp`.

## 4. NVIDIA Audio2Face (parked)

What it does: turns a voice clip into facial animation (lip sync plus expression) as ARKit blendshape curves.

Why it's parked:
- NLO has no voiced lines yet. It only helps once the campaign has spoken cutscenes.
- It needs an NVIDIA GPU to run locally, and this PC has an AMD one. NVIDIA's hosted endpoint may be deprecated
  ([API page](https://build.nvidia.com/nvidia/audio2face-3d/api)), so it has to be checked when the time comes.
- Roblox heads use their own face controls (FACS), so the curves need converting. The skill `nlo-face-sync`
  holds the plan, so the campaign session doesn't start from zero.

Your NVIDIA key stays where it is (`~/.config/nvidia/agent.env`). Claude only ever checks that it is set.

## 5. ACE-Step music (you: about 20 minutes, plus model download)

ACE-Step 1.5 makes original music from a text description and optional lyrics, on your own PC. For NLO that means
an original soundtrack: village day and night themes, training ground loops, the arena, the tutorial.

AMD has an official route for Ryzen AI laptops like yours
([AMD guide](https://www.amd.com/en/blogs/2026/commercial-grade-ai-music-generation-on-amd-ryzen-ai-and-radeon-ace-step-1-5.html)):

1. Update the graphics driver: **AMD Software: Adrenalin Edition**, latest version.
2. Install **ComfyUI Desktop** for Windows from comfy.org.
3. In ComfyUI open **Templates → Audio → ACE Step 1.5 Turbo AIO** and let it download the model (about 10 GB).
4. Test it with one short track. If it's very slow on the integrated graphics, keep tracks to 60–90 s loops.

Then the `nlo-audio-director` agent writes the prompt sheet (style, tempo, instruments, length, loop points) for each
track, you paste each prompt into ComfyUI (or let Claude queue them, if the ComfyUI API is reachable), and drop the
WAV files into `assets/music/`.

Getting music into Roblox:
- Audio you upload must be your own. ACE-Step output is fine, but **never** prompt for a named artist or anime
  soundtrack.
- Uploads are permanent. Roblox caps custom audio uploads at about **100 a month if you're ID-verified, 10 if
  not** ([Roblox usage guide](https://create.roblox.com/docs/en-us/cloud/guides/usage-assets)). Pick the final takes
  before uploading.
- You upload through Creator Hub (or the Studio MCP upload if the permission is granted). Claude then wires the ids
  into config, sets volumes and checks the loop in Studio.

The skill is `nlo-music`.

---

## Order

1. Tonight or tomorrow: Blender MCP (§3), then ComfyUI (§5).
2. Start the Fable sessions from `docs/briefs/README.md`. Briefs that need Blender or ComfyUI say so at the top.
