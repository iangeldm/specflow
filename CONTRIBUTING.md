# Contributing to SpecFlow

Thanks for your interest in contributing to this project!

## Ways to contribute

- **Report a bug:** use the
  [Bug report](https://github.com/iangeldm/specflow/issues/new/choose) template
  with the steps to reproduce it. Never include keys, passwords or personal data.
- **Suggest an improvement:** use the Feature request template and explain what
  problem it solves.
- **Report a vulnerability:** not in a public issue, follow [SECURITY.md](SECURITY.md).

## Contribute code

1. Fork the repository and clone your fork.
2. Create a branch: `git checkout -b feat/my-feature`.
3. Make your changes.
4. Run `python tests/check.py`.
5. Commit following the structure below.
6. Open a pull request against `main`.

The requirements and installation steps are in the
[README](README.md#getting-started).

## Work on the skills

Each folder in `skills/` is one command. The installer copies them separately, so a skill cannot read files from another
one. That is why some sections, such as "Commits", are repeated: the check fails if they differ.

To try your copy in another project:

```bash
npx skills add ./path/to/specflow --skill '*' --agent claude-code
```

The skills must work in any agent: the section "Any agent" covers what others do not support, and `agents/openai.yaml` stops
Codex from starting them by itself.

If you add or rename a command, update [docs/COMMANDS.md](docs/COMMANDS.md), the README and `skills.sh.json`, which hides
from skills.sh every skill except `specflow`, and the table in `skills/specflow/SKILL.md`. Before adding one, consider
whether an existing command can do it: SpecFlow must stay small.

## Commit structure

`type(scope): description`

| Type       | Use                                 |
| ---------- | ----------------------------------- |
| `feat`     | New feature                         |
| `fix`      | Bug fix                             |
| `docs`     | Documentation                       |
| `style`    | Formatting or visual changes        |
| `refactor` | Same behavior, different code       |
| `perf`     | Performance improvement             |
| `test`     | Tests                               |
| `chore`    | Dependencies, configuration, CI     |
