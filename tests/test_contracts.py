from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS_ROOT = ROOT / "skills"
FIXTURES_ROOT = ROOT / "tests" / "fixtures"

WAYPOINT_SKILLS = {
    "goal-planning",
    "product-discovery",
    "domain-context",
    "feature-close",
    "milestone-planning",
    "feature-spec",
    "technical-design",
    "task-planning",
    "implementation-plan",
}
SETUP_SKILLS = {"docs-workflow-bootstrap", "local-work-tracker"}
WORKFLOW_SKILLS = {"waypoint-workflow"}
ALL_SKILLS = WAYPOINT_SKILLS | SETUP_SKILLS | WORKFLOW_SKILLS
DEPRECATED_SKILLS: set[str] = set()
EXPLICIT_ONLY = SETUP_SKILLS | WORKFLOW_SKILLS | {
    "task-planning", "milestone-planning", "technical-design", "implementation-plan"
}

OWNED_TEMPLATES = {
    "goal-planning": set(),
    "product-discovery": set(),
    "domain-context": {"adr-template.md", "glossary-template.md"},
    "milestone-planning": {
        "completed-feature-index.md",
        "requirement-pool-template.md",
        "milestone-template.md",
        "feature-handoff-template.md",
    },
    "feature-spec": {"spec-template.md"},
    "technical-design": {"technical-design-template.md"},
    "task-planning": {"task-plan-template.md"},
    "implementation-plan": {"plan-template.md"},
    "feature-close": set(),
    "docs-workflow-bootstrap": {"feature-convention.md"},
    "local-work-tracker": {"local-tracker-format.md"},
    "waypoint-workflow": set(),
}

SKILL_PATHS = {
    path.parent.name: path.parent
    for category in ("waypoints", "setup", "workflows")
    for path in (SKILLS_ROOT / category).glob("*/SKILL.md")
}


def skill_dir(name: str) -> Path:
    return SKILL_PATHS[name]


def read_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        raise AssertionError(f"missing YAML frontmatter: {path}")
    metadata: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, separator, value = line.partition(":")
        if not separator or not key or not value.strip():
            raise AssertionError(f"invalid frontmatter line in {path}: {line!r}")
        metadata[key] = value.strip().strip('"')
    return metadata


def read_openai_metadata(path: Path) -> tuple[dict[str, str], dict[str, bool]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0] != "interface:":
        raise AssertionError(f"invalid OpenAI metadata root: {path}")
    interface: dict[str, str] = {}
    policy: dict[str, bool] = {}
    section = "interface"
    for line in lines[1:]:
        if line == "policy:":
            section = "policy"
            continue
        if section == "interface":
            match = re.fullmatch(r'^  ([a-z_]+): "([^"]*)"$', line)
            if not match:
                raise AssertionError(f"invalid interface line in {path}: {line!r}")
            interface[match.group(1)] = match.group(2)
        else:
            match = re.fullmatch(r"^  ([a-z_]+): (true|false)$", line)
            if not match:
                raise AssertionError(f"invalid policy line in {path}: {line!r}")
            policy[match.group(1)] = match.group(2) == "true"
    return interface, policy


