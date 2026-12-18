# Waypoint Architecture

## Purpose

A goal names the outcome and the evidence that would end the work. A Feature is an independently verifiable contribution. Internal execution belongs to the executor. A concrete request can supply both the goal and its only Feature without any new files, tracking or identity setup.

Check the premise before investing in a proposed solution. When the value is uncertain, compare alternatives and identify what would overturn the decision. For authorized delivery, define gates for the current Feature, implement, review and audit. Repair failures, preserve missing evidence and reopen invalid assumptions. Check the goal after each accepted Feature. A complete list of Features can still leave the goal unproven.

## Goals and Milestones

A Goal groups Features by the outcome they support. An optional Milestone groups them by delivery commitment. In this example, the first release covers parts of two Goals. The investigation Goal extends into the second release.

```mermaid
flowchart LR
    A["Goal · Diagnose incidents independently"] --> F1["F01 · Find the failing request"]
    A --> F2["F02 · Trace the cause"]
    B["Goal · Resume interrupted work"] --> F3["F03 · Restore saved investigations"]
    F1 --> M1["Milestone 1"]
    F3 --> M1
    F2 --> M2["Milestone 2"]
```

Arrows show membership. Each Feature has one authoritative record. Closing a Milestone still leaves each Goal to be checked against its own evidence.

## Optional team collaboration

The remaining hierarchy applies when the team uses shared planning or assignment.

```text
Requirement pool
  ├── Feature — one stable owner
  │   └── Task — one assignee, optional temporary executor
  └── Shared Milestone — optional Feature grouping
      └── Feature — one stable owner
          └── Task — one assignee, optional temporary executor
```

- A requirement-pool entry is a lightweight candidate outcome.
- A Milestone is an optional shared, normally frozen Feature batch with one coordinator and potentially many Feature owners. It is not a prerequisite for Feature work, a serial queue, or a Git boundary.
- A Feature is a complete behavioral and final-acceptance boundary with one stable owner.
- A Task is an optional Feature-owned execution unit used only when work spans people, windows, harnesses, or sessions. Small Features remain unsplit.

Cross-Feature dependencies bind to another Feature or its public contract. A Feature's internal Task graph never becomes another Feature's API.

## Repository layout

```text
skills/
├── waypoints/   # independently useful durable engineering outcomes
├── workflows/   # explicit navigation or authorized delivery
├── setup/       # opt-in repository scaffolding or local tracking
└── deprecated/  # replacement and uninstall guidance only
```

Every atomic skill remains usable without a workflow, bootstrap, fixed docs tree, tracker, branch policy, or commit sequence. A template is a fallback owned only by the skill that creates that artifact.

The deprecated directory contains no installable skills. It preserves replacement and uninstall guidance after retired implementations leave the repository.

## Artifact ownership

| Artifact or action | Owner |
| --- | --- |
| Investment decision and evidence gaps | `product-discovery` |
| Goal exit criteria and Feature boundaries | `goal-planning` |
| Glossary entry and qualifying ADR | `domain-context` |
| Requirement-pool scoring and consumption, shared Milestone Feature selection, ownership, Feature dependency DAG, replanning, and completed-Feature index | `milestone-planning` |
| Feature outcome, acceptance gates and evidence requirements | `feature-spec` |
| Review-critical technical choices and shared implementation contracts | `technical-design` |
| Feature-owned child Task DAG, ownership surfaces, blockers, safe parallelism, and integration proof | `task-planning` |
| One Feature or Task's durable internal execution strategy, stable slices, migration, containment, and rollback | `implementation-plan` |
| Feature closeout: Task/Feature/Milestone Acceptance audit, completion evidence, integration decision, and cleanup handoff | `feature-close` |
| Optional local identity, operational state, and generated Feature-first views when no external tracker exists | `local-work-tracker` |
| Optional Feature-centered docs scaffold | `docs-workflow-bootstrap` |
| One read-only recommendation or authorized delivery loop | `waypoint-workflow` |

Matt Pocock's skills own general clarification, implementation, test-first execution, review, and handoff:

- `grilling` resolves intent;
- `implement` executes a whole Feature or an explicitly assigned shared Task;
- `tdd` and `code-review` support implementation quality;
- `handoff` transfers work without copying durable artifacts;
- `to-tickets` supplies the tracer-bullet planning method adapted by `task-planning`.

Waypoint does not duplicate these protocols.

## Optional Feature documentation

Artifact ownership is semantic, not filename-prescriptive. The Milestone-grouped fallback convention is:

```text
docs/work/
├── index.md
├── requirements.md
├── completed.md
└── milestones/<milestone>/
    ├── milestone.md
    └── features/<feature>/
        ├── feature.md
        ├── spec.md
        ├── design.md
        ├── task-plan.md
        ├── plan.md
        └── tasks/<task>/
            ├── task.md
            └── plan.md
```

Milestones are optional. Without them, use the same Feature contents under `docs/work/features/<feature>/`. The repository or user chooses one placement convention; no atomic Feature or Task skill requires a Milestone.

