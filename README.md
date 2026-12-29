# BeeSpace

**Start with a question. Leave behind evidence someone else can check.**

BeeSpace is a reusable research workspace for **Codex, Claude Code, and Antigravity**.
You can develop an idea with an agent, give it a defined question to investigate,
and pick up the work in another session using the same Markdown notes.

[Get started](#get-started) · [Choose a mode](#two-research-modes) · [Try a study](#your-first-study) · [Resume work](#resume-in-another-session) · [View results](#research-dashboard)

## Why BeeSpace

A research project often outlasts the conversation that started it. A week
later, you need to know what you meant by *better*, why you chose a baseline,
and which observations might change your mind. BeeSpace keeps those answers
in the project, where you can inspect, edit, and share them.

- **You own the research question.** The agent can choose methods within the
  agreed scope. Changing the goal or success criteria comes back to you unless
  you explicitly delegate that decision.
- **Keep decisions separate from evidence.** A promising idea stays an open
  question until you adopt it. An experiment records what happened, including
  failures and inconclusive results.
- **Write for two audiences.** Markdown gives the next agent enough context
  to continue. An offline HTML dashboard gives readers a way to explore the
  reports and inspect the evidence.

## Get started

You need Git and one of the supported agents, already configured with model
access. The skills live in this repository. No global skill installation or
dashboard server is required.

### 1. Create a workspace

Use a fresh copy for each independent study. Replace `my-study` with your
project name. To keep your own GitHub history, fork BeeSpace first and
substitute your fork's URL.

```bash
git clone https://github.com/billycrapediem/BeeSpace.git my-study
cd my-study
```

### 2. Open the project root in your agent

Choose one row. Enter the skill commands in the agent chat.

| Agent | Discuss an idea | Run a study | Project instructions |
| --- | --- | --- | --- |
| Codex | `$grill-with-docs` | `$poteto-mode` | [AGENTS.md](AGENTS.md) |
| Claude Code | `/grill-with-docs` | `/poteto-mode` | [CLAUDE.md](CLAUDE.md) |
| Antigravity | `/grill-with-docs` | `/poteto-mode` | [AGENTS.md](AGENTS.md) |

All three use the same [skills](.agents/skills/). Claude Code reaches them
through symbolic links in `.claude/`, so keep symlinks enabled when cloning.
If a shortcut is missing, try this in chat.

```text
Read AGENTS.md and .agents/skills/grill-with-docs/SKILL.md.
Follow the interview instructions for my research idea.
```

### 3. Check the installation (optional)

With Python 3 available, run the local check from the project root.

```bash
python3 scripts/check_workspace.py
```

The current snapshot prints `Checked 64 skills and 16 playbooks`. This checks
files, links and configuration. Model access, parallel workers and independent
review depend on the agent you use.

## Two research modes

| | Human-led · [grill-with-docs](.agents/skills/grill-with-docs/SKILL.md) | Agent-led · [poteto-mode](.agents/skills/poteto-mode/SKILL.md) |
| --- | --- | --- |
| Start here when | You have an intuition or a decision to make. | You have a goal and a way to judge the outcome. |
| You provide | The idea, intended use and trade-offs you care about. | The scope, evidence, constraints and budget. |
| The agent does | Challenges assumptions, asks questions in rounds and records agreements. | Chooses a workflow, runs authorized checks and reports what the evidence supports. |
| You get | A research brief, shared definitions and a proposed first test. | Reproducible observations, limitations and a next decision. |

Start in either mode. Switch whenever a result raises a new question.
Confirming the brief ends the interview. Ask explicitly when you want the
agent to start work. Say **“discussion only, do not edit files”** to keep a
conversation out of the project notes.

## Your first study

Try this small experiment with the data below. It needs no external dataset.
The examples use Codex syntax. In Claude Code and Antigravity, replace the
leading `$` with `/`.

### 1. Turn an intuition into a question

```text
$grill-with-docs I think the median describes a typical request better
than the mean when a service has occasional slow requests. Challenge
what I mean by “typical.” Help me decide what would count against my
idea. Record the agreements and stop before running the experiment.
```

One decision matters immediately. Are you describing the experience of a
typical request, or estimating total time spent waiting? Those goals can
lead to different choices even with the same measurements.

### 2. Test the agreed interpretation

If you chose to study sensitivity to a single slow request, try this.

```text
$poteto-mode Read the shared brief. Use these request times in milliseconds:
95, 98, 100, 102, 105. Replace only 105 with 1000 for the second sample.
Compute the mean and median before and after. Show the absolute change
in each statistic. Use only these samples and run the calculation locally.
Save the calculation and observations under docs/agents/experiments/.
Update STATUS.md with the result, limits and next question.
```

**Check the result yourself.** The mean goes from 100 to 279 ms. The median
stays at 100 ms. This shows how the two statistics respond to one changed
value. It leaves open which statistic best describes user experience.

### 3. Return to the decision

```text
$grill-with-docs The median stayed flat even though one request became
much slower. What would our users miss if we reported only the median?
Review the recorded result with me before changing the research goal.
```

For a larger study, ask `poteto-mode` to use a specific [playbook](.agents/skills/poteto-mode/playbooks/).
Try [prototype](.agents/skills/poteto-mode/playbooks/prototype.md) to explore
a design, [eval](.agents/skills/poteto-mode/playbooks/eval.md) to compare
prompt variants, or [hillclimb](.agents/skills/poteto-mode/playbooks/hillclimb.md)
to optimize a metric. Set a run budget and keep final test data separate
from tuning.

## Resume in another session

Open the same working directory in any supported agent. If you move machines,
bring the notes and referenced evidence with you. The [shared handoff](docs/agents/README.md#shared-handoff)
uses files in your checkout.

```text
Read docs/agents/README.md and docs/agents/STATUS.md. Follow the evidence
links. What did we verify, what remains uncertain, and which decision
needs my input? Summarize before making changes.
```

| File | What to look for |
| --- | --- |
| [RESEARCH.md](docs/agents/RESEARCH.md) | Question, scope, success criteria and open questions |
| [GLOSSARY.md](docs/agents/GLOSSARY.md) | Agreed meanings and boundary cases |
| [DECISIONS.md](docs/agents/DECISIONS.md) | Choices, alternatives and reasons to reconsider |
| [STATUS.md](docs/agents/STATUS.md) | Last verified result, evidence links and next action |

The agent adds literature notes, experiments and findings under
`docs/agents/` as the study grows.

## Research dashboard

Open the local [docs/index.html](docs/index.html) file in a browser after
cloning. The dashboard starts empty. To add your first reader-facing output,
ask your agent to do the following.

```text
Turn the verified experiment into an HTML report with a before-and-after
chart, a table of exact values and a short explanation of the limitations.
Include a reproducible calculation in the report. Add it to the research
dashboard as an Experiment and verify the links locally.
```

The agent saves the report under `docs/reports/` and updates the
[catalog](docs/research.js). Refresh the dashboard to search by title or
summary, filter by output type, and open reports and evidence.

**Before sharing**, review the files for sensitive data. The Markdown notes
are ordinary repository files and may be visible to anyone with repository
access. To share only the dashboard, copy `docs/index.html`, `docs/research.js`
and the referenced reports and assets together, preserving relative paths.

## Optional shortcuts

- [reframe](.agents/skills/reframe/SKILL.md) helps you find terminology and
  related fields when you struggle to name the problem.
- [sharpen](.agents/skills/sharpen/SKILL.md) rewrites a rough prompt for you
  to review before execution.
- [i-have-adhd](.agents/skills/i-have-adhd/SKILL.md) puts actions first and
  numbers the steps. Say `normal mode` to turn it off.

## Credits and licenses

BeeSpace combines three projects. Each linked license covers its respective
upstream material.

| Source | What BeeSpace uses | License |
| --- | --- | --- |
| [Matt Pocock’s skills](https://github.com/mattpocock/skills/tree/558baad362af1352fb24c7998d758ba15ed8d581/skills) | Interviews and domain modeling adapted to the shared research notes | [MIT](.agents/LICENSE.mattpocock-skills) |
| [backnotprop/pstack](https://github.com/backnotprop/pstack/tree/dc8edf6e5e0dcff3bfd5ab6e4390916df0ad0c44) | Lauren Tan’s pstack 0.15.51 with 60 skills, two agent definitions and 16 local playbooks | [MIT](.agents/LICENSE.pstack) |
| [Ayoub Ghriss’s i-have-adhd](https://github.com/ayghri/i-have-adhd/tree/658a9d0ff51e087300d864d8fa3569426337f997/skills/i-have-adhd) | Optional response formatting | [MIT](.agents/LICENSE.i-have-adhd) |

See the [maintenance notes](docs/agents/UPSTREAM.md) before updating pstack.
