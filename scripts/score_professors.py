#!/usr/bin/env python3
"""
Score and rank professor candidates collected by the Professor Search Skill.

Usage:
    python scripts/score_professors.py candidates.csv --out report.md --ranked-csv ranked.csv
"""

from __future__ import annotations

import argparse
import csv
import html
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

REQUIRED_COLUMNS = [
    "name",
    "institution",
    "department",
    "homepage",
    "topical_fit",
    "method_fit",
    "recent_activity",
    "advisor_collaboration_fit",
    "evidence_strength",
    "strategic_value",
]

WEIGHTS = {
    "topical_fit": 30,
    "method_fit": 20,
    "recent_activity": 15,
    "advisor_collaboration_fit": 15,
    "evidence_strength": 10,
    "strategic_value": 10,
}

OPTIONAL_COLUMNS = [
    "title",
    "email",
    "research_topics",
    "recent_work",
    "fit_type",
    "outreach_hook",
    "concerns",
    "sources",
    "notes",
]


@dataclass
class Candidate:
    raw: Dict[str, str]
    score: float


def parse_score(value: str, column: str, row_num: int) -> float:
    try:
        score = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"Row {row_num}: column '{column}' must be a number from 0 to 10; got {value!r}")
    if score < 0 or score > 10:
        raise ValueError(f"Row {row_num}: column '{column}' must be between 0 and 10; got {score}")
    return score


def compute_weighted_score(row: Dict[str, str], row_num: int) -> float:
    total = 0.0
    for col, weight in WEIGHTS.items():
        total += parse_score(row.get(col, ""), col, row_num) * weight / 10.0
    return round(total, 2)


def load_candidates(path: Path) -> List[Candidate]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError("CSV has no header row.")
        missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"CSV missing required columns: {', '.join(missing)}")

        candidates: List[Candidate] = []
        for row_num, row in enumerate(reader, start=2):
            score = compute_weighted_score(row, row_num)
            candidates.append(Candidate(raw=row, score=score))
    return sorted(candidates, key=lambda c: c.score, reverse=True)


def score_band(score: float) -> str:
    if score >= 90:
        return "Exceptional match"
    if score >= 80:
        return "Strong match"
    if score >= 70:
        return "Good adjacent match"
    if score >= 60:
        return "Possible reach"
    return "Usually exclude"


def md_escape(text: str) -> str:
    text = text or ""
    return html.escape(text).replace("|", "\\|")


def split_items(text: str) -> List[str]:
    if not text:
        return []
    return [item.strip() for item in text.replace("\n", ";").split(";") if item.strip()]


def write_ranked_csv(candidates: Iterable[Candidate], out_path: Path) -> None:
    candidates = list(candidates)
    fieldnames = ["rank", "fit_score", "score_band"] + REQUIRED_COLUMNS + [c for c in OPTIONAL_COLUMNS if any(c in cand.raw for cand in candidates)]
    seen = set()
    fieldnames = [x for x in fieldnames if not (x in seen or seen.add(x))]

    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for rank, cand in enumerate(candidates, start=1):
            row = {k: cand.raw.get(k, "") for k in fieldnames}
            row["rank"] = rank
            row["fit_score"] = cand.score
            row["score_band"] = score_band(cand.score)
            writer.writerow(row)


def write_markdown_report(candidates: List[Candidate], out_path: Path, top_n: int) -> None:
    lines: List[str] = []
    lines.append("# Ranked Target Professor Report")
    lines.append("")
    lines.append("This report was generated from a candidate CSV using the Professor Search Skill scoring rubric.")
    lines.append("")
    lines.append("## Ranked Shortlist")
    lines.append("")
    lines.append("| Rank | Professor | Institution | Department | Score | Band | Fit Type | Contact Angle |")
    lines.append("|---:|---|---|---|---:|---|---|---|")
    for rank, cand in enumerate(candidates[:top_n], start=1):
        r = cand.raw
        lines.append(
            f"| {rank} | {md_escape(r.get('name', ''))} | {md_escape(r.get('institution', ''))} | "
            f"{md_escape(r.get('department', ''))} | {cand.score:.0f} | {score_band(cand.score)} | "
            f"{md_escape(r.get('fit_type', ''))} | {md_escape(r.get('outreach_hook', ''))} |"
        )

    lines.append("")
    lines.append("## Professor Cards")
    lines.append("")

    for rank, cand in enumerate(candidates[:top_n], start=1):
        r = cand.raw
        name = r.get("name", "Unknown")
        institution = r.get("institution", "")
        title = r.get("title", "")
        lines.append(f"### {rank}. {name} — {institution}")
        lines.append("")
        lines.append(f"**Fit score:** {cand.score:.0f}/100 ({score_band(cand.score)})  ")
        if title:
            lines.append(f"**Current role:** {title}  ")
        lines.append(f"**Department:** {r.get('department', '')}  ")
        lines.append(f"**Homepage:** {r.get('homepage', '')}  ")
        if r.get("email"):
            lines.append(f"**Email:** {r.get('email')}  ")
        if r.get("research_topics"):
            lines.append(f"**Research topics:** {r.get('research_topics')}  ")
        if r.get("fit_type"):
            lines.append(f"**Fit type:** {r.get('fit_type')}  ")
        lines.append("")
        if r.get("recent_work"):
            lines.append("**Recent/relevant work:**")
            for item in split_items(r.get("recent_work", "")):
                lines.append(f"- {item}")
            lines.append("")
        if r.get("outreach_hook"):
            lines.append(f"**Best outreach hook:** {r.get('outreach_hook')}")
            lines.append("")
        if r.get("concerns"):
            lines.append(f"**Potential concern:** {r.get('concerns')}")
            lines.append("")
        if r.get("sources"):
            lines.append("**Sources:**")
            for item in split_items(r.get("sources", "")):
                lines.append(f"- {item}")
            lines.append("")
        if r.get("notes"):
            lines.append(f"**Notes:** {r.get('notes')}")
            lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


def main(argv: List[str]) -> int:
    parser = argparse.ArgumentParser(description="Rank professor candidates using the Professor Search Skill rubric.")
    parser.add_argument("csv_path", type=Path, help="Input candidate CSV path")
    parser.add_argument("--out", type=Path, default=Path("professor_report.md"), help="Output Markdown report path")
    parser.add_argument("--ranked-csv", type=Path, default=Path("ranked_professors.csv"), help="Output ranked CSV path")
    parser.add_argument("--top", type=int, default=25, help="Number of candidates to include in Markdown report")
    args = parser.parse_args(argv)

    try:
        candidates = load_candidates(args.csv_path)
        write_ranked_csv(candidates, args.ranked_csv)
        write_markdown_report(candidates, args.out, args.top)
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    print(f"Wrote Markdown report: {args.out}")
    print(f"Wrote ranked CSV: {args.ranked_csv}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
