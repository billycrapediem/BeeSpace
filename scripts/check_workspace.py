"""Check the project-local pstack distribution without calling a host or network."""
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
skills = root / ".agents/skills"
mode = skills / "poteto-mode"
routes = {p.stem for p in (mode / "playbooks").glob("*.md")}
expected = set("""
authoring-a-skill autonomous-run bug-fix eval feature hillclimb investigation
multi-phase-plan pause-safely perf-issue prototype refactoring runtime-forensics
session-pickup trace-forensics visual-parity
""".split())
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


check(routes == expected, f"Unexpected playbook changes: {routes ^ expected}")
for name in routes:
    check(f"](playbooks/{name}.md)" in (mode / "SKILL.md").read_text(), name)
for name in ("agents", "skills"):
    check((root / ".claude" / name).resolve() == root / ".agents" / name, name)
entries = list(skills.glob("*/SKILL.md"))
matt = {"grill-with-docs", "grilling", "domain-modeling"}
names = {path.parent.name for path in entries}
check(matt <= names, f"Missing discussion skills: {matt - names}")
check(len(names - matt) == 61, "Review the skill inventory")
for note in ("README", "STATUS", "RESEARCH", "GLOSSARY", "DECISIONS"):
    check((root / "docs/agents" / f"{note}.md").is_file(), f"Missing shared note: {note}")
for path in entries:
    header = path.read_text().split("---", 2)[1]
    check(f"name: {path.parent.name}" in header, path)
    if "disable-model-invocation: true" in header:
        policy = path.parent / "agents/openai.yaml"
        check(policy.exists() and "allow_implicit_invocation: false" in policy.read_text(), policy)

blocked = re.compile(
    r"\b(?:prs?|pull[- ]requests?|merge requests?|gh|glab|bugbot|babysit|autopilot|"
    r"issue tracker|tickets?|git push|watch-pr|worktree-cleanup)\b|/(?:issues|pull)/", re.I
)
for folder in (root / ".agents", root / "docs/agents/harness"):
    for path in folder.rglob("*"):
        if not path.is_file() or path.suffix not in {".md", ".sh", ".yaml", ".toml"}:
            continue
        body = path.read_text()
        for number, line in enumerate(body.splitlines(), 1):
            if blocked.search(line):
                errors.append(f"Review remote workflow in {path}:{number}")
        for link in re.findall(r"\]\(([^ )#]+)", body):
            if "://" not in link and "<" not in link:
                check((path.parent / link).exists(), f"{path}: missing {link}")
if errors:
    raise SystemExit("\n".join(map(str, errors)))
print(f"Checked {len(entries)} skills and {len(routes)} playbooks")
