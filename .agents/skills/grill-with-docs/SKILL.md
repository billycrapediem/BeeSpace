---
name: grill-with-docs
description: Stress-test a research idea with the user and record agreed goals, terms and decisions after each round. Use when explicitly requested.
disable-model-invocation: true
---

# Grill with docs

Read the [research memory guide](../../../docs/agents/README.md) and
[current status](../../../docs/agents/STATUS.md) first. Follow the shared
handoff rules there. Read both [grilling](../grilling/SKILL.md) and
[domain modeling](../domain-modeling/SKILL.md) directly. Apply them together
throughout the conversation, even when the host has no skill invocation tool.

1. Restate the user's idea and the most important uncertainty. Check existing
   findings and decisions before asking anything already answered.
2. Work in rounds. Start with the question, intended use and scope. Probe
   competing explanations, observable success, counterexamples and budget
   as they become relevant. Ask only questions whose prerequisites are settled.
3. After each answer, save only confirmed changes using the shared guide.
   Keep proposals and unresolved trade-offs distinct from decisions.
   For discussion-only requests, keep the entire exchange in chat.
4. Summarize the agreed question, what would disprove the hypothesis, and
   the smallest informative test. Ask the user to correct or confirm the
   summary. Leave the next action in status when writing is allowed.

Stop at the handoff. Confirmation settles the brief. Start implementation
or experiments only when requested. A request can authorize both phases.
