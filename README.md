# Research Skills

A project-local set of pstack and i-have-adhd skills with Markdown research memory.
Open [the dashboard](docs/index.html) in a browser to browse research outputs offline.

Start your agent at the repository root. Try “Use reframe to distinguish
possible meanings of retrieval quality in my study.” Then ask it to record
the agreed question and definitions. Resume later with “Read the research
status and tell me which question remains open.”

| Host | Instructions | Skill discovery | Example |
| --- | --- | --- | --- |
| Codex | AGENTS.md | .agents/skills/ | `$reframe` |
| Claude Code | CLAUDE.md imports AGENTS.md | .claude/skills/ links to .agents/skills/ | `/reframe` |
| Antigravity | AGENTS.md | .agents/skills/ | `/reframe` |

Keep symlinks enabled when cloning. If a host misses a shortcut, ask it to
read `.agents/skills/reframe/SKILL.md` explicitly. The [research memory](docs/agents/README.md)
is ordinary repository content. Review it before sharing. For a standalone dashboard, keep
`docs/index.html`, `docs/research.js` and referenced reports and assets together.

## Two ways to work

- **Human-led** — `$grill-with-docs` challenges your idea in rounds and
  records agreements as you go. Try “I think shorter answers improve
  recall. Help me define recall and what would disprove my idea.”
- **Agent-led** — `$poteto-mode` uses the same brief and evidence. Try
  “Use the agreed brief to design the smallest comparison. Plan only.”

Use `/grill-with-docs` and `/poteto-mode` in Claude Code and Antigravity.
Switch back to discussion whenever a result changes your thinking.
Both modes use the [same handoff](docs/agents/README.md#shared-handoff).

## Research outputs

Ask your agent to add a literature review, experiment, finding or report to
the dashboard. Open the title for the full output or follow its evidence link.
Search by title or summary, filter by type and sort by date. The dashboard
starts empty and reads only the [research catalog](docs/research.js).

## Optional response style

Use `$i-have-adhd` in Codex or `/i-have-adhd` in Claude Code and Antigravity.
The skill asks for action-first replies and numbered steps for the rest of
the session. Say `normal mode` or `stop adhd mode` to turn it off.

## Local pstack workflows

Use `$poteto-mode` in Codex or `/poteto-mode` in Claude Code and Antigravity.
For example, ask it to design a blinded comparison using the eval playbook.
For a read-only walkthrough use `poteto-help`. Skills that require tools or
independent models depend on host availability. The research dashboard
remains dedicated to research outputs.

## Sources

[Matt Pocock’s skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills)
under the [MIT license](.agents/LICENSE.mattpocock-skills). The local
`grill-with-docs`, `grilling` and `domain-modeling` use direct file reads
and the shared research notes. Preserve these adaptations during updates.

[backnotprop/pstack at dc8edf6](https://github.com/backnotprop/pstack/tree/dc8edf6e5e0dcff3bfd5ab6e4390916df0ad0c44)
mirrors Lauren Tan's pstack 0.15.51 under the [MIT license](.agents/LICENSE.pstack).
This workspace includes all 60 skill entries, two agent definitions and
16 [local playbooks](.agents/skills/poteto-mode/playbooks). The dispatcher,
workers and related skills have local edits for research and offline handoff.
See [maintenance notes](docs/agents/UPSTREAM.md) before updating.

[Ayoub Ghriss's i-have-adhd](https://github.com/ayghri/i-have-adhd/tree/658a9d0ff51e087300d864d8fa3569426337f997/skills/i-have-adhd)
under the [MIT license](.agents/LICENSE.i-have-adhd). Only the project skill is installed.
