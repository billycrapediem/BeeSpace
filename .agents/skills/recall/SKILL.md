---
name: recall
description: "Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. Use for 'recall my work on X', 'catch me up', 'what have I been working on', 'where did I leave off', before starting or resuming work."
disable-model-invocation: true
---

# Recall

**Before you start or resume work, you rebuild the user's recent working context and hand back a tight capsule of where things stand now and what to do next.**

Keep it tight and on-topic. Read only what the in-scope threads need, then stop.

Start with docs/agents/STATUS.md. Follow links to the research brief,
decisions, source notes and results for the requested topic. Consult local
history and the current workspace session only when the documents leave
a gap. Check conclusions against the latest artifacts and identify conflicts.
Keep this pass read-only. Return the last verified result, unresolved question,
supporting paths and next action. Label missing evidence explicitly.
