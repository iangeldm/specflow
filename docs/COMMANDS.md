# Commands

Only you start them: the agent must not do it by itself. In Codex, write `$spec` instead of `/spec`. `@spec` can be the path (`@specs/39-advisors.md`), the number
(`39`) or the slug. If only one spec fits, you can omit it.

| Command | What it does | Changes |
| --- | --- | --- |
| `/spec <idea>` | Studies the project, asks and writes the spec | The spec, and its row in the plan |
| `/spec-plan <everything you want>` | Splits a long request into ordered specs, with a prompt for each one | `docs/SPEC-PLAN.md` |
| `/spec-approved @spec` | Approves it and offers the commit | The spec |
| `/spec-impl @spec` | Implements it, with one commit per step | Code and spec |
| `/spec-check @spec` | Checks the acceptance criteria and closes the spec | Spec, version, changelog and documentation |
| `/spec-change @spec <change>` | Changes or extends it, and returns it to `pending` | The spec |
| `/spec-fix @spec <problem>` | Fixes or improves something already implemented | Code and spec |
| `/spec-ask @spec <question>` | Answers, or gives a critical opinion | Nothing |
| `/spec-list [filter]` | Shows status, progress and next step | Nothing |
| `/specflow` | Presents the commands and offers to install the missing ones | Nothing in your code |

## Status

```text
pending → approved → in-progress → implemented
   ↑_________|____________|
         /spec-change
```

`obsolete` is for a spec that will not be done or was replaced. You set it by hand.

## /spec

```text
/spec Assign each chat to an advisor according to the customer segment
```

It asks in rounds, with options to choose from and a free answer. When nothing is left to assume, it writes
`specs/NN-slug.md` with the solution, the steps, the criteria, the discarded decisions and the recommended version. It does
not write code.

If there is a plan, `/spec 43` uses the prompt of that entry, and `/spec` alone proposes the next one.

## /spec-plan

```text
/spec-plan Fix the login, add dark mode, export the reports to CSV and redesign the home page...
/spec-plan
```

It lists everything you asked for, studies the project and asks what is not clear: at most 15 questions in total. Then it
proposes how to split it and, with your yes, writes `docs/SPEC-PLAN.md`:

- a table with the number, topic, version and status of each spec;
- a section for each one, with a prompt ready to paste.

Run it again to add more: entries that already have a spec are not edited. Without a message, it only corrects the table.

`/spec`, `/spec-approved`, `/spec-change`, `/spec-impl` and `/spec-check` update the row of their spec, in the same commit when
there is one. The spec has a link to the plan, and the plan to the spec. A spec outside the plan does not take its numbers.

If you change a status by hand, change it in both files, or run `/spec-plan` without a message.

## /spec-approved

Changes `pending` to `approved` and asks whether to commit. You can also change the status by hand.

## /spec-impl

It does not start if:

- the project is not a Git repository;
- the spec is not `approved`, or `in-progress` to continue it;
- it depends on a spec that is not implemented;
- there are uncommitted changes. If the spec is the only one, it offers to commit it.

It first runs the checks of the project, to know what was already failing. Then each step: implement, check, tick, review and
commit. At the end it reviews the complete change and checks the criteria. If the spec is `medium` or `large`, a subagent that
did not write the code reviews it too. This uses more tokens.

If you stop halfway, run it again: it continues from the first unfinished step.

## /spec-check

It only accepts real evidence: a test, a command or what you confirm by hand. If everything passes, it marks the spec as
`implemented` and updates the version and the changelog, if the project has them, and the documentation that the change left
out of date. It does not create tags.

## /spec-change

```text
/spec-change 39 VIP customers always go to the senior advisor
```

Finished steps are kept, and new ones are added for the change. You have to approve it again. An implemented spec is not
rewritten: use `/spec-fix`, or a new `/spec`.

## /spec-fix

```text
/spec-fix 39 a closed chat still counts for the advisor
```

It reproduces the problem, corrects the cause, adds a test, commits it and records it in the spec.

## /spec-ask

```text
/spec-ask 39 what could fail if we have 200 advisors?
/spec-ask 39
```

Without a question, it reviews the spec critically.
