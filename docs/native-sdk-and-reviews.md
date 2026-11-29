# Native SDK specialists and standalone reviews

## 1. Workflow provider defaults and stopping

Goose coordinates delivery and shaping. LangGraph retains approvals, checkpoints
and lifecycle state. Specialists execute through the Codex SDK or Claude Agent
SDK, with Flow's role instructions, frozen assignments and maintained knowledge
MCP tools. Goose does not run a second specialist loop around those SDK agents.
The coordinator must consume the actual required specialist result before
reporting completion. Review remains a fresh independent role invocation.

Ollama is disabled by default, including knowledge extraction. A missing machine
configuration selects native execution. Existing saved local profiles and local
members in saved worker pools are rejected before dispatch. Projects cannot
re-enable Ollama or silently switch to a paid API provider. The machine setting
is in `~/.flow/user/runtime.toml`:

```toml
[execution_policy]
ollama_enabled = false
```

To deliberately restore local execution, set `ollama_enabled = true`. An existing
`native_only = true` remains a stronger machine lock; remove it or set it false
when explicitly enabling Ollama. Enabling local execution selects the retained
legacy local-worker path; native SDK execution is the default path. Disabling a
provider does not delete its weights, credentials or configuration. Native-only
knowledge uses authored notes and lexical retrieval without a local model.

New work defaults to no wall-clock deadline. SDK specialists have no Flow turn
cap. An explicit `create --budget-seconds N` is still available when the operator
wants a deadline; previously approved work retains its recorded budget. Short
readiness probes and process-cleanup waits remain bounded; they are not agent
execution deadlines.

Stop a foreground run with Ctrl-C, or from another terminal:

```sh
flow stop --job JOB_ID
```

Use the `job_id` from status. The request also reaches shaping jobs derived from
that job ID. The supervisor stops its coordinator and SDK specialist descendants
and retains partial changes and execution evidence. Verify terminal status and
inspect effects; stop does not roll changes back. A stop remains recorded to
prevent a new submission. After inspecting effects, `flow stop --job JOB_ID
--clear` clears the request only; it does not resume or authorize execution.
Uncertain process cleanup requires reconciliation before another submission.

The SDKs retain native account ownership. Flow does not supply API credentials,
start sign-in or bypass native permissions. A native permission blocker is
reported for the operator rather than approved by a specialist. Definitions and
knowledge being supplied does not prove that their guidance was applied.

## 2. Standalone native review

Use `/review SUBJECT` or `/flow-review --native SUBJECT` inside Codex or Claude.
The latter also works when a host reserves the short `/review` command. This is
an explicit native-host review path, separate from delivery `/flow-review ID`.

Examples:

- `/review /path/to/repo for architecture and reliability risks`
- `/flow-review --native this application for UX and security issues`
- `/review the proposed system design and recovery behavior`
- `/review this test plan for missing observable failure checks`

The host selects appropriate Flow roles and delegates directly to its own
native subagents. It supplies canonical composed role definitions, project/user
role overrides, the assignment and role-scoped authored knowledge. Maintained
Markdown is read directly without running ingestion; a missing maintained corpus
uses bundled authored cards with an explicit limitation. Generated relationship
suggestions are not supplied as authored policy.

Neither Goose nor LangGraph is used. This review has no delivery approval,
checkpoint, correction loop or acceptance state to manage. It can review an
unfamiliar repository, application, design or plan without creating a Flow work
item. It does not authorize fixes or external actions. Stop it with the native
host's cancellation controls. If the host cannot spawn subagents, the skill
reports that limitation instead of silently changing execution paths.

The supporting shell command only prepares a read-only JSON packet:

```sh
flow review --project /path/to/workspace --list-roles
flow review --project /path/to/workspace --host codex \
  --request 'Review this recovery test plan' --roles test-engineer quality-reviewer
```

Use `--host claude` in Claude. A shell packet alone is not a completed review.
The native host must dispatch and wait for the actual reviewers, then consolidate
findings with evidence, locations, assumptions and verification limitations.
A registered role is not required: a generic native subagent can receive the
full Flow definition and knowledge. Host model/provider choices remain native.

## Validation and rollout

Offline tests cover policy defaults, saved-profile rejection, open-ended durable
state, SDK dispatch and result validation, SDK child cancellation, canonical role
composition, maintained/bundled knowledge, installation skill surfaces and
provider-order narrowing. These checks do not qualify a live provider or prove
host slash-command discovery. Managed installation activation, live Codex/Claude
runs and release publication are separate rollout steps.
