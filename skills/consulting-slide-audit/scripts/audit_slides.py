#!/usr/bin/env python3
"""Check the title, geometry and evidence references in a slide inventory."""

import argparse
import json
from itertools import combinations
from pathlib import Path


TOPIC_TITLES = {
    "agenda", "analysis", "background", "executive summary", "findings",
    "key findings", "market overview", "next steps", "overview",
    "pilot results", "recommendations", "results", "status update", "summary",
}
SLIDE_KINDS = {"content", "cover", "section", "agenda"}
ELEMENT_ROLES = {"text", "chart", "table", "image", "decoration"}
EDGE_MARGIN = 0.03
OVERLAP_FRACTION = 0.2
MIN_BODY_FONT = 12


def object_value(value, label):
    if not isinstance(value, dict):
        raise ValueError(f"{label} must be an object")
    return value


def text_value(value, label):
    if not isinstance(value, str) or not value.strip() or len(value.splitlines()) != 1:
        raise ValueError(f"{label} must be a nonempty single line of text")
    return value.strip()


def list_value(value, label):
    if not isinstance(value, list):
        raise ValueError(f"{label} must be an array")
    return value


def unique_ids(values, label):
    seen = set()
    for value in values:
        if value in seen:
            raise ValueError(f"{label} contains duplicate ID {value!r}")
        seen.add(value)
    return seen


def parse_element(value, label):
    element = object_value(value, label)
    element_id = text_value(element.get("id"), f"{label} id")
    role = text_value(element.get("role"), f"{label} role")
    if role not in ELEMENT_ROLES:
        raise ValueError(f"{label} role must be one of {', '.join(sorted(ELEMENT_ROLES))}")
    box = list_value(element.get("box"), f"{label} box")
    if len(box) != 4 or any(type(number) not in (int, float) or not -10 <= number <= 10
                            for number in box):
        raise ValueError(f"{label} box must contain four numbers between -10 and 10")
    x, y, width, height = box
    if width < 0.000001 or height < 0.000001:
        raise ValueError(f"{label} box width and height must be at least 0.000001")
    font = element.get("font_pt")
    if "font_pt" in element and (
        role != "text" or type(font) not in (int, float) or not 0 < font <= 1000
    ):
        raise ValueError(f"{label} font_pt must be a positive number at most 1000 on a text element")
    return element_id, role, (x, y, width, height), font


def overlap_share(first, second):
    ax, ay, aw, ah = first
    bx, by, bw, bh = second
    width = max(0, min(ax + aw, bx + bw) - max(ax, bx))
    height = max(0, min(ay + ah, by + bh) - max(ay, by))
    return width * height / min(aw * ah, bw * bh)


def layout_findings(elements):
    findings = []
    content = [element for element in elements if element[1] != "decoration"]
    for element_id, _, (x, y, width, height), font in content:
        clearance = min(x, y, 1 - (x + width), 1 - (y + height))
        if clearance < -1e-9:
            findings.append(("Off-slide content", f"{element_id} crosses the canvas edge"))
        elif clearance < EDGE_MARGIN - 1e-9:
            findings.append(("Tight margin", f"{element_id} is within 3% of the canvas edge"))
        if font is not None and font < MIN_BODY_FONT:
            findings.append(("Small text", f"{element_id} uses {font:g} pt text (check at presentation size)"))
    for first, second in combinations(content, 2):
        hit = overlap_share(first[2], second[2])
        if hit >= OVERLAP_FRACTION - 1e-9:
            findings.append(("Content overlap", f"{first[0]} and {second[0]} intersect "
                             f"over {hit:.0%} of the smaller box"))
    return findings


def audit_slide(slide, label, sources):
    slide = object_value(slide, label)
    slide_id = text_value(slide.get("id"), f"{label} id")
    title = slide.get("title")
    if not isinstance(title, str) or len(title.splitlines()) > 1:
        raise ValueError(f"{label} title must be a single line of text or empty")
    title = title.strip()
    kind = text_value(slide.get("kind"), f"{label} kind")
    if kind not in SLIDE_KINDS:
        raise ValueError(f"{label} kind must be one of {', '.join(sorted(SLIDE_KINDS))}")
    elements = [parse_element(element, f"{label} elements[{index}]") for index, element in
                enumerate(list_value(slide.get("elements"), f"{label} elements"), 1)]
    unique_ids((element[0] for element in elements), f"{label} elements")
    findings = []
    if not title:
        findings.append(("Missing title", "Add a title that states the purpose of this slide"))
    elif kind == "content" and title.casefold().rstrip(" .:!?") in TOPIC_TITLES:
        findings.append(("Topic title", f"{title!r} names a topic. State the supported takeaway"))
    findings.extend(layout_findings(elements))
    claim_ids = []
    for index, claim in enumerate(list_value(slide.get("claims"), f"{label} claims"), 1):
        claim_label = f"{label} claims[{index}]"
        claim = object_value(claim, claim_label)
        claim_id = text_value(claim.get("id"), f"{claim_label} id")
        claim_ids.append(claim_id)
        claim_text = text_value(claim.get("text"), f"{claim_label} text")
        source_ids = [
            text_value(value, f"{claim_label} source ID") for value in
            list_value(claim.get("source_ids"), f"{claim_label} source_ids")
        ]
        unique_ids(source_ids, f"{claim_label} source_ids")
        if not source_ids:
            findings.append(("Missing source", f"{claim_id} has no supplied source for {claim_text!r}"))
        for source_id in source_ids:
            if source_id not in sources:
                findings.append(("Unknown source", f"{claim_id} refers to {source_id}"))
    unique_ids(claim_ids, f"{label} claims")
    return slide_id, title, findings


def audit(inventory):
    inventory = object_value(inventory, "inventory")
    deck = text_value(inventory.get("deck"), "deck")
    sources = unique_ids(
        (text_value(value, "source ID") for value in list_value(inventory.get("source_ids"), "source_ids")),
        "source_ids",
    )
    slides = list_value(inventory.get("slides"), "slides")
    if not slides:
        raise ValueError("slides must contain at least one slide")
    results = [audit_slide(slide, f"slides[{index}]", sources)
               for index, slide in enumerate(slides, 1)]
    unique_ids((slide[0] for slide in results), "slides")
    return deck, results


def markdown(value):
    special = "\\`*_{}[]<>#|"
    return "".join("\\" + character if character in special else character for character in value)


def render(result):
    deck, slides = result
    finding_count = sum(len(findings) for _, _, findings in slides)
    lines = [f"# Slide audit for {markdown(deck)}", "",
             f"Slides checked: {len(slides)}. Findings: {finding_count}."]
    for slide_id, title, findings in slides:
        lines.extend(["", f"## {markdown(slide_id)} · {markdown(title) or 'Untitled'}", ""])
        if findings:
            lines.extend(f"- **{check}** — {markdown(detail)}." for check, detail in findings)
        else:
            lines.append("No findings under the inventory checks.")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inventory", type=Path, help="slide inventory JSON")
    args = parser.parse_args()
    try:
        result = audit(json.loads(args.inventory.read_text(encoding="utf-8-sig")))
    except (OSError, ValueError) as error:
        parser.exit(2, f"error: {error}\n")
    print(render(result))


if __name__ == "__main__":
    main()
