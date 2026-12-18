---
name: waypoint-workflow
description: Recommend one next skill when asked for guidance, or coordinate goal planning, Feature acceptance, implementation and verification when the user requests delivery. Preserve the requested scope.
---

# Waypoint Workflow

Use the request and relevant existing evidence to choose the mode. Default to navigation when no delivery scope is clear. Invocation alone grants no implementation authority.

## Navigation

For advice or "what next?", act as a read-only navigator. Recommend exactly one next skill with the evidence to reuse, reason and any blocker. Do not invoke the recommendation or change state. For discussion, planning or audit alone, stop at that requested result.

## Authorized delivery

Enter at the first unresolved decision. Reuse proven outcomes and adequate specs. Keep the loop in the current context unless a handoff is needed. Missing files never trigger work.

1. Identify the goal and exit criteria. For uncertain value or repeated dissatisfaction, test the premise with optional `product-discovery` or compare the baseline and a reversible alternative directly. Stop if the premise fails. Use `goal-planning` for broad objectives. A clear fix and regression condition count as one Feature.
2. Use `feature-spec` to fill gaps in the current Feature's observable gates and evidence. Keep later candidates provisional. Skip ceremony when the request already suffices.
3. Give the whole Feature to the authorized executor. Prefer Matt Pocock's `implement` with `tdd` and `code-review` where installed and permitted. Respect host invocation and commit permissions. If unavailable, use the authorized execution path with appropriate tests and review. If a specific required executor is unavailable, report that blocker.
4. Use `feature-close` to check current evidence against every gate and the promised outcome. For implementation failures, repair within scope and recheck affected gates and regressions. For a contract gap, revisit the promise without weakening it. If the premise fails, revisit the goal. For unavailable evidence, preserve pending gates and identify the smallest missing observation. Stop retries when no new evidence or actionable fix remains.
5. After acceptance, check the original goal exit criteria. Stop if met. Within authorized scope, continue with the next supported Feature or replan when evidence changes direction. Never declare success from an empty backlog. Respect separate integration requirements.

When a waypoint is absent, apply its decision directly. Carry forward only the goal, current gates, material decisions, failed assumptions and missing evidence. Neither planning approval nor automatic tool approval expands scope. A specific MR merge or local merge, each branch/worktree deletion and each discard require separate explicit confirmation naming the targets.

## Optional routes

Recommend the following explicit-only skills when relevant and invoke them only on request. Use `milestone-planning` for shared batches, `task-planning` for requested independent handoffs, `technical-design` for review-critical decisions, and `implementation-plan` for requested execution strategy or recovery.

Use `domain-context` for durable terms and ADRs, Matt's `handoff` for transfer, and setup skills (`docs-workflow-bootstrap`, `local-work-tracker`) only on explicit request.

Before execution, honor shared ownership, blockers and assignments when configured. Use the named target or the current actor’s unique matching Feature. Never infer ownership from the current branch. For an otherwise ready but unassigned shared Task, report implementation only as the blocked next capability until assigned by an authorized actor. Do not substitute `local-work-tracker` or infer an assignee. `ready` alone is not assignment.
