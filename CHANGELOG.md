# waypoint-skills

## 1.0.2

### Patch Changes

- [#32](https://github.com/Adol1111/waypoint/pull/32) [`cf1c95a`](https://github.com/Adol1111/waypoint/commit/cf1c95a43f0c9465819d6eeb58f67e05f2ad445c) Thanks [@Adol1111](https://github.com/Adol1111)! - Distinguish chosen directions from unverified benefits in product discovery. When replanning, reuse existing Features, explain scope changes and deferrals, preserve past acceptance and prioritize missing evidence before adding work.

## 1.0.1

### Patch Changes

- [#30](https://github.com/Adol1111/waypoint/pull/30) [`3579c60`](https://github.com/Adol1111/waypoint/commit/3579c6013410bdd359c9df80c75496ae441b2884) Thanks [@Adol1111](https://github.com/Adol1111)! - Move third-party skill recommendations and individual installation commands to the READMEs. The default install includes only the three core Waypoint skills. Preserve agreed scope, ownership and acceptance gates when reviewing imported records or logs. The local tracker rejects symlinked identity files and returns only the validated `actor_id` from `whoami`.

## 1.0.0

### Major Changes

- [#28](https://github.com/Adol1111/waypoint/pull/28) [`2ac1922`](https://github.com/Adol1111/waypoint/commit/2ac19229a0faaa8fdca50c55ad213e6ebf100046) Thanks [@Adol1111](https://github.com/Adol1111)! - Start with goal-planning, define observable gates in feature-spec and verify outcomes with feature-close. Add optional product-discovery and let waypoint-workflow coordinate explicitly authorized delivery while keeping advice read-only.

  Standalone work no longer requires an owner or a planning tree. Milestone, design, Task and implementation planning are opt-in. Ordinary audits stop without Git prompts. Existing shared commitments and target-specific merge, deletion and discard confirmations remain in force.

## 0.6.2

### Patch Changes

- [#26](https://github.com/Adol1111/waypoint/pull/26) [`13853e9`](https://github.com/Adol1111/waypoint/commit/13853e98effdb57e0cb424b7389a63d32b629ee0) Thanks [@Adol1111](https://github.com/Adol1111)! - Make `feature-close` proactively verify checked and unchecked Acceptance items against the current implementation, run available checks to fill evidence gaps, and correct checkbox marks with item-level evidence before deciding whether closeout can proceed.

  After pre-integration checks pass, actively offer applicable merge, PR/MR publication, or keep-work choices. Verify integration-dependent Acceptance after the selected integration, then ask about cleanup with separate target-specific authorization.

## 0.6.1

### Patch Changes

- [#24](https://github.com/Adol1111/waypoint/pull/24) [`7c6f135`](https://github.com/Adol1111/waypoint/commit/7c6f1359a4ca277c87b5001877e79ab09da15c0b) Thanks [@Adol1111](https://github.com/Adol1111)! - Add a `feature-close` waypoint that audits Task, Feature, and Milestone Acceptance before integration and cleanup.

## 0.6.0

### Minor Changes

- [#22](https://github.com/Adol1111/waypoint/pull/22) [`950d6dc`](https://github.com/Adol1111/waypoint/commit/950d6dce49ad22c972b14b54cfe7b1e41c101921) Thanks [@Adol1111](https://github.com/Adol1111)! - Simplify `local-work-tracker` to maintain local actor identity and Feature ownership, with owner-filtered Feature discovery and lifecycle views instead of a second local Task status and assignment store.

## 0.5.0

### Minor Changes

- [#20](https://github.com/Adol1111/waypoint/pull/20) [`1cd0892`](https://github.com/Adol1111/waypoint/commit/1cd08929a3f6ab65ac5c7f606e193f1c030a0c61) Thanks [@Adol1111](https://github.com/Adol1111)! - Let users choose flat standalone Features or Milestone-grouped Feature documentation, keep Feature IDs globally unique, adapt the local active dashboard to that choice, and preserve stable paths once execution begins.

## 0.4.2

### Patch Changes

- [#18](https://github.com/Adol1111/waypoint/pull/18) [`e07f777`](https://github.com/Adol1111/waypoint/commit/e07f7772204430f65dde7132e53d1f5a7f0b779c) Thanks [@Adol1111](https://github.com/Adol1111)! - Add an optional Milestone-level Feature dependency DAG that makes blocking edges and parallel-ready Features reviewable without duplicating live tracker state.

## 0.4.1

### Patch Changes

- [#16](https://github.com/Adol1111/waypoint/pull/16) [`520087b`](https://github.com/Adol1111/waypoint/commit/520087bd38a4fecddb654c2418f4c3fc7933845a) Thanks [@Adol1111](https://github.com/Adol1111)! - Require technical designs to use concrete schemas, state models, and diffable flow, sequence, or architecture diagrams when those representations materially improve reviewability.

## 0.4.0

### Minor Changes

- Add the requirement-to-Feature-to-completed lifecycle, a generated completed Feature index for local tracking, and safe identity and target resolution through `.waypoint/local.yaml` before user clarification. Remove retired skill implementations after their `0.3.x` migration window while retaining replacement and uninstall guidance.

## 0.3.0

### Minor Changes

- [#14](https://github.com/Adol1111/waypoint/pull/14) [`e841376`](https://github.com/Adol1111/waypoint/commit/e841376f017480655cd389257a17f710d1c50d2b) Thanks [@Adol1111](https://github.com/Adol1111)! - Replace the stateful task workflow with a shared Milestone → Feature → Task collaboration model, Feature-owned specifications and Task graphs, an explicit repository-local tracker fallback, read-only routing, and direct reuse of Matt Pocock's implementation and handoff skills. Migrate `roadmap-planning` to `milestone-planning` and `task-spec` to `feature-spec`, while preserving retired skill snapshots under `skills/deprecated/` with an explicit uninstall command.

## 0.2.5

### Patch Changes

- [#12](https://github.com/Adol1111/waypoint/pull/12) [`2a7312a`](https://github.com/Adol1111/waypoint/commit/2a7312af25d9e58ed5fc73993c2543e484ae888b) Thanks [@Adol1111](https://github.com/Adol1111)! - Load Milestone backlog, discovered-work, and closure rules only for the branches that need them, with sharper completion criteria and a single owner for each task-artifact transition.

## 0.2.4

### Patch Changes

- [#10](https://github.com/Adol1111/waypoint/pull/10) [`0d6cc89`](https://github.com/Adol1111/waypoint/commit/0d6cc891260cd49ed6751f32bcca0377dc70b02a) Thanks [@Adol1111](https://github.com/Adol1111)! - Shape standalone goals or backlog outcomes into verifiable slices, optionally enrich and score Milestone candidates, and return a user-confirmed atomic task batch with durable dependencies and complete coverage to the coordinating workflow.

## 0.2.3

### Patch Changes

- [#8](https://github.com/Adol1111/waypoint/pull/8) [`5526f7e`](https://github.com/Adol1111/waypoint/commit/5526f7e68cb844c137151ea1b3e2ec02585a0b95) Thanks [@Adol1111](https://github.com/Adol1111)! - Treat Milestone backlog as an active unresolved queue: remove promoted or durably resolved items and leave unchanged entries free of review history.

## 0.2.2

### Patch Changes

- [#6](https://github.com/Adol1111/waypoint/pull/6) [`8b1fd63`](https://github.com/Adol1111/waypoint/commit/8b1fd63461afb83ed1801f2ff25b3dc21f7d2c2c) Thanks [@Adol1111](https://github.com/Adol1111)! - Make task execution choose isolation adaptively and create cohesive verified Git checkpoints before advancing when repository and user policy permit.

- [#6](https://github.com/Adol1111/waypoint/pull/6) [`50cdc61`](https://github.com/Adol1111/waypoint/commit/50cdc61b4292940716dca12684412923ef47294e) Thanks [@Adol1111](https://github.com/Adol1111)! - Use acceptance as the durable progress record, create recovery checkpoints only at stopping boundaries, and reserve final verification for task completion.

## 0.2.1

### Patch Changes

- [#4](https://github.com/Adol1111/waypoint/pull/4) [`42685c1`](https://github.com/Adol1111/waypoint/commit/42685c1aa785fe6420fed8764f9e8baff9f513b0) Thanks [@Adol1111](https://github.com/Adol1111)! - Focus technical designs on consequential implementation choices and leave mechanically derivable work out of durable design artifacts.

- [#4](https://github.com/Adol1111/waypoint/pull/4) [`74dbe72`](https://github.com/Adol1111/waypoint/commit/74dbe7264377c00cf97c8b28822f262cef223e82) Thanks [@Adol1111](https://github.com/Adol1111)! - Reserve technical diagrams for genuinely complex relationships and make Milestone discovered-work intake scope-aware, durable, and auditable at closure.

## 0.2.0

### Minor Changes

- [#2](https://github.com/Adol1111/waypoint/pull/2) [`bc8dd46`](https://github.com/Adol1111/waypoint/commit/bc8dd46822a9857a9d1d096d46a4114aaacdc5f0) Thanks [@Adol1111](https://github.com/Adol1111)! - Add an independent technical-design waypoint and separate behavioral task specifications from review-critical architecture and implementation choices.

### Patch Changes

- [#2](https://github.com/Adol1111/waypoint/pull/2) [`a5936a8`](https://github.com/Adol1111/waypoint/commit/a5936a82dad602186b34fa78aee70855a5228e49) Thanks [@Adol1111](https://github.com/Adol1111)! - Make bootstrap completion, implementation decision gates, and next-waypoint recommendations more explicit.

## 0.1.1

### Patch Changes

- [`3a7ded6`](https://github.com/Adol1111/waypoint/commit/3a7ded6f28adef6a4ed8da36685631e080f5e47b) Thanks [@Adol1111](https://github.com/Adol1111)! - Preserve task motivation and optional selection, activation, and reconsideration context without requiring fixed Why or When fields.

- [`2dd5ed9`](https://github.com/Adol1111/waypoint/commit/2dd5ed9b7ebae5c1de87bc95306449968acd700d) Thanks [@Adol1111](https://github.com/Adol1111)! - Add Changesets-based GitHub release automation and standardize contributor tooling on pnpm.

## 0.1.0

### Minor Changes

- Launch Waypoint with six standalone engineering waypoints, two explicitly selected workflows, opt-in documentation bootstrap, bilingual installation guidance, and contract validation.
