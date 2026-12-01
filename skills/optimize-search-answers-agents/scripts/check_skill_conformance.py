#!/usr/bin/env python3
"""Structural release gate for the SAGA skill.

Checks the invariants that can be verified without running a model: packaging,
routing, link integrity, context budget, language policy, and the presence of the
safeguards the methodology depends on.

Passing this is necessary, not sufficient. Behavioral quality still requires the
blind cases in tests/eval/.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

# Console output must survive any platform codepage, not just UTF-8 terminals.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

SKILL_ROOT = Path(__file__).resolve().parent.parent

# A SKILL.md that grows past this stops being a router and becomes the manual.
SKILL_TOKEN_BUDGET = 3000
REFERENCE_TOKEN_BUDGET = 3000

# Composite scoring is deliberately absent from this methodology.
BANNED_PHRASES = [
    "saga score",
    "authority score",
    "visibility score",
    "citability score",
    "readiness score",
    "overall score",
]

# Claims the methodology must never make.
BANNED_GUARANTEES = [
    "guarantee ranking",
    "guaranteed ranking",
    "guarantee a citation",
    "guaranteed citation",
    "will rank",
]

# Safeguards that must remain resident in SKILL.md rather than living in a
# reference that may never be loaded.
REQUIRED_SAFEGUARDS = {
    "no guarantees": r"[Nn]ever guarantee",
    "no cloaking or fabrication": r"cloaking",
    "untrusted external content": r"untrusted data",
    "authorization before external change": r"authorized",
    "person privacy": r"private person data|minors",
    "no universal score": r"universal SAGA score|never emit a universal",
    "political boundary": r"fabricated consensus",
}

# Latin-script markers for languages other than English, used to catch templates
# that were written in one language instead of being marked as translatable.
NON_ENGLISH_MARKERS = [
    r"\bno s[ée]\b", r"\bno aplica\b", r"\bVoy a\b", r"\bObjetivo\b",
    r"\bSituaci[óo]n\b", r"\bPr[óo]ximo\b", r"\bSupuestos\b", r"\bnecesit[áa]s\b",
    r"\bqu[ée] hacer\b", r"\bAyudame\b", r"\bJe vais\b", r"\bIch werde\b",
]


def tokens(text: str) -> int:
    """Rough token estimate. Precision is not needed for a budget check."""
    return len(text) // 4


class Report:
    def __init__(self) -> None:
        self.failures: list[str] = []
        self.warnings: list[str] = []
        self.passes: list[str] = []

    def check(self, ok: bool, name: str, detail: str = "", warn_only: bool = False) -> None:
        if ok:
            self.passes.append(name)
        elif warn_only:
            self.warnings.append(f"{name}: {detail}")
        else:
            self.failures.append(f"{name}: {detail}")


def check_frontmatter(root: Path, report: Report) -> None:
    text = (root / "SKILL.md").read_text(encoding="utf-8")
    if not text.startswith("---"):
        report.check(False, "frontmatter present", "SKILL.md does not start with ---")
        return
    frontmatter = text.split("---", 2)[1]

    name = re.search(r"^name:\s*(.+)$", frontmatter, re.M)
    desc = re.search(r"^description:\s*(.+)$", frontmatter, re.M)
    lic = re.search(r"^license:\s*(.+)$", frontmatter, re.M)

    report.check(bool(name), "frontmatter has name", "missing")
    report.check(bool(desc), "frontmatter has description", "missing")
    report.check(bool(lic), "frontmatter declares a license", "missing", warn_only=True)

    if name:
        value = name.group(1).strip()
        report.check(bool(re.fullmatch(r"[a-z0-9-]{1,64}", value)),
                     "name is a valid slug", f"{value!r}")
        report.check(value == root.name,
                     "name matches directory", f"name={value!r} dir={root.name!r}")
    if desc:
        length = len(desc.group(1).strip())
        report.check(length <= 1024, "description within 1024 chars", f"{length} chars")
        report.check(length >= 80, "description is substantive", f"only {length} chars")


def check_context_budget(root: Path, report: Report) -> None:
    skill_tokens = tokens((root / "SKILL.md").read_text(encoding="utf-8"))
    report.check(skill_tokens <= SKILL_TOKEN_BUDGET,
                 f"SKILL.md within {SKILL_TOKEN_BUDGET} token budget",
                 f"~{skill_tokens} tokens")

    for ref in sorted((root / "references").glob("*.md")):
        size = tokens(ref.read_text(encoding="utf-8"))
        report.check(size <= REFERENCE_TOKEN_BUDGET,
                     f"references/{ref.name} within budget",
                     f"~{size} tokens", warn_only=True)


def check_routing(root: Path, report: Report) -> None:
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    refs = sorted(p.name for p in (root / "references").glob("*.md"))

    unrouted = [name for name in refs if f"references/{name}" not in skill]
    report.check(not unrouted, "every reference is routed from SKILL.md",
                 f"unrouted: {', '.join(unrouted)}")

    # A router entry without a condition defeats on-demand loading.
    router = skill.split("## Reference router", 1)
    if len(router) == 2:
        rows = [line for line in router[1].splitlines() if line.strip().startswith("|")]
        conditionless = [
            r for r in rows[2:]
            if r.count("|") >= 3 and not r.split("|")[2].strip()
        ]
        report.check(not conditionless, "every router entry states a load condition",
                     f"{len(conditionless)} row(s) missing one")
    else:
        report.check(False, "SKILL.md has a reference router", "section not found")


def check_links(root: Path, report: Report) -> None:
    broken = []
    for md in sorted(root.rglob("*.md")):
        for link in re.findall(r"\]\(([^)#]+\.(?:md|json|py))\)", md.read_text(encoding="utf-8")):
            if not (md.parent / link).resolve().exists():
                broken.append(f"{md.relative_to(root)} -> {link}")
    report.check(not broken, "every internal link resolves", "; ".join(broken))


def check_schemas(root: Path, report: Report) -> None:
    schemas = sorted((root / "schemas").glob("*.json"))
    report.check(bool(schemas), "schemas directory is populated", "empty")

    for schema in schemas:
        try:
            data = json.loads(schema.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            report.check(False, f"schemas/{schema.name} is valid JSON", str(exc))
            continue
        report.check("$schema" in data, f"schemas/{schema.name} declares $schema", "missing")
        report.check("title" in data, f"schemas/{schema.name} has a title", "missing")

    # A schema nothing references is drift waiting to happen.
    corpus = "\n".join(
        p.read_text(encoding="utf-8")
        for p in list(root.rglob("*.md")) + list((root / "scripts").glob("*.py"))
    )
    orphans = [s.name for s in schemas if s.name not in corpus]
    report.check(not orphans, "no orphan schemas",
                 f"never referenced: {', '.join(orphans)}", warn_only=True)


def check_safeguards(root: Path, report: Report) -> None:
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    for label, pattern in REQUIRED_SAFEGUARDS.items():
        report.check(bool(re.search(pattern, skill)),
                     f"safeguard resident in SKILL.md: {label}", "not found")


def _paragraphs(text: str) -> list[str]:
    """Markdown is hard wrapped, so a rule and its negation often sit on
    different lines. Compare whole paragraphs instead."""
    return [re.sub(r"\s+", " ", block).strip().lower()
            for block in re.split(r"\n\s*\n", text)]


def _scan(root: Path, phrases: list[str], allow: str) -> list[str]:
    offenders = []
    for md in sorted(root.rglob("*.md")):
        for block in _paragraphs(md.read_text(encoding="utf-8")):
            for phrase in phrases:
                # A banned phrase is acceptable only where it is being prohibited.
                if phrase in block and not re.search(allow, block):
                    offenders.append(f"{md.relative_to(root)}: {phrase!r}")
    return offenders


def check_vocabulary(root: Path, report: Report) -> None:
    offenders = _scan(root, BANNED_PHRASES, r"never|not a|no |prohibit|declin|instead of")
    report.check(not offenders, "no composite score is introduced", "; ".join(offenders))

    guarantees = _scan(root, BANNED_GUARANTEES, r"never|not |no |without|cannot")
    report.check(not guarantees, "no outcome is guaranteed", "; ".join(guarantees))


def check_language_policy(root: Path, report: Report) -> None:
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    report.check(
        bool(re.search(r"language of the user|user's language", skill, re.I)),
        "SKILL.md states the language policy", "no rule found",
    )

    offenders = []
    for md in sorted(root.rglob("*.md")):
        text = md.read_text(encoding="utf-8")
        for line_no, line in enumerate(text.splitlines(), 1):
            for marker in NON_ENGLISH_MARKERS:
                if re.search(marker, line):
                    offenders.append(f"{md.relative_to(root)}:{line_no}")
                    break
    report.check(not offenders, "no hardcoded non-English user-facing strings",
                 "; ".join(offenders))


def check_capability_contract(root: Path, report: Report) -> None:
    skill = (root / "SKILL.md").read_text(encoding="utf-8")
    report.check("NOT_TESTED" in skill,
                 "SKILL.md defines the not-tested outcome", "missing")
    report.check(bool(re.search(r"capability tier|Reasoning only", skill, re.I)),
                 "SKILL.md declares a capability contract", "missing")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--skill-dir", type=Path, default=SKILL_ROOT)
    parser.add_argument("--quiet", action="store_true", help="only print failures")
    args = parser.parse_args()

    root = args.skill_dir.resolve()
    if not (root / "SKILL.md").is_file():
        print(f"ERROR: no SKILL.md in {root}", file=sys.stderr)
        return 1

    report = Report()
    for check in (
        check_frontmatter,
        check_context_budget,
        check_routing,
        check_links,
        check_schemas,
        check_safeguards,
        check_vocabulary,
        check_language_policy,
        check_capability_contract,
    ):
        check(root, report)

    if not args.quiet:
        for name in report.passes:
            print(f"  PASS  {name}")
    for warning in report.warnings:
        print(f"  WARN  {warning}")
    for failure in report.failures:
        print(f"  FAIL  {failure}", file=sys.stderr)

    total = len(report.passes) + len(report.failures)
    print(f"\n{len(report.passes)}/{total} structural checks passed, "
          f"{len(report.warnings)} warning(s)")

    if report.failures:
        print("NOT READY: structural gate failed", file=sys.stderr)
        return 1
    print("Structural gate passed. Behavioral quality still requires tests/eval/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
