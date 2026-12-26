"""Checks that the skills, their shared rules and the documentation agree. No dependencies."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
COMMANDS = {"specflow", "spec", "spec-plan", "spec-approved", "spec-impl", "spec-check", "spec-change", "spec-fix", "spec-ask", "spec-list"}
OPTIONS = {"autoCreateBranch": "false", "autoImplementSteps": "false", "autoCheckAcceptanceCriteria": "true"}
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def read(path):
    return path.read_text(encoding="utf-8")


def section(text, title):
    match = re.search(rf"^## {title}\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return match and match[1].strip()


skills = {p.parent.name: read(p) for p in SKILLS.glob("*/SKILL.md")}
check(set(skills) == COMMANDS, f"skills: expected {sorted(COMMANDS)}, found {sorted(skills)}")

for name, text in skills.items():
    parts = text.split("---\n", 2)
    check(len(parts) == 3 and not parts[0], f"{name}: the front matter is missing")
    fields = dict(line.split(": ", 1) for line in parts[1].strip().split("\n"))
    check(fields.get("name") == name, f"{name}: the name does not match the folder")
    check(20 < len(fields.get("description", "")) <= 1024, f"{name}: invalid description")
    check(fields.get("disable-model-invocation") == "true", f"{name}: Claude could run it by itself")
    for key, value in fields.items():
        # Invalid YAML makes the installer skip the skill without a message.
        check(value.startswith('"') or not re.search(r"^[\[{&*!|>%@`']|: | #", value), f"{name}: quote the value of {key}")
    for command in re.findall(r"^!`(.*)`$", text, re.M):
        # An argument could break the command or run something else.
        check("$ARGUMENTS" not in command, f"{name}: arguments inside a shell command")
        check("||" in command or command.startswith("date"), f"{name}: '{command}' stops the skill if it fails")
    tools = fields.get("allowed-tools", "")
    check("git push" not in tools, f"{name}: push must always ask")
    if name in ("spec-ask", "spec-list"):
        check(not re.search(r"\b(Edit|Write|git add|git commit)\b", tools), f"{name}: must be read-only")
    check(("git commit" in tools) == (section(text, "Commits") is not None), f"{name}: commits without their rules, or the opposite")

for name, text in skills.items():
    check(section(text, "Any agent") is not None, f"{name}: the section 'Any agent' is missing")
    codex = SKILLS / name / "agents/openai.yaml"
    check(codex.exists() and "allow_implicit_invocation: false" in read(codex), f"{name}: Codex could run it by itself")

for title in ("Any agent", "Commits", "Find the spec", "Keep the plan in sync"):
    versions = {(section(t, title) or "").replace(f"/{n}`", "/X`").replace(f"${n}`", "$X`") for n, t in skills.items()} - {""}
    check(len(versions) == 1, f"section '{title}' differs between skills")
for name in ("spec-approved", "spec-impl", "spec-check", "spec-change"):
    check(section(skills[name], "Keep the plan in sync"), f"{name}: changes the status without updating the plan")
closing = [re.search(r"^1\. Run every check of the project.*?Do not create a tag\.$", skills[n], re.S | re.M) for n in ("spec-impl", "spec-check")]
check(all(closing) and closing[0][0] == closing[1][0], "the closing steps of spec-impl and spec-check differ")

for path in (SKILLS / "spec/SKILL.md", ROOT / "docs/CONFIGURATION.md"):
    block = re.search(r"```yaml\n(.*?)```", read(path), re.S)
    found = dict(re.findall(r"^(\w+): (\w+)$", block[1], re.M)) if block else {}
    check(found == OPTIONS, f"{path.name}: the options do not match")
for option, value in OPTIONS.items():
    check(f"`{option}: {value}`" in skills["spec-impl"], f"spec-impl: wrong default for {option}")

template = re.search(r"^````markdown\n(.*?)^````$", read(SKILLS / "spec/template.md"), re.S | re.M)
specs = {"template.md": template[1] if template else "", **{p.name: read(p) for p in (ROOT / "examples").glob("*.md")}}
for name, text in specs.items():
    header = re.match(r"# SPEC \d+ — .+\n\n((?:> .*\n)+)\n---\n", text)
    check(header, f"{name}: the title, the metadata or its separator is missing")
    lines = header[1].splitlines() if header else []
    check(not header or len(lines) in (12, 13), f"{name}: expected 12 metadata fields, found {len(lines)}")
    check(all(re.match(r"> \*\*[^*]+:\*\* \S", line) for line in lines), f"{name}: invalid metadata line")
    # Without two spaces at the end, Markdown joins the lines.
    check(all(line.endswith("  ") for line in lines[:-1]), f"{name}: a metadata line does not end with two spaces")
    check(len(re.findall(r"^## ", text, re.M)) == len(re.findall(r"\n\n---\n\n(?=## )", text)), f"{name}: a section has no separator")

template = re.search(r"^````markdown\n(.*?)^````$", read(SKILLS / "spec-plan/template.md"), re.S | re.M)
plan = template[1] if template else ""
rows = re.findall(r"^\| \[?(\d+)\]?\S* \| \[(.+?)\]\(#(\S+)\) \| \S+ \| .+ \|$", plan, re.M)
sections = re.findall(r"^## (\d+) · (.+)\n\n```text\n/spec ", plan, re.M)
check(rows and [row[:2] for row in rows] == sections, "plan template: the table and the sections do not match")
for number, topic, anchor in rows:
    slug = re.sub(r"[^\w\- ]", "", f"{number} · {topic}".lower()).replace(" ", "-")
    check(anchor == slug, f"plan template: the link of {number} should be #{slug}")

documents = [*ROOT.glob("*.md"), *(ROOT / "docs").glob("*.md"), *(ROOT / "examples").glob("*.md")]
for path in [*documents, *SKILLS.rglob("*.md")]:
    for command in re.findall(r"(?<![\w./])/(spec(?:-[a-z]+)*)\b(?![/.])", read(path)):
        check(command in COMMANDS, f"{path.name}: /{command} does not exist")
for path in documents:
    for link in re.findall(r"\]\(([^)#]+)|<img src=\"([^\"]+)", read(path)):
        link = link[0] or link[1]
        check(link.startswith(("http", "mailto")) or (path.parent / link).exists(), f"{path.name}: broken link {link}")
for command in COMMANDS:
    for path in (ROOT / "README.md", ROOT / "docs/COMMANDS.md", SKILLS / "specflow/SKILL.md"):
        check(f"`/{command}" in read(path), f"{path.name}: /{command} is not documented")

hidden = json.loads(read(ROOT / "skills.sh.json"))["hidden"]
check(sorted(hidden) == sorted(COMMANDS - {"specflow"}), "skills.sh.json: it must hide every skill except specflow")

for error in errors:
    print(f"- {error}")
print(f"{len(errors)} errors" if errors else f"OK: {len(skills)} skills")
sys.exit(bool(errors))