`feature.md` is always the human entry point after a Feature is materialized. It owns a globally unique stable identity, Feature owner, outcome, canonical Acceptance, references, and any Feature-owned Task list when the Feature is split. The containing Milestone groups human-readable documents but does not own Feature execution.

Other artifacts are threshold-driven:

- a split Feature requires one shared behavioral specification; an unsplit small Feature may keep a compact contract in `feature.md`;
- `design.md` exists only for a concrete material technical choice;
- `task-plan.md` exists only after the user confirms a real child Task graph;
- `plan.md` exists only when one already-bounded execution unit needs durable strategy or recovery beyond an approach preview.

Child Tasks remain under their Feature. Features are grouped beneath Milestones only when the repository adopts that convention; otherwise they remain in the flat Feature root. There is no second authoritative copy of a Feature or global Task directory. Explicit replanning may move an unstarted Feature and its references atomically; after execution begins, later Milestones link a carried Feature at its stable original path.

With the optional requirement pool, the global lifecycle is `requirements.md` → active Feature → `completed.md`. A wholly selected requirement leaves the active pool when its Feature is materialized; partial selection rewrites and rescores only the remainder. Completion removes the Feature from the active view but never moves or deletes its directory. `completed.md` is an ungrouped, newest-first history containing only date, Feature link, and optional one-line outcome.

## Tracking model

Live operational state has exactly one owner:

- use Jira, Linear, GitHub Issues, or another external tracker when configured;
- when local tracking is requested, explicitly initialize `local-work-tracker`;
- never maintain both as competing authorities.

The local fallback deliberately stops at Feature ownership and target resolution. It does not duplicate Task assignment, executor, blockers, MR, or status. Task detail remains in the Feature-owned artifact or the configured external tracker. The default global view is Feature-first.

Feature completion is not a percentage calculation. `feature-close` audits every applicable Task, Feature, and Milestone Acceptance checkbox plus verification and integration evidence before a Feature is closed. Task detail may be summarized by the chosen Task authority, but only the Feature owner confirms completion after Feature Acceptance and integration proof pass. The Milestone coordinator alone confirms Milestone scope changes and closure.

The local fallback uses committed shared configuration, ignored machine-local identity, and flat Feature owner records:

```text
.waypoint/config.yaml
.waypoint/local.yaml      # ignored
.waypoint/tracker/features/ # committed Feature owner records
```

Resolve ownership from the target artifact or configured tracker, explicit request, `.waypoint/local.yaml`, authenticated external identity, then user clarification. Atomic skills read `.waypoint/local.yaml` directly when present; they do not require `local-work-tracker` to be invoked. Its `actor_id` identifies the current actor only. Git author metadata, harness, machine, branch, and temporary window labels are never silently treated as ownership. The local tracker uses one coordinator as writer and does not claim strong consistency across unsynchronized machines or worktrees.

Target resolution is separate from identity resolution. Prefer an exact ID, link, path, or artifact from the current request. When it is omitted, filter active Feature ownership by the resolved current actor. Proceed only for exactly one matching Feature; ask when zero or multiple targets remain. After selecting the Feature, resolve child Task detail from its own artifact or external tracker. Never choose another actor's work, the first ready or unchecked item, recent edits, Git history, or branch naming merely to keep moving.

## Git integration

- Follow repository conventions. Standalone work has no mandatory branch or commit sequence.
- For parallel Tasks, isolate work according to the team’s integration policy.
- Keep publication and commit actions within existing authorization.
- After implementation, `feature-close` checks Task → Feature → Milestone Acceptance and evidence before recommending integration or cleanup; it does not make those actions implicit.
- Safe Tasks should reach `main` through separate MRs early; use flags, compatibility layers, or expand–migrate–contract when intermediate behavior must remain hidden or compatible.
- Use a temporary Feature integration branch only when Tasks cannot safely merge independently. It has one coordinator and accepts changes through MRs, not shared direct pushes.
- Milestones never own branches, commits, pushes, MRs, or merge timing.

Task `completed` means accepted, verified, and safely integrated—not merely coded on a branch. A Feature is closed only after its own Acceptance and Feature-level integration proof pass; a Milestone closes only after its coordinator confirms all required exit criteria.

## Authorization boundaries

These are separate permissions:

1. confirming discussion or shared understanding;
2. creating or approving a planning artifact;
3. implementing a standalone request or implementing one explicitly assigned Feature or Task in shared work;
4. merging one specific MR;
5. deleting a branch/worktree or discarding work.

`ok`, `continue`, planning approval, automatic tool approval, or a ready Task never implies a later permission.

## Optional workflow

`waypoint-workflow` answers guidance requests with one read-only recommendation. A delivery request can already cover specification, implementation, repair and verification across the requested scope. Reuse that authority throughout the loop. Explicit-only skills remain optional and require a direct request. An ordinary audit ends with evidence. Integration and cleanup are separate actions, each merge, deletion or discard requiring target-specific confirmation.
