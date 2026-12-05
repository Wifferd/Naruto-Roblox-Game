# NLO (Naruto-inspired Roblox game)

This repo holds the plans, skills and helper scripts for **NLO**, an exploration-first ninja village game built in Roblox Studio.

## How work happens here
- Building is done **directly in Roblox Studio through the Roblox Studio MCP server** (tools like `list_roblox_studios`, `execute_luau`, `inspect_instance`). This only works in a **local** Claude session on the computer running Studio.
- At the start of a session, check the Studio MCP tools are connected and call `list_roblox_studios` to confirm the NLO place is the one open. If no Studio tools are available, say so and tell the user to enable it in Studio (Assistant → … → Manage MCP Servers → Enable Studio as MCP server, then Quick connect) instead of guessing or writing paste-in scripts.
- Load the `nlo-style` skill first in every session (NLO's taste, family rules and working rules), then the Roblox skills in `.claude/skills/` (start with `roblox-studio-mcp` and `roblox-building`).
- Refine work runs from the briefs in `docs/briefs/` (one session at a time). Studio agents for review and assets are in `.claude/agents/` (`nlo-art-director`, `nlo-qa-tester`, `nlo-blender-artist`, `nlo-audio-director`, `nlo-narrative-designer`); only the session itself writes to Studio.
- Tool setup (Blender MCP, ACE-Step music, Audio2Face status): `docs/NLO-ai-toolchain.md`.

## Plans
- `docs/NLO-1-master-plan.md` is the master plan and the contract: ground top at Y = 0, zone rectangles, entrance points, style and movement rules.
- `docs/NLO-claude-2-role.md` is the Claude 2 role (clan districts and training grounds in `Workspace/NLO_Districts`).
- Claude 1 (the lead) owns `Workspace/NLO_Core`. Never edit the other role's folder.

## Rules that always apply
- No play mode while another Claude may be building; verify in Edit mode.
- No global changes (Lighting, workspace settings, StarterPlayer, Camera) unless the user asks.
- All names, emblems and faces are original. No anime character faces, clan names, crests, logos or symbols.

## Helper scripts
`nlo_scripts/` holds Command Bar scripts from an earlier cloud session (camera fix, grass-to-Terrain swap, survey). They have not been run. The camera fix and terrain swap belong to Claude 1's overhaul work.
