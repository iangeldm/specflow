# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- `/specflow`: presents the package and offers to install the commands that are missing.

### Changed

- skills.sh lists only `specflow`, as the entry to the whole package. The installation does not change.

## [0.1.0] — 2026-12-26

### Added

- `/spec`, `/spec-approved` and `/spec-impl`: from the idea to the code, with one commit per step.
- `/spec-plan`: splits a long request into ordered specs, with at most 15 questions, and writes `docs/SPEC-PLAN.md` with a
  prompt for each one. The specs and the plan are linked, and the other commands update its table.
- `/spec` accepts the number of an entry of the plan, such as `/spec 43`.
- `/spec-list` shows the entries of the plan that have no spec yet.
- `/spec-check`, `/spec-change`, `/spec-fix`, `/spec-ask` and `/spec-list`.
- Independent final review by a subagent in `medium` and `large` specs.
- Update of the documentation that a change leaves out of date.
- Support for other agents: Codex, Cursor, OpenCode and those that read `.agents/skills/`.
- Configuration in `specs/.spec-config.yml`.
- Support for older specs with YAML front matter.

### Changed

- The metadata of a spec is a Markdown quote under the title instead of YAML front matter, in the language of the spec.
- `---` separators between the sections of a spec.
