# Meta-Stamp skills

Skills that let an AI assistant find a song on Meta-Stamp, license it, and put it straight into the editor you are working in, with the receipt inside the file and on the timeline.

| Skill | Where the song goes |
| :-- | :-- |
| [metastamp-licensed-music-pro-tools](metastamp-licensed-music-pro-tools/SKILL.md) | A new track in the open Avid Pro Tools session |
| [metastamp-licensed-music-premiere](metastamp-licensed-music-premiere/SKILL.md) | The open Adobe Premiere Pro sequence |
| [metastamp-licensed-music-davinci](metastamp-licensed-music-davinci/SKILL.md) | The open DaVinci Resolve timeline (free Resolve: one click on Workspace > Scripts > Meta-Stamp) |
| [metastamp-licensed-music-logic](metastamp-licensed-music-logic/SKILL.md) | A ready file and marker words for Logic Pro (Logic cannot be controlled from outside: the user drags it in) |

Each skill is one folder with a `SKILL.md`. Copy the folder into your assistant's skills folder (for Claude Code, `~/.claude/skills/`).

All four follow the same five rules: check the editor is ready before paying, wait for the user's yes, pull once, place at once (the download link lasts 15 minutes), never save the session or project. All four take songs only from Chris Coyne's library on Meta-Stamp (creator id `6a861501ec4c316d2ea130f9`).

A pull licenses AI use only (generation, retrieval and inference). It is not a licence to place the song in a show or film (sync). Each skill says so to the user.

Meta-Stamp keeps 15% of each pull. The creator gets 85%.
