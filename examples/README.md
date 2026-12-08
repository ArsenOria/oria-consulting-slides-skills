# Consulting slides examples

The retail returns pilot, slide inventory, and results are synthetic. Use both skills with Python 3.9 or newer from the repository root.

| Input | Expected output |
| --- | --- |
| [Slide inventory](deck-inventory.json) | [Slide audit](slide-audit.md) |
| [Reviewed redesign request](redesign-request.json) | [Redesign brief](redesign-brief.md) |

Use the [pilot log](pilot-log.md) to check the return rate and its scope. The audit flags five findings on slide S02. The redesign brief replaces its generic title, proposes two equal panels, and calls for more evidence before any chain-wide statement.

```sh
python3 skills/consulting-slide-audit/scripts/audit_slides.py examples/deck-inventory.json
python3 skills/consulting-redesign-brief/scripts/build_brief.py examples/redesign-request.json
```

See the installed Claude Code runs for the [slide audit](real-run-consulting-slide-audit.md) and [redesign brief](real-run-consulting-redesign-brief.md). The workflow animation illustrates Oria's documented export path with the same synthetic context.
