# Redesign request and review

Use one UTF-8 JSON object per slide. Supply these keys with one line of text per field.

| Field | Contents |
| --- | --- |
| `slide` | `id`, `current_title` (use “Untitled” when blank), `audience`, `draft_title`, `title_evidence_ids`, `reader_action`, and `layout`. |
| `sources` | One entry per source, with a unique `id` and `locator` that identifies the document and exact page, section, table, or row. |
| `evidence` | One entry per fact, with unique `id`, `text` containing the period and scope where relevant, and a matching `source_id`. Include at least one fact. |
| `changes` | One or more `finding` and `action` pairs. Name the affected element, and tell the designer where to move it or what to change in the copy. |
| `gaps` | `claim` and `needed` pairs for unsettled facts. Use an empty array when there are none. |

Choose `before-after`, `comparison`, `evidence-first`, or `timeline` for `layout`. Supply at least one reviewed evidence ID in `title_evidence_ids`. The script validates ID links and preserves stated figures. Read the underlying source to verify the wording and retain caveats about population, dates, measurement, and causation.

Use the same units across comparisons. For a return rate that falls from 18% to 11%, the absolute change is 7 percentage points. Keep the pilot scope beside that result. If the results only cover the pilot, keep a proposed chain-wide impact in the open evidence list.

Confirm that the designer can find each source and apply every change. After layout work, check the slide title and intended reading order in your editor. [PowerPoint accessibility guidance](https://support.microsoft.com/en-us/accessibility/powerpoint/make-your-powerpoint-presentations-accessible-to-people-with-disabilities)
