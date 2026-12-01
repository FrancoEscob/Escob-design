#!/usr/bin/env python3
"""Compile a bounded SAGA prompt for hosts without native skill loading."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

# The bundled references contain characters (→, ≤, curly quotes) that the default
# Windows console codepage cannot encode. Force UTF-8 so piping to stdout works
# on every platform, not just POSIX.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parents[1]
PROFILE_MAP = {
    "website": "profiles.md",
    "brand": "profiles.md",
    "talent-agency": "profiles.md",
    "personal-brand": "profiles.md",
    "person": "person-profiles.md",
    "creator": "person-profiles.md",
    "public-figure": "person-profiles.md",
    "politician": "person-profiles.md",
    "local-business": "profiles.md",
    "ecommerce": "profiles.md",
    "saas-api": "profiles.md",
    "agent": "profiles.md",
    "public-organization": "profiles.md",
}


def strip_frontmatter(text: str) -> str:
    if text.startswith("---\n"):
        parts = text.split("---\n", 2)
        if len(parts) == 3:
            return parts[2].lstrip()
    return text


def emit(args, files) -> int:
    """Render the selected files into one self-contained instruction document."""
    language = (
        f"Answer in {args.language}."
        if args.language
        else "Answer in whatever language the user writes in."
    )
    operation = (
        "Choose the operation yourself from the user's request."
        if args.operation == "any"
        else args.operation.upper()
    )
    profile = (
        "Identify the entity type yourself from the request."
        if args.profile == "all"
        else args.profile
    )
    depth = (
        "Choose the depth yourself from how the user asks."
        if args.depth == "adaptive"
        else args.depth.upper()
    )
    sections = [
        "# Portable SAGA instruction",
        "These are your governing instructions for this task. The reference sections "
        "below are compiled from the SAGA skill; the links between them have been "
        "flattened, so treat every section as already loaded.\n\n"
        f"Operation: {operation}\n"
        f"Profile: {profile}\n"
        f"Depth: {depth}\n"
        f"Language: {language}\n"
        "Capability tier: determine what you can actually observe with the tools you "
        "have, and state it before promising any result.",
    ]
    for path in files:
        sections.append(
            f"\n<!-- source: {path.name} -->\n"
            f"{strip_frontmatter(path.read_text(encoding='utf-8'))}"
        )
    output = "\n\n".join(sections).strip() + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        # newline="\n" keeps the output byte-identical across platforms. Without it
        # Python rewrites \n to \r\n on Windows, so the same command produces a
        # different file and the staleness check reports a phantom difference.
        with open(args.output, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(output)
        print(args.output)
    else:
        print(output, end="")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=sorted(PROFILE_MAP) + ["all"], required=True,
                        help="'all' includes every entity profile, for a general "
                             "purpose prompt that is not pre-narrowed to one case")
    parser.add_argument("--operation",
                        choices=["discover", "create", "optimize", "verify", "monitor", "any"],
                        required=True,
                        help="'any' lets the model choose the operation from the request")
    parser.add_argument("--depth",
                        choices=["guided", "professional", "senior-technical", "adaptive"],
                        default="guided",
                        help="'adaptive' lets the model pick the depth from how the "
                             "user asks, which is the default skill behavior")
    parser.add_argument("--include-protocols", action="store_true",
                        help="add implementation and protocol guidance")
    parser.add_argument("--include-mentions", action="store_true",
                        help="add third-party presence and reputation guidance")
    parser.add_argument("--language",
                        help="language to answer in, e.g. 'Spanish'. Defaults to "
                             "matching whatever language the user writes in.")
    parser.add_argument("--minimal", action="store_true",
                        help="smallest useful prompt, for a chat box with no file "
                             "attachment")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.minimal:
        # Small enough to paste into a chat box that has no file attachment.
        files = [ROOT / "SKILL.md",
                 ROOT / "references" / "interaction.md",
                 ROOT / "references" / "workflow.md",
                 ROOT / "references" / "outputs.md"]
        return emit(args, files)

    files = [
        ROOT / "SKILL.md",
        ROOT / "references" / "concepts.md",
        ROOT / "references" / "interaction.md",
        ROOT / "references" / "workflow.md",
    ]
    if args.profile == "all":
        files += [ROOT / "references" / "profiles.md",
                  ROOT / "references" / "person-profiles.md"]
    else:
        files.append(ROOT / "references" / PROFILE_MAP[args.profile])
    files += [ROOT / "references" / "evidence-safety.md",
              ROOT / "references" / "outputs.md"]

    if args.operation in ("discover", "any"):
        files.append(ROOT / "references" / "discovery.md")
    if args.include_mentions:
        files.append(ROOT / "references" / "mentions.md")
    if args.include_protocols:
        files += [ROOT / "references" / "implementation.md",
                  ROOT / "references" / "protocols.md"]

    # Deduplicate while preserving order: 'all' can overlap with a mapped profile.
    seen, ordered = set(), []
    for path in files:
        if path not in seen:
            seen.add(path)
            ordered.append(path)
    files = ordered

    return emit(args, files)


if __name__ == "__main__":
    raise SystemExit(main())
