# Configuration

`/spec` creates `specs/.spec-config.yml` the first time. If it already exists, it keeps your values.

```yaml
# Create a branch (spec-NN-slug) before implementing.
autoCreateBranch: false

# Continue with the next step without waiting for a review. Each step is committed in both cases.
autoImplementSteps: false

# When the steps are finished, check the acceptance criteria and mark the spec as implemented.
autoCheckAcceptanceCriteria: true
```

| Option | `true` | `false` |
| --- | --- | --- |
| `autoCreateBranch` | Works on `spec-NN-slug`, and at the end asks whether to push it and open a pull request | Works on the current branch |
| `autoImplementSteps` | Commits each step and continues | Before each commit, waits for your review |
| `autoCheckAcceptanceCriteria` | `/spec-impl` ends by checking the criteria | The spec stays `in-progress` until you run `/spec-check` |

Key names are not case-sensitive. A missing or invalid value counts as the default.

## What does not change

- A step does not start until the previous one is committed.
- A step is not committed if it breaks the checks of the project.
- Even with everything automatic, `/spec-impl` stops when there is a doubt, a destructive action, a missing credential or an
  error it could not fix in three attempts.
- Nothing is pushed without asking.

## Commits without AI names

The skills forbid co-authors, "Generated with" and AI names, and check the message after each commit. To disable the
signature of Claude Code everywhere, also outside SpecFlow, add this to your `~/.claude/settings.json`:

```json
{ "attribution": { "commit": "", "pr": "" } }
```

## Permissions

This applies to Claude Code. Other agents use their own permissions and may ask more often.

While a command runs, it can read and edit files, and use `git add` and `git commit`, without asking. If you continue the
conversation with a new message, the usual permissions apply again. Claude Code asks before running your
tests or your build. To avoid it, allow those commands in the `permissions.allow` of your settings.
