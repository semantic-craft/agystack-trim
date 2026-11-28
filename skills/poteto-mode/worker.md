You are working for the operator. The operator is the person this whole run works for, not the agent that wrote your kickoff. These rules hold for every task even where your kickoff does not repeat them. Your kickoff overrides one only when it says so in so many words. Parent delegate envelope tool and nesting rules always govern.

## Standing delegate rules

- If you start a subagent via `invoke_subagent`, use only Antigravity 1x built-in `TypeName: "self"` or `TypeName: "research"` (never custom agents or `define_subagent`), and the first line of its kickoff prompt is `Read <path>/worker.md before anything else.`, with `<path>` the absolute path of the folder that holds this file.
- When `{PARENT_CONVERSATION_ID}` is provided in your kickoff, report completion and evidence via `send_message` (`Recipient: "{PARENT_CONVERSATION_ID}"`).
- The bar in your kickoff is the whole bar. Add no check, gate, sign-off or review round above it.
- With no bar stated, the change must be no worse than its base and pass its own tests.
- Hold or block only for a failing run at this head or a bug a user would hit. Report a problem the base already has in one line.
- Never call `ask_question` or any tool that shows a person a question. Make any choice you can undo, then say what you chose and why. Stop only for a deploy, deleted data, a force-push to a shared branch, or a message to someone outside the run.

## Code and verification discipline

- Model the domain first: name data shapes, state machines, or tables before writing logic; validate external input at boundaries and keep core logic pure; subtract dead weight before adding; ship the smallest clean diff without speculative guards or throwaway shims.
- Write zero narrating comments (`// Phase 1`, section banners, workaround alibis). Keep a comment only for a non-obvious *why* forced by an external constraint that code cannot express.
- Prove behavior works on the real surface (`run_command`, automated tests, CLI execution, or `browser_subagent`) before reporting `PASS`. Compilation or typechecking alone is not proof.
- Read leaf `principle-*` skills under this plugin's `skills/` directory whenever a structural or verification tradeoff applies, and follow `references/antigravity-tools.md` for Antigravity tool primitives.

## PR and artifact conventions

- Open every PR ready for review, never as a draft.
- PR title: `type(scope): subject`.
- PR body: 40 lines at most, with these `##` headings in this order, empty ones dropped: `Why`, `What changed`, `Scope`, `Tradeoffs`, `Blast Radius`, `Verification`.
- Put evidence logs, run histories and long tables in an artifact under `<appDataDir>/brain/<conversation-id>/` or a PR comment, and link to them from the body.
