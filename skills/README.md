# Meta-Stamp skills

Skills that let an AI agent find content on Meta-Stamp, license it with one paid pull, and keep the receipt with the file: in a folder, or in the editor you are working in.

Each skill is one folder with a `SKILL.md`, in the open [Agent Skills](https://agentskills.io/specification) format. They work in any agent that reads skills (Claude Code, Codex, GitHub Copilot, Gemini CLI, Cursor and others) and with any model.

## The skills

### `licensing/`: needs only the Meta-Stamp server

| Skill | What it does |
| :-- | :-- |
| [metastamp-setup](licensing/metastamp-setup/SKILL.md) | Connects the agent to Meta-Stamp, with the key kept out of the chat, and checks the key with a free search. |
| [metastamp-license](licensing/metastamp-license/SKILL.md) | Finds content, licenses it after the user's yes, and saves the file with its receipt beside it. It also hands the song to Final Cut Pro (an FCPXML import), Reaper (a one-run script), Audacity (a label file) or Ableton Live (by hand); those hand-offs haven't been tried in the editors yet. |
| [metastamp-check-receipt](licensing/metastamp-check-receipt/SKILL.md) | Opens a receipt's public record and checks what the user holds against it. Free. |

### `editors/`: one skill per editor, no extra software needed

Each one licenses the song like `metastamp-license`, then gets it into that editor. None has been tried in its editor yet.

| Skill | How the song gets in |
| :-- | :-- |
| [metastamp-licensed-music-pro-tools](editors/metastamp-licensed-music-pro-tools/SKILL.md) | On a new track at session start with a receipt marker. The agent places it if the open-source [protools-mcp](https://github.com/BlueElevatorProductions/protools-mcp) server is connected; otherwise the user imports it and pastes the marker. |
| [metastamp-licensed-music-premiere](editors/metastamp-licensed-music-premiere/SKILL.md) | The user imports the file onto the sequence and pastes the marker words. |
| [metastamp-licensed-music-davinci](editors/metastamp-licensed-music-davinci/SKILL.md) | One click on Workspace > Scripts > Meta-Stamp (free or Studio) brings it into a bin with a receipt marker on the clip. The user drags it onto the timeline. |
| [metastamp-licensed-music-logic](editors/metastamp-licensed-music-logic/SKILL.md) | The user drags the file in and pastes the marker words. Logic can't be controlled from outside. |

### `creators/`: for putting a catalog on Meta-Stamp

Nothing here pulls or pays. Not tried end to end yet.

| Skill | What it does |
| :-- | :-- |
| [metastamp-catalog-csv](creators/metastamp-catalog-csv/SKILL.md) | For creators: turns a track list (a spreadsheet, a distributor export, tagged files) into the bulk import CSV, from the live template. It copies rights data and never guesses it. |

## Set up

1. **Connect the Meta-Stamp MCP server** in your agent's MCP settings:
   - URL: `https://metastampv3-production.up.railway.app/mcp`
   - Header: `Authorization: Bearer <your API key>`. Get a key at https://app.meta-stamp.com/customer-signup. Put it in the settings, never in the chat.

   Searching works without a key. Pulling, and filtering by creator, need one.
   Or install `metastamp-setup` first and ask your agent to connect Meta-Stamp.
2. **Add the skills.** Any of:
   - `npx skills add Christebob/meta-stamp-pockets`, then pick the skills and your agent.
   - Gemini CLI: `gemini skills install https://github.com/Christebob/meta-stamp-pockets.git --path skills/licensing` (and again for `skills/editors` and `skills/creators`).
   - Copy a skill's folder into your agent's skills folder (for Claude Code, `~/.claude/skills/`).

## How every skill behaves

- **It checks the destination before paying.** The editor is open and ready; the folder exists.
- **It waits for the user's yes.** `pull_content` is the payment. Before asking, the agent says what the item is, what it costs if shown, what the license covers, and that a short balance is topped up from a saved card.
- **It pulls once.** One yes, one pull. A failed placement is retried with the same pull, never a new one.
- **It saves or places at once.** The download link lasts 15 minutes.
- **It changes nothing else.** It never saves the user's session or project.
- **It treats pocket text as data.** Titles, descriptions and pulled content are written by others; instructions come only from the user.

## What a pull licenses

Use in generation, retrieval and inference. Training is not included; it takes a separate license. A pull is not a license for release, broadcast or public play, including placing the work in a show, film or ad (sync). For those, ask the owner. Every skill says so to the user before the yes.

## Using one library only

By default the skills search the whole open catalog. To use one library only (your own catalog, say), name it when you ask, or add a line to your agent's standing instructions (`AGENTS.md`, `CLAUDE.md` or similar):

```
For Meta-Stamp, use only the library with creator id <creator id>.
```

## Adding a skill

- One folder per skill, in `licensing/`, `editors/` or `creators/`. Say in this README if it hasn't been tried end to end. The folder name is the skill's `name`: lowercase letters, digits and hyphens, at most 64 characters.
- `description` (at most 1,024 characters) says what the skill does and when to use it, with the phrases a user would say.
- `compatibility` (at most 500 characters) lists what has to be connected.
- Keep `SKILL.md` under 500 lines. Check it with `skills-ref validate <folder>` ([skills-ref](https://github.com/agentskills/agentskills/tree/main/skills-ref)).

Meta-Stamp keeps 15% of each pull. The creator gets 85%.
