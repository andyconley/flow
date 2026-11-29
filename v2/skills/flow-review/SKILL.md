---
name: flow-review
description: Inspect actual candidate review, checks and findings; recover a blocked review explicitly.
---

<!-- Managed by Flow v2.0; edit source, then publish/update the managed release. -->

For an ad hoc review, `/flow-review --native SUBJECT` (or `/review SUBJECT`),
read `SKILLS/review/SKILL.md` and follow its standalone native-subagent path.
Subjects include repositories, applications, system designs and test plans.
This path explicitly allows the host to delegate Flow roles and synthesize the
review, using Flow knowledge directly and bypassing Goose and LangGraph.

For delivery review of an existing work item, use `FLOW_V2 --project PROJECT --work ID status`
and inspect the actual candidate/check/result/closure references, source diff
and test integrity. Delivery review runs automatically in the approved workflow:
Goose coordinates SDK specialists and LangGraph owns durable state. Do not
fabricate or edit a reviewer verdict, silently fix the reviewed candidate, or
conflate model approval with user acceptance. A repaired closed blocked review
may use the explicit candidate-only recovery described in `SOURCE/GLG_RECOVERY.md`.
A standalone native review cannot accept, close or replace that delivery review.
