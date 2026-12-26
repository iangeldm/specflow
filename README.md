<div align="center">

<img src="assets/brand/logo-256.png" width="112" height="112" alt="SpecFlow logo">

# SpecFlow

### Agree on what will be built before the code exists. Specs for your coding agent, in three commands

[![CI](https://github.com/iangeldm/specflow/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/iangeldm/specflow/actions/workflows/ci.yml)
[![Version](https://img.shields.io/badge/version-0.1.0-10B981)](CHANGELOG.md)
[![License](https://img.shields.io/badge/license-MIT-000000)](LICENSE)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-iangeldm-FFDD00?logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/iangeldm)

[**Commands**](docs/COMMANDS.md) &nbsp;•&nbsp;
[**Configuration**](docs/CONFIGURATION.md) &nbsp;•&nbsp;
[**Changelog**](CHANGELOG.md) &nbsp;•&nbsp;
[**Contributing**](CONTRIBUTING.md) &nbsp;•&nbsp;
[**Support**](#support-the-project)

</div>

---

## What it is

You describe a feature. Your agent studies your project, questions what is not clear and writes a spec with everything needed to
build it. You approve it, and the agent implements it step by step.

- **It asks first:** with options to choose from, about your code and your case.
- **It splits what is too large:** a long list of requests becomes an ordered plan of specs.
- **One file per feature:** solution, steps, criteria and decisions, in `specs/`.
- **One commit per step:** only if the checks pass, and without AI signatures.
- **It proves the result:** each acceptance criterion needs real evidence.

## Install

```bash
npx skills add iangeldm/specflow --skill '*'
```

It asks which agents you use and puts the skills where each one reads them. To choose without questions, add
`--agent claude-code`, `--agent codex` or `--agent cursor`. Add `--global` to have it in all your projects.

| Agent | Folder | How to run a command | Status |
| --- | --- | --- | --- |
| Claude Code | `.claude/skills/` | `/spec` | Tested |
| OpenCode | `.agents/skills/` | `/spec` | Tested |
| Codex | `.agents/skills/` | `$spec` | Adapted, not tested yet |
| Cursor | `.agents/skills/` | `/spec` | Adapted, not tested yet |
| Others with [Agent Skills](https://agentskills.io) | `.agents/skills/` | Ask for the skill by name | Not tested |

If you try it in another agent, [tell us how it went](https://github.com/iangeldm/specflow/issues/new/choose).

## How it works

```text
/spec Assign each chat to an advisor according to the customer segment
/spec-approved @specs/01-assign-chats-by-segment.md
/spec-impl @specs/01-assign-chats-by-segment.md
```

1. **`/spec`** studies, asks and writes the spec as `pending`. It does not touch the code.
2. **`/spec-approved`** marks it as `approved` and offers to commit it.
3. **`/spec-impl`** implements it. It refuses if the spec is not approved or there are uncommitted changes.

And when you need them:

| Command | For |
| --- | --- |
| `/spec-plan` | Turning a long list of features into ordered specs |
| `/spec-check` | Checking the acceptance criteria |
| `/spec-change` | Changing or extending a spec |
| `/spec-fix` | Correcting something already implemented |
| `/spec-ask` | Asking about a spec, or for a critical opinion |
| `/spec-list` | Seeing what is pending |
| `/specflow` | Seeing the commands, and installing the missing ones |

### When you want many things at once

```text
/spec-plan Fix the login, add dark mode, export the reports to CSV and redesign the home page...
/spec 1
```

`/spec-plan` goes through everything you asked for, asks up to 15 questions and writes `docs/SPEC-PLAN.md`: a table with the
status of each spec and a prompt for each one. `/spec 1` creates the first, and the other commands keep the table up to date.

## Good to know

- Only you should start these commands. Claude Code enforces it, and Codex has a setting for it that is included. In other
  agents it can depend on the instructions.
- The rules are instructions that the agent follows, not a program that enforces them. Review the spec and the commits.
- If you have a personal skill with the same name in `~/.claude/skills/`, Claude Code uses that one.

## Stack

[Agent Skills](https://agentskills.io) in Markdown. There is nothing to compile.

## Getting started

Requirements:

- A coding agent that supports skills, such as [Claude Code](https://code.claude.com)
- **Git**
- **Node.js**, only to install with `npx`

To work on SpecFlow:

```bash
git clone https://github.com/iangeldm/specflow.git
cd specflow
python tests/check.py
```

## Documentation

| Document | Contents |
| --- | --- |
| [Commands](docs/COMMANDS.md) | The 10 commands and the statuses |
| [Configuration](docs/CONFIGURATION.md) | Options, commits and permissions |
| [Example](examples/01-assign-chats-by-segment.md) | A spec written with `/spec`, in Spanish |
| [`PRODUCT.md`](PRODUCT.md) | Users, purpose and voice |
| [`CHANGELOG.md`](CHANGELOG.md) | Version history |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to contribute |
| [`SECURITY.md`](SECURITY.md) | Supported versions and how to report a flaw |

## Support the project

If SpecFlow helps you, you can buy me a coffee or give the repo a star ⭐.

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-Support%20SpecFlow-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/iangeldm)

## License

Code released under the [MIT](LICENSE) license. You can use, copy, modify and
distribute it for anything you like, on one condition: keep the copyright notice.

## Credits

SpecFlow started from the `spec` and `spec-impl` skills by **Fernando Herrera**, published under the MIT license. Thank you.

## Author

**Angel De La Torre**

- GitHub: [@iangeldm](https://github.com/iangeldm)
- LinkedIn: [@iangeldm](https://www.linkedin.com/in/iangeldm)
- X: [@iangeldm](https://x.com/iangeldm)
- Website: [angeldm.dev](https://angeldm.dev)

---

<div align="center">

If anything in this repo helped you, leave a star ⭐

A project by [Angel DM](https://angeldm.dev)

</div>
