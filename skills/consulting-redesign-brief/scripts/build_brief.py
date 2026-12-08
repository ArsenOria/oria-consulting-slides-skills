#!/usr/bin/env python3
"""Build a consulting slide redesign brief from reviewed findings and evidence."""

import argparse
import json
from pathlib import Path


LAYOUTS = {
    "before-after": "Use two equal panels and a common baseline. Label each measured "
                    "period, then show the units and sample beside the comparison.",
    "comparison": "Align one row per option on common criteria. Keep units consistent "
                  "and show the decision criterion closest to the recommendation.",
    "evidence-first": "Give the lead evidence the largest area. Put the conclusion above "
                      "it, supporting context beside it, and source locators below it.",
    "timeline": "Place dated milestones on a single reading path. Mark the next decision "
                "above its date and place sources below the milestones they support.",
}


def object_value(value, label):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    return value


def text_value(value, label):
    if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1:
        raise ValueError(f"{label} must be a nonempty single line of text")
    return value.strip()


def list_value(value, label, required=False):
    if not isinstance(value, list) or (required and not value):
        qualifier = "a nonempty" if required else "an"
        raise ValueError(f"{label} must be {qualifier} array")
    return value


def records(values, label, fields, required=False):
    rows = []
    for index, value in enumerate(list_value(values, label, required), 1):
        row_label = f"{label}[{index}]"
        row = object_value(value, row_label)
        rows.append(tuple(text_value(row.get(field), f"{row_label} {field}") for field in fields))
    return rows


def indexed(rows, label):
    index = {}
    for key, *values in rows:
        if key in index:
            raise ValueError(f"{label} contains duplicate ID {key!r}")
        index[key] = values
    return index


def markdown(value):
    special = "\\`*_{}[]<>#|"
    return "".join("\\" + character if character in special else character for character in value)


def build_brief(request):
    request = object_value(request, "request")
    slide = object_value(request.get("slide"), "slide")
    slide_id, current_title, audience, draft_title, reader_action, layout = (
        text_value(slide.get(key), f"slide {key}") for key in
        ("id", "current_title", "audience", "draft_title", "reader_action", "layout")
    )
    if layout not in LAYOUTS:
        raise ValueError(f"slide layout must be one of {', '.join(sorted(LAYOUTS))}")

    sources = indexed(records(request.get("sources"), "sources", ("id", "locator")), "sources")
    evidence = indexed(records(request.get("evidence"), "evidence", ("id", "text", "source_id"),
                               required=True), "evidence")
    for evidence_id, (_, source_id) in evidence.items():
        if source_id not in sources:
            raise ValueError(f"evidence {evidence_id!r} refers to unknown source {source_id!r}")

    changes = records(request.get("changes"), "changes", ("finding", "action"), required=True)
    gaps = records(request.get("gaps"), "gaps", ("claim", "needed"), required=False)
    headline_evidence = [
        text_value(value, "title evidence ID") for value in
        list_value(slide.get("title_evidence_ids"), "slide title_evidence_ids", required=True)
    ]
    if len(set(headline_evidence)) != len(headline_evidence):
        raise ValueError("slide title_evidence_ids contains a duplicate ID")
    for evidence_id in headline_evidence:
        if evidence_id not in evidence:
            raise ValueError(f"slide title refers to unknown evidence {evidence_id!r}")

    lines = [f"# Redesign brief for {markdown(slide_id)}", "",
             f"- **Current title** — {markdown(current_title)}",
             f"- **Audience** — {markdown(audience)}",
             f"- **Reader action** — {markdown(reader_action)}",
             f"- **Draft action title** — {markdown(draft_title)}",
             f"- **Title evidence IDs** — {', '.join(markdown(value) for value in headline_evidence)}",
             "", "## Layout", "", LAYOUTS[layout], "", "## Changes from the audit", ""]
    lines.extend(f"- **{markdown(finding)}** — {markdown(action)}" for finding, action in changes)
    lines.extend(["", "## Supplied evidence", ""])
    for evidence_id, (statement, source_id) in evidence.items():
        locator, = sources[source_id]
        lines.append(f"- **{markdown(evidence_id)}** — {markdown(statement)}. "
                     f"Source {markdown(source_id)} · {markdown(locator)}")
    lines.extend(["", "## Evidence required before adding claims", ""])
    if gaps:
        lines.extend(f"- **{markdown(claim)}** — {markdown(needed)}" for claim, needed in gaps)
    else:
        lines.append("The brief lists no pending evidence requests.")
    lines.extend(["", "## Review before publishing", "",
                  "Check that the cited evidence supports the exact title wording, units, "
                  "and scope. Verify the layout at presentation size."])
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("request", type=Path, help="reviewed redesign request JSON")
    args = parser.parse_args()
    try:
        brief = build_brief(json.loads(args.request.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")
    print(brief)


if __name__ == "__main__":
    main()
