# Waypoint Skills

[中文](README_CN.md) · [Architecture](ARCHITECTURE.md) · [Installation](#installation)

Waypoint helps you define a goal, split it into independently verifiable Features and check delivery against evidence. The executor chooses the implementation. Every skill works independently.

## Default path in 1.0

```mermaid
flowchart TD
    A[User request] --> B[Key doubts about the goal or solution?]
    B -->|Yes| C[product-discovery]
    C -->|Worth pursuing| D[goal-planning]
    C -->|Not worth building| Z[Stop or change direction]
    B -->|No| D

    D --> E[feature-spec]
    E --> F[implement]
    F --> G[feature-close]

    G -->|Implementation falls short| F
    G -->|Spec needs revision| E
    G -->|Assumption disproved| C
    G -->|Accepted| H[Overall goal achieved?]

    H -->|Next Feature| E
    H -->|Replan| D
    H -->|Yes| I[Done]

    classDef step fill:#00294d,stroke:#24445e,color:#99d1ff,rx:16,ry:16
    classDef decision fill:#00101c,stroke:#18527e,color:#99d1ff,stroke-dasharray:4 3,rx:16,ry:16
    class A,C,D,E,F,G,I,Z step
    class B,H decision
```

1. Use [`goal-planning`](skills/waypoints/goal-planning/SKILL.md) to identify the problem and how to recognize success before choosing Features. Detail only the current one. A precise bug and regression condition can already define one Feature.
2. Use [`feature-spec`](skills/waypoints/feature-spec/SKILL.md) to agree on outcome, scope, acceptance gates and sufficient evidence. Reuse the request or an existing issue when adequate.
3. Give the whole Feature to the authorized executor for implementation, testing and review. Respect host invocation restrictions and project commit rules.
4. Use [`feature-close`](skills/waypoints/feature-close/SKILL.md) to verify each gate. During authorized delivery, repair failures and recheck affected gates and regressions. Keep missing evidence pending and revisit the promise when the contract falls short. After acceptance, check the original goal before continuing, replanning or stopping.

For example, a team wants faster human review without more critical misses. Samples can show that ordinary imports require no action and binding changes stay visible. Proving the speedup requires comparable human review times and missed-issue records. If this delivery only promises a trial version, the speedup stays open at goal level.

### When do I need a Milestone?

Start with **Goal → Feature**, even when people work in parallel. Invoke `milestone-planning` explicitly when the team needs a shared decision on scope, owners and dependencies.

| Question | Skill | Example request |
| --- | --- | --- |
| What counts as success and which Features will get us there? | `goal-planning` | Help new engineers diagnose production errors independently. Define success before choosing Features. |
| Which Features ship together and who owns them? | [`milestone-planning`](skills/waypoints/milestone-planning/SKILL.md) | Select this release from existing Features and identify owners and blockers. |

A Goal can span Milestones, and a Milestone can include Features from several Goals. [See the collaboration diagram](ARCHITECTURE.md#goals-and-milestones).

## Installation

The core workflow uses three Waypoint skills. You can also install them individually. To try a local checkout, replace `Adol1111/waypoint` with `.` from the repository root.

```bash
npx skills add Adol1111/waypoint --list
npx skills add Adol1111/waypoint \
  --skill goal-planning --skill feature-spec --skill feature-close
```

### Optional third-party skills

Waypoint works without these extras from [mattpocock/skills](https://github.com/mattpocock/skills). Review the source and run only the commands you need, or keep using your own tools.

| Purpose | Install individually |
| --- | --- |
| Implement a Feature from a spec | `npx skills add mattpocock/skills --skill implement` |
| Test-driven development | `npx skills add mattpocock/skills --skill tdd` |
| Code review | `npx skills add mattpocock/skills --skill code-review` |
| Session handoff | `npx skills add mattpocock/skills --skill handoff` |
| External research | `npx skills add mattpocock/skills --skill research` |
| Challenge assumptions | `npx skills add mattpocock/skills --skill grilling` |
| Module and interface design | `npx skills add mattpocock/skills --skill codebase-design` |
| Split work into tickets (the basis for Waypoint’s Task planning method) | `npx skills add mattpocock/skills --skill to-tickets` |

## Optional skills

Try [`product-discovery`](skills/waypoints/product-discovery/SKILL.md) when a reference product masks an unclear need, repeated changes leave the same difficulty, or someone asks whether the idea merits investment. Compare the baseline with simpler options, including stopping. Skip discovery for validated decisions and precise fixes.

**From discovery to planning.** `product-discovery` closes with a recommendation, what the user chose, benefits still to test and what to defer. Discussion ends with a reply. When authorized to record the decision, update the existing record first. In a fresh session, give that conclusion and the current plan to `goal-planning`. It explains which Features to keep, revise or defer, preserves past acceptance and adds only missing independent outcomes. Either skill works alone.

Invoke [`waypoint-workflow`](skills/workflows/waypoint-workflow/SKILL.md) explicitly. Asking for directions gets one read-only recommendation. Requesting delivery runs the loop within the authorized scope. Discussion and planning alone grant no coding permission. Ordinary audits skip Git prompts. Confirm each merge, branch or worktree deletion and discard separately with exact targets.

```bash
npx skills add Adol1111/waypoint --skill product-discovery
npx skills add Adol1111/waypoint --skill waypoint-workflow
```

Example requests

- “Use $goal-planning to break down the goal of helping new engineers diagnose production errors. Plan only.”
- “Use $waypoint-workflow to implement and verify the existing spec. Keep the branch.”
- “Use $feature-close for a read-only audit and identify missing evidence.”

## Upgrade from 0.x

Refresh the active project or global copies, preserving local customizations. Keep existing Features, Tasks, owners and acceptance commitments in place. Solo work needs no identity setup or new documents. For shared work, use the named target or the current actor's unique matching Feature. Never infer ownership from the branch.

- Explicitly invoke [`milestone-planning`](skills/waypoints/milestone-planning/SKILL.md) and [`task-planning`](skills/waypoints/task-planning/SKILL.md) for team scheduling and handoffs, or [`technical-design`](skills/waypoints/technical-design/SKILL.md) and [`implementation-plan`](skills/waypoints/implementation-plan/SKILL.md) for separate review of technical choices or recovery strategy.
- Use [`domain-context`](skills/waypoints/domain-context/SKILL.md) for terms and architecture decisions. Matt's `handoff` can transfer assumptions, failed attempts, missing evidence and links to the original records.
- Request [`docs-workflow-bootstrap`](skills/setup/docs-workflow-bootstrap/SKILL.md) only when a scaffold helps. Optional layouts include `docs/work/features/<feature>/` and `docs/work/milestones/<milestone>/features/<feature>/`. Keep a single authoritative acceptance checklist.
- Keep an existing external tracker. Otherwise optionally invoke [`local-work-tracker`](skills/setup/local-work-tracker/SKILL.md) for Feature ownership and lifecycle. Task status stays in its original authority. Keep credentials out of `.waypoint/local.yaml`. The tracker’s `whoami` returns only the validated `actor_id`. See [collaboration details](ARCHITECTURE.md).

## Migration from the previous catalog

- `roadmap-planning` → `milestone-planning`
- `task-spec` → `feature-spec`
- `task-state` → external tracker or explicit `local-work-tracker`
- `task-execution-simple` → Matt `implement`
- `milestone-workflow` → shared Milestone artifacts plus tracker; no stateful workflow replacement

Retired implementations were removed after the `0.3.x` migration window. [`skills/deprecated/`](skills/deprecated/README.md) now contains replacement and uninstall guidance only, with no installable skills. Remove project-scoped installed copies from every agent with:

```bash
npx skills@latest remove roadmap-planning task-spec task-state task-execution-simple milestone-workflow --agent '*'
```

Add `--global` when removing global installations. Review the targets shown by the CLI before confirming.

## Validation

```bash
scripts/validate.sh
```

The suite validates skill metadata, independent usage, template ownership, authorization boundaries, Feature/Task semantics, and the local tracker script.

## Releases

Waypoint uses [Changesets](https://github.com/changesets/changesets). Add one `.changeset/*.md` fragment for every user-visible skill change.
