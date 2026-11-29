---
name: flow-help
description: Show Flow v2 workflow commands, role use and normal installation guidance.
---

<!-- Managed by Flow v2.0; edit source, then publish/update the managed release. -->

This is Flow v2.0, powered by Goose/LangGraph. Use the installed v2 launcher `FLOW_V2`; shell commands and native skills are different surfaces. Replace PROJECT, ID, FILE and ACTOR with actual values. For work-item commands the full prefix is `FLOW_V2 --project PROJECT --work ID`; append the subcommand shown below. Read exact controlled references and preserve revision history. Existing native-host permissions, external-action approvals, account sessions and broad normal role tools apply. No new credentials or global security settings. Preserve Flow v1 and historical .flow artifacts; do not migrate active v1 work. Goose/LangGraph owns coordination and specialist dispatch across all stages. The host only handles conversation and human decisions.

Specialist expertise is available under `SOURCE/role-bundle/.agents/agents/` and its catalog. If a role name is not registered in the native host, request its work through the Goose/LangGraph stage coordinator; do not invent a registered agent or reinstall legacy registrations. Goose uses the existing role recipes for delivery.

Explain Flow v2.0: native host owns shaping/user decisions; LangGraph owns state/approvals; Goose owns specialist execution/provider choices. Run `FLOW_V2 --help` or `FLOW_V2 --version` if needed. Read SOURCE/FLOW_V2_INSTALL.md for the command mapping, selection/update/restore instructions and current limitations. List the 13 existing specialist roles only when useful; do not run a role qualification campaign. Native flow-* skill names select this workflow only after explicit cutover, or through the side-by-side flow-v2 entry skill. Never silently route an existing v1 run into v2.

Informational operations: `metrics [summary|sessions|context]` reads Goose observations, `cost`/`harvest`/`normalize` preserve native-history reporting, and `model context/resolve` remains read-only. Discovery: `runs`, `status --legacy`, `archive list/search` (plus qualified `legacy-*` views), `backlog`, `gaps`, and `projects --file`. Do not invent missing native metrics, bills, registry contracts or checkpoint compatibility. See `SOURCE/FLOW_V2_OPERATIONS.md` for exact syntax and ownership; no new usage/rate gates apply.

Standalone reviews: `/review SUBJECT` or `/flow-review --native SUBJECT` uses
`SKILLS/review/SKILL.md`. The current native host dispatches Flow roles and
knowledge directly to its own subagents, without Goose or LangGraph. Shell
`FLOW_V2 review --request REQUEST --roles ROLE... --host codex|claude` prepares
the packet only. Workflow agents use native SDKs; new work has no execution
deadline unless one is explicitly requested. `FLOW_V2 stop --job JOB_ID` requests
cancellation and preserves partial effects.
