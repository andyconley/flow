---
name: review
description: Review a repository, application, system design, test plan or other subject with Flow roles and knowledge using current-host native subagents. Bypasses Goose and LangGraph.
---

<!-- Managed by Flow; standalone native reviews are separate from delivery review. -->

Use this skill for ad hoc `/review SUBJECT` or `/flow-review --native SUBJECT`.
This explicitly permits native-host research, specialist delegation and synthesis
for this standalone review. Do not start a Flow work item or run a delivery stage.
Goose and LangGraph are excluded from this path. Delivery `/flow-review ID`
continues to inspect its existing persisted workflow.

1. Identify the subject and review question from the user's request and available
   context. Subjects may be local or remote repos, running applications, system
   designs, test plans, documents or pasted material. Use normal native tools to
   inspect authorized sources. Ask only when a missing subject blocks review.
2. Run `FLOW_V2 review --project PROJECT --list-roles`. Select the smallest useful
   specialist set from those actual definitions: quality-reviewer for overall
   correctness, architect/solution-architect for system design, test-engineer for
   test plans, security-reviewer for security, ux-specialist for applications,
   and other roles when the subject calls for them. Do not force a code-diff
   review onto a design, test plan or unfamiliar repository.
3. Run `FLOW_V2 review --project PROJECT --host codex|claude --request REQUEST --roles ROLE...`
   with the current host and a shell-safe quoted request. PROJECT is the existing
   working directory; the subject may be elsewhere or a URL. This command only
   prepares a review packet; it does not execute a review or call a model.
4. Delegate each packet agent to a native subagent in the current system. In
   Codex, use its native subagent tool; in Claude, use its native Agent tool.
   Use a registered role only when it represents the supplied definition. A
   generic native subagent with the COMPLETE supplied role instructions,
   assignment, review contract and knowledge is otherwise appropriate. Do not
   assume a role is installed merely because a packet names it. Keep the host's
   current model/provider policy; do not launch a separate SDK client or switch
   systems. If subagents are unavailable, explain that blocker instead of
   pretending they ran or falling back to Goose.
5. Let each reviewer inspect the actual subject with native tools and apply
   relevant knowledge. No Flow time/turn cap. Honor host permissions, user stop
   requests and external-action approvals. Review only; no fixes, installation,
   deployment, sending messages, or delivery acceptance is authorized here.
6. Wait for the assigned reviewers, then consolidate actionable findings by
   severity, evidence and location. Preserve disagreements, assumptions and
   verification gaps. Cite role definitions/guidance where they affected a
   finding. Supplied guidance is not proof it was applied. Disclose bundled-only
   or absent role knowledge. Report what was actually inspected and verified.

Stopping uses the native host's stop/cancel controls. This review creates no
Flow lifecycle state and cannot approve or close a delivery work item.
