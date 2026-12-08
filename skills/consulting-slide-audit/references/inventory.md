# Slide inventory and audit rules

Supply UTF-8 JSON with a `deck` label, a `source_ids` array of known source IDs, and a nonempty `slides` array. Use unique IDs within each list. The slide fields are `id`, `kind` (`content`, `cover`, `section`, or `agenda`), `title` (an empty string marks a missing title), `elements`, and `claims`. Use empty arrays for lists with no entries.

An element has an `id`, a `role` (`text`, `chart`, `table`, `image`, or `decoration`), and a `box` as `[x, y, width, height]`. With the top-left as the origin, divide the horizontal values by the slide width and the vertical values by the slide height, using the same measurement unit as the slide. A full-canvas box is `[0, 0, 1, 1]`. Keep coordinates outside the canvas when recording actual spillover. Side lengths must be at least 0.000001, and each box value must be between −10 and 10. Add `font_pt` for text when known. Use the smallest body font in a mixed text box.

A claim has an `id`, its exact `text`, and a `source_ids` array. Preserve intended attribution even when a source is missing from the inventory. Use an empty array when the slide gives no source.

```json
{
  "deck": "Example inventory",
  "source_ids": ["pilot-log"],
  "slides": [
    {
      "id": "S02",
      "kind": "content",
      "title": "Pilot results",
      "elements": [
        {"id": "caption", "role": "text", "box": [0.09, 0.88, 0.8, 0.06], "font_pt": 12}
      ],
      "claims": [
        {"id": "pilot-scope", "text": "The pilot covered 12 stores", "source_ids": ["pilot-log"]}
      ]
    }
  ]
}
```

The audit flags empty titles and common topic-only titles such as “Pilot results” on content slides. For action titles, check whether the title conveys a takeaway for the audience, is supported by the evidence, and keeps any important qualifiers. Cite the source and page, section, table, or row when drafting a replacement.

Geometry flags content past the canvas, within 3% of an edge, below 12 pt if the font size is supplied, or intersecting another box over at least 20% of the smaller box. Decoration is excluded from the geometry checks. For intentional overlays and rendered legibility, inspect the slide at presentation size. Record independently placed blocks so nested labels are not treated as unintended overlaps. These are screening thresholds from this skill. Microsoft covers descriptive titles, reading order, and accessibility checks separately. [PowerPoint accessibility guidance](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities)

The claim check confirms whether each recorded source ID is listed. Use the source itself to confirm the figure, statement, period, and population.
