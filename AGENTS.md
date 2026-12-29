# Research workspace

Keep research memory in Markdown under `docs/agents/`. For research planning,
terminology, decisions, or a handoff, start with `docs/agents/README.md` and
`docs/agents/STATUS.md`. Follow their links for the task at hand. For a
standalone question, answer directly. Respect requests for discussion only.

Read project skills in `.agents/skills/<name>/SKILL.md`. When the
user names a skill, read that file even if the host lacks a shortcut. Keep
`reframe` suggestions provisional until the user adopts them. A request for
`sharpen` ends with the rewritten prompt. Keep vendor files unchanged during research.

For human-led research use `grill-with-docs`. For agent-led execution use
`poteto-mode`. Both follow [the shared handoff](docs/agents/README.md#shared-handoff).
Preserve agreed goals and success criteria unless the user authorizes a change.

Use the local poteto-mode playbooks and docs/agents/harness mappings.
Keep planning, review, evidence and handoff local. Never use external
trackers, publish reviews, push branches or synchronize work items. Apply
these limits to workers too. Workspace instructions and task permissions
govern every skill. Use the current model and work sequentially where the
host cannot delegate. Mark missing independent verification explicitly.

When a research requirement, agreed term, decision or result changes, update
its authoritative note and the relevant status entry. Link to evidence and
retain uncertainties. Keep planning local in these documents. Work within
the user's authorization for changes, delegation and publication.

User-facing documentation under `docs/` outside `agents/` belongs in HTML.
When creating or revising a reader-facing research output, follow the
[catalog instructions](docs/agents/README.md#research-dashboard) and update
`docs/research.js`. Reserve the dashboard for research outputs.
Show the main result first and use a diagram, comparison or filter when it
helps. Keep private research notes out of the dashboard. Review all files
before sharing the repository, including Markdown.
