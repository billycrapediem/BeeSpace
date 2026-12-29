# Research memory

Start with [status](STATUS.md) when resuming work. Use the same project terms
across sessions and preserve the user's language.

| When | Read or update |
| --- | --- |
| Defining the question, scope or success criteria | [Research brief](RESEARCH.md) |
| Settling a term or resolving an ambiguity | [Glossary](GLOSSARY.md) |
| Choosing between alternatives or revisiting a commitment | [Decisions](DECISIONS.md) |
| Pausing, resuming or changing the next step | [Status](STATUS.md) |

Write only what changed. Keep a proposal in the brief's open questions until
accepted. When a decision changes, link the replacement from the old entry.
Keep a short rationale and the evidence that would change the decision.

Create supporting notes here on demand. Use `literature/<slug>.md` for source
notes with a citation, claim, relevant passage location and limits.
Use `experiments/<slug>.md` for a hypothesis, comparison, fixed inputs,
metric, procedure, observations and uncertainty. Preserve failed attempts.
Use `findings/<slug>.md` when several observations support a conclusion.
Link each new note from the relevant brief or status entry so another agent
can find it. Keep raw data and credentials out of these notes.

## Shared handoff

Both modes start with this guide and [status](STATUS.md). Read the current
[brief](RESEARCH.md), relevant [terms](GLOSSARY.md), [decisions](DECISIONS.md)
and linked evidence before proceeding. Use the table above for all writes.
For discussion-only or read-only requests, keep proposed updates in chat.

- **Human-led** — `grill-with-docs` challenges the idea. After each round
  record the user's confirmed goals, constraints and success criteria in
  the brief, agreed meanings in the glossary and consequential choices in
  the decision log. Keep unanswered questions open. Recommendations alone
  do not count as agreement.
- **Agent-led** — `poteto-mode` selects methods and checks results within
  the agreed scope. Record technical decisions, observations and limitations.
  If evidence challenges the goal or metric, preserve the original and
  propose a revision under open questions. Return the choice to the user
  unless they explicitly delegated that decision. Continue independent work.

When progress changes, update [status](STATUS.md) with the last verified
result, evidence links, any pending human decision and one next action.
On switching modes resume there. Skip questions already settled. Never
infer permission to execute from a handoff alone. Keep draft notes private.

## Research dashboard

Keep the [dashboard](../index.html) synchronized with reader-facing research
outputs. Keep skill inventories, setup notes and internal drafts out of it.

1. Save the reader-facing output in `docs/reports/<slug>.html`. Include the
   question, main result, evidence and limitations. Label inconclusive or
   negative results accurately.
2. Set `question` in [the catalog](../research.js) to the agreed public
   research question when available. Add one object per output to `outputs`.
   Use the following fields.

   | Field | Value |
   | --- | --- |
   | type | Literature, Experiment, Finding or Report |
   | date | Last substantive update in YYYY-MM-DD format |
   | title | Descriptive title |
   | summary | One or two sentences with the main observation and its limits |
   | href | Stable relative URL such as `reports/<slug>.html` |
   | evidence | Optional reader-safe relative path or public HTTPS source |

3. Match revisions by `href` and update the existing entry. Use a new path
   for separate runs worth comparing. Keep results and evidence accessible
   without exposing internal notes. Treat catalog text as data and escape
   strings with JSON encoding.
4. Open the dashboard, find the entry by title and verify its links. Keep
   external publication separate from updating the local catalog.
