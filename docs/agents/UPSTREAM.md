# Maintaining pstack

The source is [backnotprop/pstack](https://github.com/backnotprop/pstack/tree/dc8edf6e5e0dcff3bfd5ab6e4390916df0ad0c44)
at commit `dc8edf6e5e0dcff3bfd5ab6e4390916df0ad0c44`. The local Git
remote `upstream` tracks main for reference. Remote settings stay in this
checkout. For a fresh clone the source URL is https://github.com/backnotprop/pstack.git.

1. Compare the pinned source tree with the proposed revision in an isolated
   folder. Apply individual changes to the local copy. Never merge the
   upstream tree into the research workspace or replace the skills wholesale.
2. Map upstream skills into `.agents/skills/`, agents into `.agents/agents/`
   and platform notes into [harness](harness/). Preserve Codex invocation
   policies and executable bits. Keep i-have-adhd and its license independent.
3. Preserve the local playbook list in poteto-mode. Review every new route,
   worker, script, example and completion step for remote side effects. Keep
   evidence, planning, history lookup and delivery local. Leave upstream
   automations, publishing tools and worktree cleanup out of the workspace.
4. Run `python3 scripts/check_workspace.py` and verify host discovery.
   Record the new commit here and in the project README after verification.
