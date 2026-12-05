---
name: nlo-face-sync
description: Plan for lip sync and facial expression on NLO characters from voice clips (NVIDIA Audio2Face ARKit blendshapes converted to Roblox FaceControls). PARKED until the campaign has voiced cutscenes. Use when the user asks about Audio2Face, lip sync, talking NPC faces or voiced cutscenes, to explain what is needed and check whether it is ready to start.
---

# NLO face sync (parked)

Load `nlo-style` first. Status and reasons: `docs/NLO-ai-toolchain.md` §4.

## When to start

Only when all three are true:
1. The campaign script has final voiced lines (from `nlo-narrative-designer`), with the voice audio recorded or
   generated with the user's approval.
2. The speaking characters use dynamic heads with a `FaceControls` instance (check in Studio).
3. A working Audio2Face route exists: NVIDIA's hosted API (check build.nvidia.com is not deprecated) or a machine
   with an NVIDIA GPU. This laptop has an AMD GPU, so local runs are out.

If any is false, say which one and stop.

## Pipeline once ready

1. Voice clip (WAV, 16 kHz mono) → Audio2Face → ARKit blendshape curves (52 channels, about 30 fps) as JSON or CSV,
   saved to `assets/faces/<line_id>.json`.
2. Convert ARKit → Roblox `FaceControls` properties with a mapping table (for example `jawOpen` → `JawDrop`,
   `mouthSmileLeft` → `LeftLipCornerPuller`, `eyeBlinkLeft` → `LeftEyeClosed`). Keep the table in one module.
3. Play it either as a baked animation (KeyframeSequence with face curves, uploaded once) or a client player that
   steps the curves in time with the Sound. Prefer baked for cutscenes.
4. Tone it down for the anime look: exaggerate the mouth shapes slightly, simplify the in-between twitches.

## Key handling

The NVIDIA key lives in `~/.config/nvidia/agent.env`. Never read, print or ask for it. To check it's set, run
`tools/nvidia/ask-nemotron.ps1 -Check` and report only configured or not.
