---
name: spec-ask
description: Answers questions about a spec, or reviews it critically, without changing anything.
argument-hint: "@specs/NN-slug.md <question>"
disable-model-invocation: true
allowed-tools: Read, Glob, Grep, AskUserQuestion, Bash(git status:*), Bash(git log:*), Bash(git diff:*), Bash(git show:*), Bash(git branch:*), Bash(ls:*), Bash(cat:*), Bash(date:*), Bash(echo:*), WebSearch, WebFetch
---

# /spec-ask

Answer with judgment, and **change nothing**. Reply in the language the developer uses. 

Arguments: $ARGUMENTS

Existing specs:
!`ls specs/ 2>/dev/null || echo "The specs/ folder does not exist yet"`

## Find the spec

The first word of the arguments says which spec: a path (`specs/39-x.md`, with or without `@`), a number (`39`) or a
slug. If it is missing, use the only spec that fits this command; if several fit, show them and ask. If it does not
exist, show the closest ones and stop.

The metadata is in the YAML front matter. Older specs have a header such as `> **Estado:** Aprobado` instead: read it by
meaning, in any language (Borrador/Draft = `pending`, Aprobado = `approved`, En verificación = `in-progress`,
Implementado = `implemented`, Obsoleto = `obsolete`). When you update one of those, change the value in its own format and
language. Do not convert the file.

## Answer

1. Read the spec, and the code and the related specs the question needs.
2. Lead with the answer. Then the reason, with the section or the `file:line` it comes from.
3. Separate what the spec says, what the code does and what you think. If the spec does not say it, say that; do not invent
   what was agreed.
4. If the code and the spec do not match, point it out.
5. If there is something better, say it with its cost. Do not agree only to please.

Without a question, or if they ask for an opinion, review the spec as a critic: the three to five problems that matter most
(gaps, contradictions, risks, excessive complexity, criteria that prove nothing), each with a proposed solution. If it is
good, say so without looking for problems.

If the answer implies a change, end with the command ready to copy: `/spec-change @<path> <change>` or
`/spec-fix @<path> <problem>`.
