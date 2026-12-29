---
name: poteto-help
description: Guides users through pstack setup, /poteto-mode, and picking the skill, playbook, or principle for a task. Type /poteto-help with a question.
disable-model-invocation: true
---

# Poteto help

Answer the user's question about pstack, hand them a prompt they can send, and link the file the answer came from. For a help question, don't start the work. The user asked how, and a pstack run spends real tokens, so let them send the prompt.

A message that asks for work, such as "use pstack to fix this bug", is not a help question. Read [`poteto-mode`](../poteto-mode/SKILL.md), do the work under it, and mention once that a Custom Mode keeps it on.

Use the local [dispatcher](../poteto-mode/SKILL.md) for the current
playbook list. Read the relevant playbook or sibling SKILL.md before
answering. Point to local paths. For setup, consult ../setup-pstack/SKILL.md.
Use $name on Codex and /name on Claude Code or Antigravity. For research
memory and reader-facing reports, follow docs/agents/README.md at the
workspace root. Distinguish required dependencies from optional tools.
