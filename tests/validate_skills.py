#!/usr/bin/env python3
"""Cross-platform structural validation for the bundled MiniMax H3 skills."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_ROOT = REPO_ROOT / "skills"
EXPECTED_SKILLS = (
    "h3max-creative-director",
    "h3max-multishot-planner",
    "h3max-text-video-prompt",
    "h3max-reference-video-prompt",
    "h3max-keyframe-video-prompt",
    "h3max-prompt-reviewer",
)
LEGACY_SKILL_PATTERN = re.compile(
    r"minimax-h3-(?:creative-director|multishot-planner|"
    r"text-video-prompt|reference-video-prompt|"
    r"keyframe-video-prompt|prompt-reviewer)"
)
TEXT_EXTENSIONS = {".json", ".md", ".ps1", ".py", ".sh", ".yaml", ".yml"}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def read_utf8(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def load_json(path: Path) -> object:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def validate_structure() -> None:
    print("Validating skill structure...")
    actual_skills = sorted(
        path.name
        for path in SKILLS_ROOT.iterdir()
        if path.is_dir() and not path.name.startswith(".")
    )
    require(
        actual_skills == sorted(EXPECTED_SKILLS),
        f"Expected {len(EXPECTED_SKILLS)} bundled skills, found {len(actual_skills)}: {actual_skills}",
    )

    for skill_name in EXPECTED_SKILLS:
        skill_root = SKILLS_ROOT / skill_name
        skill_file = skill_root / "SKILL.md"
        agent_file = skill_root / "agents" / "openai.yaml"
        references_root = skill_root / "references"

        require(skill_file.is_file(), f"Missing {skill_name}/SKILL.md.")
        require(agent_file.is_file(), f"Missing {skill_name}/agents/openai.yaml.")
        require(references_root.is_dir(), f"Missing {skill_name}/references.")
        require(
            any(path.is_file() and not path.name.startswith(".") for path in references_root.iterdir()),
            f"No reference file found for {skill_name}.",
        )

        content = read_utf8(skill_file)
        agent_content = read_utf8(agent_file)
        require(content.startswith("---\n") or content.startswith("---\r\n"), f"{skill_name} has invalid YAML frontmatter start.")
        name_match = re.search(r"^name:\s*(.+?)\s*$", content, flags=re.MULTILINE)
        require(name_match is not None, f"{skill_name} is missing a frontmatter name.")
        declared_name = name_match.group(1).strip().strip('"\'')
        require(declared_name == skill_name, f"{skill_name} frontmatter name does not match its directory.")
        require(re.search(r"^description:\s*.+$", content, flags=re.MULTILINE) is not None, f"{skill_name} is missing a frontmatter description.")
        require(re.search(r"at least five", content, flags=re.IGNORECASE) is not None, f"{skill_name} does not enforce at least five non-binary options.")
        require(len(content.splitlines()) < 500, f"{skill_name}/SKILL.md must stay under 500 lines.")
        require("In Codex" in content, f"{skill_name} is missing Codex question-transport guidance.")
        require(f"${skill_name}" in agent_content, f"{skill_name}/agents/openai.yaml must invoke ${skill_name}.")


def validate_no_legacy_skill_ids() -> None:
    print("Checking for legacy skill identifiers...")
    for path in REPO_ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts or path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        content = read_utf8(path)
        match = LEGACY_SKILL_PATTERN.search(content)
        if match is not None:
            raise AssertionError(f"Legacy skill identifier {match.group(0)!r} found in {path}.")


def validate_workflow_guards() -> None:
    print("Validating cross-skill workflow guards...")
    director = read_utf8(SKILLS_ROOT / "h3max-creative-director" / "SKILL.md")
    planner = read_utf8(SKILLS_ROOT / "h3max-multishot-planner" / "SKILL.md")

    for skill_name in EXPECTED_SKILLS:
        if skill_name != "h3max-creative-director":
            require(skill_name in director, f"Director does not reference downstream skill {skill_name}.")

    require("the next interactive action must establish shot count" in director, "Director does not force shot-count questioning after planner load.")
    require("Hard blocker: while multishot is selected" in director, "Director is missing the multishot final-specialist blocker.")
    require("Loading this Skill is not execution" in planner, "Planner does not distinguish loading from execution.")
    require("six-question per-shot batch" in planner, "Planner is missing the six-question per-shot contract.")
    require("current_shot" in planner, "Planner is missing sequential shot state.")
    require("multishot_plan_status: confirmed" in planner, "Planner is missing its confirmed handoff status.")


def validate_question_policy() -> None:
    print("Checking for obsolete question limits...")
    obsolete_patterns = (
        "Ask 1-3",
        "ask 1-3",
        "2-3 high-impact",
        "2–3 high-impact",
        "1-3 questions",
        "1–3 questions",
    )
    for path in SKILLS_ROOT.rglob("*.md"):
        content = read_utf8(path)
        for pattern in obsolete_patterns:
            require(pattern not in content, f"Obsolete question-limit rule {pattern!r} found in {path}.")

    print("Validating JSON test fixtures...")
    routing_cases = load_json(REPO_ROOT / "tests" / "routing-cases.json")
    question_cases = load_json(REPO_ROOT / "tests" / "question-policy-cases.json")
    require(isinstance(routing_cases, list) and len(routing_cases) >= 6, "Routing fixture must contain at least six cases.")
    require(isinstance(question_cases, list) and len(question_cases) >= 3, "Question-policy fixture must contain at least three cases.")

    for case in question_cases:
        require(isinstance(case, dict), "Every question-policy fixture must be an object.")
        options = case.get("options")
        require(isinstance(options, list), f"Question fixture {case.get('id')!r} must contain an options list.")
        if case.get("binary"):
            require(len(options) == 2, f"Binary fixture {case.get('id')!r} must contain exactly two options.")
        else:
            require(len(options) >= 5, f"Non-binary fixture {case.get('id')!r} must contain at least five options.")


def main() -> int:
    try:
        validate_structure()
        validate_no_legacy_skill_ids()
        validate_workflow_guards()
        validate_question_policy()
    except (AssertionError, OSError, UnicodeError, json.JSONDecodeError) as error:
        print(f"Validation failed: {error}", file=sys.stderr)
        return 1

    print(f"Validation passed for {len(EXPECTED_SKILLS)} bundled skills.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
