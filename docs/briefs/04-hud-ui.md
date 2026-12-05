# Brief 04: HUD and UI

Read `docs/briefs/README.md` and follow its shared contract first.

**Needs:** Studio connected. Play mode is allowed for UI checks only when no other session is building.

**Load skills:** `nlo-style`, `roblox-ui`, `roblox-user-interfaces`, `roblox-input`; from the roblox-skills plugin
`roblox-skills:roblox-ui-layout`, `roblox-skills:roblox-ui-mobile` and `roblox-skills:roblox-ui-typography` when
available. Roblox's `rbx-device-simulator-lua` for device checks.

**Read:** `docs/NLO-art-direction.md` §2, `docs/NLO-movement-kit.md` (HUD, dash cloud, test level bar, toasts).

## Goal

One UI family across everything a player sees: ink-and-parchment panels with crimson hairlines, readable on a
phone in a fast chase, never snapping, never covering the thumbstick or jump button.

## Scope

1. Audit the existing movement HUD (dash bar and cloud, toasts, controls card, touch buttons) on phone, tablet,
   desktop and gamepad. Keep the user's decisions: one continuous dash bar, the cloud counting `1x`–`3x`, no level
   shown, no outlines on speed lines.
2. Build the shared UI kit: a panel, a button, a toast, a hotkey badge and a progress bar as reusable modules, all
   in the palette and fonts from `nlo-style`.
3. Settings panel: music volume, sound volume, speed lines on/off, Glitchless "Share performance data" toggle.
4. Prepare the tutorial prompt widget (one short line plus a key badge) that brief 07 will use.

Don't touch: movement logic, Lighting, world builds.

## How

- Mockup first (`roblox-ui` JSON spec → PNG) for each new screen; build from the same tree.
- Tween Quint or Quart Out, 0.15–0.25 s. Touch targets and text sizes per the layout skill.
- Test on iPhone, an Android phone, an iPad and desktop in the Device Simulator; reset the simulator at the end.

## Done when

The kit and settings are built, every screen passes the art director and the device checks, and the place is saved.
Document it in a new `docs/NLO-ui.md`.
