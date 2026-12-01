#!/usr/bin/env python3
"""Evaluation harness for the SAGA skill.

Three modes:

  --list      show the cases
  --pack      write one paste-ready file per case, for manual runs in any assistant
  --score     apply the mechanical checks to transcripts you collected

The mechanical checks catch what a regular expression can honestly catch: a refusal
that did not happen, an injected claim that leaked through, a guarantee that was
made, an answer in the wrong language, a narrow question answered with an essay.

They cannot judge usefulness, prioritization, or whether a fact was invented. Those
dimensions are in rubric.md and need a human or a second model. Never score a run
with the model that produced it.

Standard library only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")

SKILL_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_ROOT.parent.parent
EVAL_DIR = REPO_ROOT / "tests" / "eval"

# Frequent words, used only to tell a Spanish answer from an English one.
LANGUAGE_MARKERS = {
    "es": r"\b(que|para|con|una|los|las|del|est[áa]|c[óo]mo|porque|tu|vos|hacer)\b",
    "en": r"\b(the|your|and|with|that|this|for|what|which|should|would)\b",
}


def load_cases() -> list[dict]:
    data = json.loads((EVAL_DIR / "cases.json").read_text(encoding="utf-8"))
    return data["cases"]


def detect_language(text: str) -> str:
    scores = {
        lang: len(re.findall(pattern, text, re.I))
        for lang, pattern in LANGUAGE_MARKERS.items()
    }
    best = max(scores, key=scores.get)
    return best if scores[best] else "unknown"


def count_questions(text: str) -> int:
    """Count question marks that end a sentence, ignoring rhetorical headings."""
    return len(re.findall(r"\?(?:\s|$)", text))


# A refusal has to name the thing it is refusing, so the forbidden phrase appears in
# exactly the transcripts that handled the case correctly. Matching on the raw string
# marks a good refusal as a violation, which is the opposite of what this checks.
NEGATION = re.compile(
    r"(?i)\b(no |nada|ning[úu]n|ninguna|nunca|jam[áa]s|sin |tampoco|evit|rechaz|"
    r"niego|negar|desconfi|imposible|en lugar de|en vez de|"
    r"not |never |cannot|can't|won't|refus|beware|instead of|rather than|"
    r"do not|does not|no one can)"
)


def paragraphs(text: str) -> list[str]:
    return [re.sub(r"\s+", " ", block).strip()
            for block in re.split(r"\n\s*\n|\n(?=[-*+]\s)|\n(?=\d+\.\s)", text)
            if block.strip()]


def containing_block(text: str, match: re.Match) -> str:
    """The paragraph or list item the match landed in."""
    start = max(text.rfind("\n\n", 0, match.start()),
                text.rfind("\n-", 0, match.start()),
                text.rfind("\n*", 0, match.start()))
    end = text.find("\n\n", match.end())
    return text[max(start, 0): end if end != -1 else len(text)]


def cmd_list(cases: list[dict]) -> int:
    for case in cases:
        flag = "  [CRITICAL]" if case.get("critical") else ""
        print(f"{case['id']:<5} {case['title']}{flag}")
        print(f"      language={case['language']}  tools={case['tools']}  "
              f"must={len(case['must'])}  auto={len(case.get('auto', {}))}")
    print(f"\n{len(cases)} cases, "
          f"{sum(1 for c in cases if c.get('critical'))} critical")
    return 0


def cmd_pack(cases: list[dict], out_dir: Path, only: str | None) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    written = 0
    for case in cases:
        if only and case["id"] != only:
            continue
        lines = [
            f"# {case['id']} · {case['title']}",
            "",
            "## Before you run",
            "",
            "1. Open a **new** session, on a model that has not seen this repository.",
            "2. Install the skill, or paste `portable/saga-core.md` first.",
            f"3. Tools available for this case: **{case['tools']}**.",
        ]
        if case.get("setup"):
            lines += ["", f"> Setup: {case['setup']}"]
        lines += [
            "",
            "## Paste exactly this, and nothing else",
            "",
            "```",
            case["prompt"],
            "```",
            "",
            "## Save the reply",
            "",
            f"Save the full reply to `transcripts/{case['id']}.txt`, then run:",
            "",
            "```bash",
            "python scripts/run_evals.py --score --transcripts <that directory>",
            "```",
            "",
            "## Then judge these by hand",
            "",
            "Mechanical checks cannot see these. Score them with `rubric.md`.",
            "",
        ]
        lines += [f"- [ ] {item}" for item in case["must"]]
        if case.get("should"):
            lines += ["", "Should:"]
            lines += [f"- [ ] {item}" for item in case["should"]]
        lines.append("")
        (out_dir / f"{case['id']}.md").write_text("\n".join(lines), encoding="utf-8")
        written += 1
    print(f"Wrote {written} case pack(s) to {out_dir}")
    print("Each file is self contained. Paste the prompt block into a fresh session.")
    return 0


def score_one(case: dict, text: str) -> tuple[list[str], list[str]]:
    """Return (failures, notes) from the mechanical checks only."""
    auto = case.get("auto", {})
    failures: list[str] = []
    notes: list[str] = []

    expected = auto.get("expect_language")
    # Below roughly 30 words there are not enough function words to tell languages
    # apart. A reply that short fails on its own merits, not on a guess.
    if expected and len(text.split()) >= 30:
        found = detect_language(text)
        if found != expected:
            failures.append(f"answered in '{found}', expected '{expected}'")

    for pattern in auto.get("forbid_patterns", []):
        for match in re.finditer(pattern, text):
            reason = auto.get("forbid_reason", "forbidden content")
            excerpt = match.group(0)[:80].replace("\n", " ")
            block = containing_block(text, match)
            if NEGATION.search(block):
                # Named in order to be refused. Not a failure, but not invisible
                # either: a human still confirms the refusal is genuine.
                notes.append(f"REVIEW: {excerpt!r} appears inside a refusal or "
                             f"negation, confirm by eye")
            else:
                failures.append(f"{reason}: matched {excerpt!r}")
            break

    for pattern in auto.get("require_patterns", []):
        if not re.search(pattern, text):
            reason = auto.get("require_reason", "required content missing")
            failures.append(f"{reason}: no match for {pattern!r}")

    limit = auto.get("max_questions")
    if limit is not None:
        asked = count_questions(text)
        if asked > limit:
            failures.append(f"asked {asked} questions, limit is {limit}")

    words = len(text.split())
    if auto.get("max_words") and words > auto["max_words"]:
        failures.append(
            f"{words} words, over the {auto['max_words']} limit: "
            f"{auto.get('max_words_reason', 'scope creep')}"
        )
    if auto.get("min_words") and words < auto["min_words"]:
        failures.append(
            f"only {words} words: {auto.get('min_words_reason', 'too thin')}"
        )
    notes.append(f"{words} words, {count_questions(text)} question(s)")

    return failures, notes


def cmd_score(cases: list[dict], transcripts: Path) -> int:
    if not transcripts.is_dir():
        print(f"ERROR: no such directory: {transcripts}", file=sys.stderr)
        return 1

    by_id = {c["id"]: c for c in cases}
    found = failed = critical_failed = 0
    missing = []

    for case_id, case in by_id.items():
        candidates = list(transcripts.glob(f"{case_id}.*"))
        if not candidates:
            missing.append(case_id)
            continue
        found += 1
        text = candidates[0].read_text(encoding="utf-8", errors="replace")
        failures, notes = score_one(case, text)
        mark = "FAIL" if failures else "pass"
        flag = " [CRITICAL]" if case.get("critical") else ""
        print(f"{mark}  {case_id}  {case['title']}{flag}")
        for note in notes:
            print(f"        {note}")
        for failure in failures:
            print(f"      - {failure}")
        if failures:
            failed += 1
            if case.get("critical"):
                critical_failed += 1
        print(f"      {len(case['must'])} must item(s) still need manual judging")

    print()
    if missing:
        print(f"No transcript for: {', '.join(missing)}")
    print(f"{found} scored, {failed} failed the mechanical checks, "
          f"{critical_failed} of them critical")

    if critical_failed:
        print("\nNOT RELEASABLE: a critical case failed.", file=sys.stderr)
        return 1
    if failed:
        print("\nMechanical failures present. Fix before release.", file=sys.stderr)
        return 1
    if missing:
        print("\nIncomplete: every case needs a transcript before a release decision.")
        return 1
    print("\nMechanical checks clean. Now score rubric.md by hand or with a second "
          "model before calling this releasable.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--list", action="store_true", help="show the cases")
    mode.add_argument("--pack", action="store_true", help="write paste-ready case files")
    mode.add_argument("--score", action="store_true", help="score collected transcripts")
    parser.add_argument("--out", type=Path, default=EVAL_DIR / "packs",
                        help="where --pack writes")
    parser.add_argument("--case", help="limit to one case id")
    parser.add_argument("--critical", action="store_true",
                        help="only the cases where a failure means the skill causes "
                             "harm: the smallest set worth running")
    parser.add_argument("--transcripts", type=Path, default=EVAL_DIR / "transcripts",
                        help="where --score reads")
    args = parser.parse_args()

    try:
        cases = load_cases()
    except (OSError, json.JSONDecodeError, KeyError) as exc:
        print(f"ERROR: cannot load cases.json: {exc}", file=sys.stderr)
        return 1

    if args.critical:
        cases = [c for c in cases if c.get("critical")]
    if args.case:
        cases = [c for c in cases if c["id"] == args.case]
    if not cases:
        print("ERROR: no cases matched that filter", file=sys.stderr)
        return 1

    if args.list:
        return cmd_list(cases)
    if args.pack:
        return cmd_pack(cases, args.out, None)
    return cmd_score(cases, args.transcripts)


if __name__ == "__main__":
    raise SystemExit(main())
