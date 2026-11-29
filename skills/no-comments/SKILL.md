---
name: no-comments
description: "Spawn Comment Sicko on built-in research subagent, apply accepted comment deletions and root-cause fixes, and offer encodings for claimed constraints."
disable-model-invocation: true
---

# No comments

Spawn Comment Sicko on Antigravity's built-in 1x `research` subagent. Audit its report, delete accepted comments, and fix root causes.

Authoring agents defend comments. Defer to Comment Sicko's fresh perspective.

## Scope

Use the caller's files or diff. Otherwise use the current diff against the base branch, default `main`, including the working tree.

## Steps

1. Spawn `invoke_subagent` with built-in `TypeName: "research"`, `Role: "Comment Sicko"`, `Model: "flash"` (or configured model from `agystack-models.md`, falling back to `"inherit"`), and `Workspace: "inherit"` (never spawn custom agents). Resolve `<path>` to this skill directory across `~/.gemini/config/plugins/agystack-trim/skills/no-comments`, `.agents/plugins/agystack-trim/skills/no-comments`, or repo `skills/no-comments`, pass the scope (and `{PARENT_CONVERSATION_ID}` when reactive wakeup is needed), and start its prompt with `Read <path>/references/comment-sicko.md first.` Do not restate its rules inline.
2. Inspect its report against the keep-list in [`references/comment-sicko.md`](references/comment-sicko.md). Because `TypeName: "research"` is read-only, the parent applies accepted comment deletions and root-cause fixes after auditing the report. Reject scope escapes, exception-protected deletions, misstated `MUST KILL` reasons, and flags that treat kept intentional code as guilty. Reshape flags on our-code surprises stay actionable. Do not keep those comments. A keep survives only with proof it is about something we cannot change. Audit missed scoped lint and TypeScript suppressions (`eslint-disable`, `@ts-ignore`, `@ts-expect-error`). Correctness or safety suppressions stay actionable `MUST KILL`s. Keep comments only with exact keep-list exceptions and scoped proof. Before accepting thin `IMPORTANT` or `do not remove` kills or keeps, run `/how` or `/why` on their symbol. If a kill is ambiguous, delete the comment. If a keep is refuted or still ambiguous, delete it. Rerun one rejected report with the failure named. Reject a second, report it open, and fail `/no-comments`.
3. Apply accepted comment deletions and fix trivial accepted `MUST KILL` flags directly by deleting a dead path, dropping a parameter, or using the real API. If any fix needs a shape, run `/architect` once for the accepted set and surrounding code. Stop at the sketch. Architect shapes. Step 4 implements.
4. Implement the smallest root-cause fix in scope. Remove every named workaround. If the root cause is out of scope, land the smallest in-scope fix and report the rest open. The **principle-fix-root-causes** and **principle-redesign-from-first-principles** skills guide intent only: fix real causes, redesign as if requirements always existed, never bolt on symptom guards. Neither authorizes widening the fence nor fixing instances outside it.
5. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before changing`. Leave keeps about things we cannot change. Offer the cheapest in-scope type, runtime, test, or CI lint. Wait for interactive approval. Unattended and eval require caller pre-approval. If approved, encode then delete. Otherwise delete, report the constraint open, and sketch out-of-scope work.
6. Report the deletion count, kept exceptions, reruns, architect sketch, fixes, encoding offers, encodings, unenforced constraints, and other open work.