class RepositoryContractTests(unittest.TestCase):
    def test_expected_skill_catalog_and_categories(self) -> None:
        self.assertEqual(ALL_SKILLS, set(SKILL_PATHS))
        actual = {
            category.name: {
                child.name
                for child in category.iterdir()
                if child.is_dir() and (child / "SKILL.md").exists()
            }
            for category in SKILLS_ROOT.iterdir()
            if category.is_dir()
        }
        self.assertEqual(
            {
                "waypoints": WAYPOINT_SKILLS,
                "setup": SETUP_SKILLS,
                "workflows": WORKFLOW_SKILLS,
                "deprecated": DEPRECATED_SKILLS,
            },
            actual,
        )

    def test_deprecated_directory_contains_guidance_not_skills(self) -> None:
        directory = SKILLS_ROOT / "deprecated"
        archived = {
            child.name
            for child in directory.iterdir()
            if child.is_dir() and (child / "SKILL.md").exists()
        }
        self.assertEqual(DEPRECATED_SKILLS, archived)
        readme = (directory / "README.md").read_text(encoding="utf-8")
        for name in (
            "roadmap-planning",
            "task-spec",
            "task-state",
            "task-execution-simple",
            "milestone-workflow",
        ):
            self.assertIn(name, readme)
        self.assertIn("contains no installable skills", readme)
        self.assertIn("npx skills@latest remove", readme)

    def test_frontmatter_is_minimal_and_complete(self) -> None:
        for name in sorted(ALL_SKILLS):
            with self.subTest(skill=name):
                metadata = read_frontmatter(skill_dir(name) / "SKILL.md")
                self.assertEqual({"name", "description"}, set(metadata))
                self.assertEqual(name, metadata["name"])
                self.assertGreaterEqual(len(metadata["description"]), 80)
                text = (skill_dir(name) / "SKILL.md").read_text(encoding="utf-8")
                self.assertNotIn("[TODO", text)

    def test_openai_metadata_and_explicit_invocation_policy(self) -> None:
        for name in sorted(ALL_SKILLS):
            with self.subTest(skill=name):
                interface, policy = read_openai_metadata(
                    skill_dir(name) / "agents" / "openai.yaml"
                )
                self.assertEqual(
                    {"display_name", "short_description", "default_prompt"},
                    set(interface),
                )
                self.assertTrue(25 <= len(interface["short_description"]) <= 64)
                self.assertIn(f"${name}", interface["default_prompt"])
                expected = (
                    {"allow_implicit_invocation": False}
                    if name in EXPLICIT_ONLY
                    else {}
                )
                self.assertEqual(expected, policy)

    def test_skills_leave_companion_installation_to_users(self) -> None:
        installer = re.compile(
            r"\bskills(?:@\S+)?\s+(?:add|install)\b",
            re.IGNORECASE,
        )
        for name, directory in SKILL_PATHS.items():
            for path in [*directory.rglob("*.md"), directory / "agents/openai.yaml"]:
                with self.subTest(skill=name, file=path.name):
                    self.assertNotRegex(path.read_text(), installer)
                    self.assertNotIn("mattpocock/skills", path.read_text())

    def test_templates_have_one_owner(self) -> None:
        found: dict[str, set[str]] = {}
        for name in sorted(ALL_SKILLS):
            directory = skill_dir(name) / "references"
            found[name] = (
                {path.name for path in directory.glob("*.md")}
                if directory.exists()
                else set()
            )
        self.assertEqual(OWNED_TEMPLATES, found)
        all_names = {item for values in OWNED_TEMPLATES.values() for item in values}
        for owner, templates in OWNED_TEMPLATES.items():
            text = (skill_dir(owner) / "SKILL.md").read_text(encoding="utf-8")
            for template in templates:
                self.assertIn(f"references/{template}", text)
            for foreign in all_names - templates:
                self.assertNotIn(f"references/{foreign}", text)

    def test_feature_hierarchy_is_explicit(self) -> None:
        architecture = (ROOT / "ARCHITECTURE.md").read_text(encoding="utf-8")
        milestone = (skill_dir("milestone-planning") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        planning = (skill_dir("task-planning") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        for phrase in (
            "Shared Milestone",
            "Feature — one stable owner",
            "Task — one assignee",
            "There is no second authoritative copy of a Feature or global Task directory",
        ):
            self.assertIn(phrase, architecture)
        self.assertIn("Default to a frozen Feature batch", milestone)
        self.assertIn("does not contain child Tasks", milestone)
        self.assertIn("never initialize tracking implicitly", milestone)
        for phrase in (
            "Feature dependency DAG",
            "every required Feature as a node",
            "prerequisite to dependent",
            "disconnected nodes make parallel work visible",
            "not a serial execution queue",
            "encode live status in the DAG",
        ):
            self.assertIn(phrase, milestone)
        milestone_template = (
            skill_dir("milestone-planning")
            / "references"
            / "milestone-template.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Mermaid `flowchart LR` DAG", milestone_template)
        self.assertIn("prerequisite --> dependent", milestone_template)
        self.assertIn("Child Tasks remain inside their Feature", planning)
        self.assertIn("Cross-Feature dependencies", planning)
        self.assertIn("do not initialize tracking", planning)
        convention = (
            skill_dir("docs-workflow-bootstrap")
            / "references"
            / "feature-convention.md"
        ).read_text(encoding="utf-8")
        for phrase in (
            "milestones/",
            "features/",
            "globally unique stable ID",
            "Do not duplicate a Feature",
            "keep the directory stable",
            "For standalone delivery without Milestones",
            "Milestones are optional",
        ):
            self.assertIn(phrase, convention)
        bootstrap = (skill_dir("docs-workflow-bootstrap") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("Never introduce Milestones merely to choose a directory layout", bootstrap)

    def test_requirement_feature_completion_lifecycle_is_single_sourced(self) -> None:
        milestone = (skill_dir("milestone-planning") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        completed = (
            skill_dir("milestone-planning")
            / "references"
            / "completed-feature-index.md"
        ).read_text(encoding="utf-8")
        convention = (
            skill_dir("docs-workflow-bootstrap")
            / "references"
            / "feature-convention.md"
        ).read_text(encoding="utf-8")
        architecture = (ROOT / "ARCHITECTURE.md").read_text(encoding="utf-8")
        for phrase in (
            "Remove a wholly selected requirement",
            "rewrite the unselected remainder",
            "keep the Feature directory",
            "ungrouped and newest-first",
            "history, not a second live-status authority",
        ):
            self.assertIn(phrase, milestone)
        self.assertIn("YYYY-MM-DD", completed)
        self.assertIn("completed.md", convention)
        self.assertIn(
            "`requirements.md` → active Feature → `completed.md`",
            architecture,
        )

    def test_owner_resolution_reads_local_identity_before_asking(self) -> None:
        for name in ("milestone-planning", "feature-spec", "task-planning"):
            with self.subTest(skill=name):
                text = (skill_dir(name) / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("`.waypoint/local.yaml`", text)
                self.assertIn("ask the user", text)
                self.assertIn("Git author metadata", text)
        planning = (skill_dir("task-planning") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("too large for one safe fresh context", planning)
        self.assertIn("one owner executes them sequentially", planning)

    def test_target_specific_skills_resolve_owned_work_without_guessing(self) -> None:
        for name in (
            "feature-spec",
            "task-planning",
            "technical-design",
            "implementation-plan",
        ):
            with self.subTest(skill=name):
                text = (skill_dir(name) / "SKILL.md").read_text(encoding="utf-8")
                metadata = read_frontmatter(skill_dir(name) / "SKILL.md")
                self.assertIn("explicitly targeted or unambiguously current", metadata["description"])
                self.assertIn("`.waypoint/local.yaml`", text)
                self.assertIn("exactly one candidate remains", text)
                self.assertIn("current branch", text)
        spec = (skill_dir("feature-spec") / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("Never fall back to another owner's Feature", spec)
        expected = (
            FIXTURES_ROOT / "v2" / "new-window-owned-target.expected.md"
        ).read_text(encoding="utf-8")
        for phrase in (
            "resolve the current actor as `alice`",
            "select `F-alice` only",
            "Never select `F-bob`",
            "zero or multiple active Features",
            "Git history or the current branch",
        ):
            self.assertIn(phrase, expected)

    def test_feature_spec_and_design_are_distinct_and_threshold_driven(self) -> None:
        spec = (skill_dir("feature-spec") / "SKILL.md").read_text(encoding="utf-8")
        design = (skill_dir("technical-design") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        self.assertIn("split across executors must have one durable behavioral contract", spec)
        self.assertIn("Do not include architecture", spec)
        self.assertIn("A small unsplit Feature", spec)
        self.assertIn("missing design file", design)
        self.assertIn("materiality gate", design)
        self.assertIn("return it to `feature-spec`", design)
        for phrase in (
            "primary and foreign keys",
            "migration or compatibility implications",
            "state table or state diagram",
            "sequence diagram",
            "component or container diagram",
            "Mermaid diagrams",
            "diagram is not decoration",
        ):
            self.assertIn(phrase, design)

    def test_task_planning_stops_before_assignment(self) -> None:
        planning = (skill_dir("task-planning") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        template = (
            skill_dir("task-planning") / "references" / "task-plan-template.md"
        ).read_text(encoding="utf-8")
        for phrase in (
            "tracer-bullet",
            "Audit interference",
            "Confirm before publishing",
            "does not assign any Task",
            "Never assign yourself a Task",
            "automatic tool approval",
        ):
            self.assertIn(phrase, planning)
        for phrase in (
            "Task ID",
            "Must not change",
            "Keep live Status, Assignee, Executor, MR",
            "do not create a second behavioral specification",
        ):
            self.assertIn(phrase, template)

    def test_workflow_keeps_advice_read_only_and_routes_authorized_delivery(self) -> None:
        workflow = (skill_dir("waypoint-workflow") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        for phrase in (
            "read-only navigator",
            "Recommend exactly one next skill",
            "authorized executor for implementation, testing and review",
            "Do not invoke the recommendation",
            "Authorized delivery",
            "repair within scope and recheck",
            "check the original goal exit criteria",
            "Stop retries",
            "Respect host invocation and commit permissions",
            "only as the blocked next capability",
            "Do not substitute `local-work-tracker`",
            "`ready` alone is not assignment",
        ):
            self.assertIn(phrase, workflow)
        self.assertNotIn("milestone-workflow", workflow)
        self.assertIn("feature-close", workflow)

    def test_goal_and_discovery_preserve_small_and_zero_feature_paths(self) -> None:
        goal = (skill_dir("goal-planning") / "SKILL.md").read_text()
        discovery = (skill_dir("product-discovery") / "SKILL.md").read_text()
        for phrase in ("zero Features", "one-Feature plan", "Detail only the current",
                       "Exhausting a list does not prove the goal"):
            self.assertIn(phrase, goal)
        for phrase in ("Skip precise fixes", "what would overturn it",
                       "cheapest reversible check", "stopping", "existing authorization"):
            self.assertIn(phrase, discovery)

    def test_feature_gates_cover_evidence_and_contract_gaps(self) -> None:
        spec = (skill_dir("feature-spec") / "SKILL.md").read_text()
        template = (skill_dir("feature-spec") / "references/spec-template.md").read_text()
        closing = (skill_dir("feature-close") / "SKILL.md").read_text()
        self.assertIn("needs no owner", spec)
        self.assertIn("comparable trials", spec)
        self.assertIn("## Acceptance", template)
        self.assertIn("Evidence required", template)
        for phrase in ("**passed**", "**failed**", "**pending**", "counterexample",
                       "without soliciting Git actions", "read-only audit",
                       "After acceptance, compare the original goal",
                       "comparable human observations", "contract gap"):
            self.assertIn(phrase, closing)

    def test_default_installation_matches_in_both_languages(self) -> None:
        for doc in ("README.md", "README_CN.md"):
            content = (ROOT / doc).read_text()
            block = content.split("```bash", 1)[1].split("```", 1)[0]
            self.assertNotIn("mattpocock/skills", block)
            self.assertEqual(re.findall(r"--skill ([a-z-]+)", block),
                             ["goal-planning", "feature-spec", "feature-close"])
            optional = re.findall(r"`npx skills add mattpocock/skills --skill ([a-z-]+)`", content)
            self.assertCountEqual(optional, ["implement", "tdd", "code-review", "handoff",
                                             "research", "grilling", "codebase-design", "to-tickets"])

    def test_feature_closeout_checks_acceptance_before_merge_and_cleanup(self) -> None:
        closing = (skill_dir("feature-close") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        for phrase in (
            "Task, Feature, and optional Milestone Acceptance",
            "every Task Acceptance item to be `[x]`",
            "every Feature Acceptance item to be `[x]`",
            "Milestone entry and every exit criterion",
            "Do not merge until every applicable Task, Feature",
            "stale",
            "explicit confirmation naming the PR or MR and destination or both local branches",
            "separate target-specific confirmation",
            "Never delete or discard unrelated uncommitted files",
            "Do not invoke implementation",
        ):
            self.assertIn(phrase, closing)

    def test_tracking_has_one_authority_and_feature_first_view(self) -> None:
        tracker = (skill_dir("local-work-tracker") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        feature_template = (
            skill_dir("milestone-planning")
            / "references"
            / "feature-handoff-template.md"
        ).read_text(encoding="utf-8")
        script = (
            skill_dir("local-work-tracker")
            / "scripts"
            / "waypoint_tracker.py"
        )
        for phrase in (
            "Never invoke this skill implicitly",
            "one tracker coordinator",
            "expected revision",
            "owner-filtered target discovery",
            "does not create a second Task status store",
            "global Feature dashboard",
            "newest-first completed Feature index",
            "global Feature dashboard grouped by Milestone when present",
            "`.waypoint/tracker/features/` records",
            "replan-feature",
            "`.waypoint/tracker/tasks/` authority",
        ):
            self.assertIn(phrase, tracker)
        self.assertIn("Optional links to Feature-owned Task contracts", feature_template)
        self.assertIn("does not create or update a Task progress region", feature_template)
        self.assertTrue(script.exists())
        self.assertTrue(script.stat().st_mode & 0o111)

    def test_planning_execution_and_merge_are_separate_authorizations(self) -> None:
        architecture = (ROOT / "ARCHITECTURE.md").read_text(encoding="utf-8")
        workflow = (skill_dir("waypoint-workflow") / "SKILL.md").read_text(
            encoding="utf-8"
        )
        for phrase in (
            "confirming discussion or shared understanding",
            "implementing one explicitly assigned Feature or Task",
            "merging one specific MR",
            "automatic tool approval",
        ):
            self.assertIn(phrase, architecture)
        self.assertIn("planning approval", workflow)
        self.assertIn("MR merge", workflow)

    def test_readmes_are_synchronized_on_catalog_and_migration(self) -> None:
        english = (ROOT / "README.md").read_text(encoding="utf-8")
        chinese = (ROOT / "README_CN.md").read_text(encoding="utf-8")
        for name in sorted(ALL_SKILLS):
            self.assertIn(name, english)
            self.assertIn(name, chinese)
        for removed in (
            "roadmap-planning",
            "task-spec",
            "task-state",
            "task-execution-simple",
            "milestone-workflow",
        ):
            self.assertIn(removed, english)
            self.assertIn(removed, chinese)
        removal = "npx skills@latest remove roadmap-planning task-spec task-state task-execution-simple milestone-workflow --agent '*'"
        self.assertIn(removal, english)
        self.assertIn(removal, chinese)
        self.assertIn("with no installable skills", english)
        self.assertIn("不再包含可安装 skill", chinese)
        self.assertIn("mattpocock/skills", english)
        self.assertIn("mattpocock/skills", chinese)
        self.assertIn("milestones/<milestone>/", english)
        self.assertIn("milestones/<milestone>/", chinese)
        self.assertIn("docs/work/features/<feature>/", english)
        self.assertIn("docs/work/features/<feature>/", chinese)

    def test_release_metadata_is_valid(self) -> None:
        fragments = [
            path
            for path in (ROOT / ".changeset").glob("*.md")
            if path.name != "README.md"
        ]
        texts = [path.read_text(encoding="utf-8") for path in fragments]
        for text in texts:
            self.assertRegex(
                text, r'\A---\n"waypoint-skills": (patch|minor|major)\n---\n\n\S'
            )
        package = json.loads((ROOT / "package.json").read_text(encoding="utf-8"))
        self.assertEqual("waypoint-skills", package["name"])
        self.assertRegex(package["version"], r"^\d+\.\d+\.\d+$")
        changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertIn(f'## {package["version"]}', changelog)

    def test_fixture_pairs_remain_complete(self) -> None:
        prompts = {
            path.relative_to(FIXTURES_ROOT).with_suffix("").with_suffix("")
            for path in FIXTURES_ROOT.rglob("*.prompt.md")
        }
        expected = {
            path.relative_to(FIXTURES_ROOT).with_suffix("").with_suffix("")
            for path in FIXTURES_ROOT.rglob("*.expected.md")
        }
        self.assertEqual(prompts, expected)

    def test_v2_forward_scenarios_preserve_planning_boundaries(self) -> None:
        unresolved = (
            FIXTURES_ROOT / "v2" / "unresolved-shared-contract.expected.md"
        ).read_text(encoding="utf-8")
        unassigned = (
            FIXTURES_ROOT / "v2" / "ready-but-unassigned.expected.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Stop before Task decomposition and implementation", unresolved)
        self.assertIn("to `technical-design`", unresolved.lower())
        self.assertIn("only as the blocked next capability", unassigned)
        self.assertIn("Do not recommend `local-work-tracker`", unassigned)
        self.assertIn("automatic tool approval", unassigned)


if __name__ == "__main__":
    unittest.main()
