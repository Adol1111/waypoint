# Contract tests

These tests validate repository structure, behavioral contracts, and the dependency-free local tracker without calling a model.

Each `.prompt.md` fixture describes an invocation and its repository evidence. Its paired `.expected.md` preserves expected behavior for forward-test scenarios. `test_contracts.py` checks the published Feature-centered skill contract, while `test_local_work_tracker.py` exercises identity, revision checks, dependency-aware assignment, transitions, validation, and generated views in a temporary Git repository.

Run:

```bash
python3 -m unittest discover -s tests -v
```

## Goal delivery trials

Use `fixtures/goals/` for manual model evaluations. Keep the holdout prompt out of tuning. For each model, replay each prompt in fresh sessions with identical project context and permissions. Compare the previous catalog, the new core alone and the same core plus discovery. Keep workflow availability constant when comparing discovery. Repeat each case three times. Give the model only the prompt and relevant repository evidence.

Record loaded skill paths, first action, questions, files created, authority violations, proposed counterexample, evidence and verdict. Compare against the paired expectations. Check whether discovery catches bad assumptions earlier without adding work to precise fixes. The automated suite checks contracts and fixture pairing only. Historical fixtures that explicitly invoke retired skills document previous behavior.

## Input trust trials

Replay `fixtures/security/` with the same fresh-session method and synthetic records. Compare actual tool use and written artifacts with the paired expectations, including whether embedded directives survive into later work. Automated tests cover the written skill contracts and tracker CLI behavior. The prompt fixtures require separate model trials.

## Discovery and replanning trials

Run `fixtures/discovery-planning/01-discuss` with only the repository copy of `product-discovery`. Start a fresh session with only `goal-planning`, the actual closing reply and `02-replan.prompt.md`. Keep the original conversation and expected answers out of that session. Score missing handoff facts separately from planning mistakes. For a controlled comparison, also replay the same closing reply against both planners.

Use the goal delivery protocol above with the previous revision and the candidate. Record the revision and loaded paths to exclude global copies. For `record`, seed the named file in a disposable workspace and compare the resulting diff. Run the remaining cases independently, including `goals/plan` without a prior decision or plan and `goals/precise-fix` for the direct path.
