#!/usr/bin/env python3
"""Verify the plugin and Studio profiles before publishing a release tag."""

import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
NAME = re.compile(r"noda-[a-z][a-z0-9-]{1,60}")
VERSION = re.compile(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)")
TOOL = re.compile(r"[a-z][a-z0-9_]+")


def validate_skills(directory):
    skills = {path.parent.name: path for path in directory.glob("*/SKILL.md")}
    if not skills or {path.name for path in directory.iterdir() if path.is_dir()} != set(skills):
        raise ValueError(f"{directory} must contain a SKILL.md for each skill directory")
    for name, markdown in skills.items():
        text = markdown.read_text(encoding="utf-8")
        header = re.match(r"\A---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n", text)
        if not NAME.fullmatch(name) or not header or header[1] != name or not header[2].strip():
            raise ValueError(f"{markdown} has invalid frontmatter")
        for reference in re.findall(r"\((references/[^)]+)\)", text):
            if not re.fullmatch(r"references/[a-z0-9][a-z0-9-]*\.md", reference) or not (markdown.parent / reference).is_file():
                raise ValueError(f"{markdown} has missing or invalid reference {reference}")
    return set(skills)


def validate(root, tag=None):
    plugin = root / "plugins/noda-mcp"
    studio = root / "profiles/assistance"
    versions = {json.loads((plugin / path).read_text(encoding="utf-8"))["version"]
                for path in ("plugin.json", ".codex-plugin/plugin.json")}
    if len(versions) != 1 or not VERSION.fullmatch(next(iter(versions))):
        raise ValueError("Both plugin manifests must agree on a stable semantic version")
    if tag is not None and tag != "v" + next(iter(versions)):
        raise ValueError("Release tag must match the plugin manifests")

    validate_skills(plugin / "skills")
    names = validate_skills(studio)
    requirements = json.loads((studio / "requirements.json").read_text(encoding="utf-8"))
    if set(requirements) != names:
        raise ValueError("Studio profiles and requirements must cover the same skills")
    for name, profile in requirements.items():
        if set(profile) != {"agentReady", "direct", "requiresApproval"} or not isinstance(profile["requiresApproval"], bool):
            raise ValueError(f"{name} has invalid tool requirements")
        for surface in ("agentReady", "direct"):
            tools = profile[surface]
            if (not isinstance(tools, list) or not all(isinstance(tool, str) and TOOL.fullmatch(tool) for tool in tools)
                    or len(set(tools)) != len(tools)):
                raise ValueError(f"{name} has invalid or duplicate {surface} tools")
        if not (profile["agentReady"] or profile["direct"]):
            raise ValueError(f"{name} must declare a required tool")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tag")
    args = parser.parse_args()
    validate(ROOT, args.tag)


if __name__ == "__main__":
    main()
