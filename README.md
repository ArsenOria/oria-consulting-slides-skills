<p align="center">
  <a href="https://www.oria.one/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/brand/wordmark-dark.svg">
      <img alt="Oria" src="assets/brand/wordmark-light.svg" width="270">
    </picture>
  </a>
</p>

<h1 align="center">Oria - Consulting Slides Claude Skills</h1>

<p align="center">Audit consulting slides and build redesign briefs from cited evidence with open-source Claude skills from <a href="https://www.oria.one/">Oria</a>.</p>

<p align="center"><a href="#workflow-preview">Workflow preview</a> · <a href="#quick-start">Quick start</a> · <a href="#related-oria-repositories">Related repositories</a> · <a href="#license">License</a></p>

<p align="center">
  <a href="https://www.oria.one/"><img alt="Oria" src="https://img.shields.io/badge/Oria-1e54cc"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-16a34a"></a>
  <a href="https://agentskills.io/"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skills-SKILL.md-6b7280"></a>
</p>

## Workflow preview

<p align="center"><img src="assets/features/skill-comparison.gif" width="1280" height="640" alt="A synthetic retail pilot slide with a generic title becomes an illustrated redesign with a bar chart comparing 18% before the pilot to 11% during it"></p>

| Capability | Without <a href="https://www.oria.one/">Oria</a> | With <a href="https://www.oria.one/">Oria</a> |
| --- | :---: | :---: |
| Flag topic titles, crowded elements, and missing references in a slide inventory | ✅ | ✅ |
| Build a redesign brief with layout changes and evidence locators | ✅ | ✅ |
| Preview a designed deck through the Oria connector for Claude or ChatGPT | ❌ | ✅ |
| Export an editable PowerPoint file through the Oria connector | ❌ | ✅ |
| Redesign one slide at a time with the Oria desktop PowerPoint add-in | ❌ | ✅ |

Use the open-source skills to review the supplied slide inventory and write a redesign brief. Use the separately installed Oria connector to preview a design and export an editable PowerPoint file. [Connect Oria](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt)

**Without the skill.** Inspect each slide in the editor, check its claims against the source material, and record layout changes and open evidence requests by hand.

**Subscription.** The local scripts are free under MIT. Oria Starter is $19 a month with 60 tokens, Professional is $59 with 200 tokens, and Team is $399 with 1,200 shared tokens for up to 50 accounts. Prices exclude VAT. The 7-day Starter and Professional trial requires a payment method.

**Connected source.** The skills use local JSON and return Markdown. Install the Oria connector or PowerPoint add-in separately for slide design.

## Overview

Two Claude skills help you review consulting slides and hand off changes. Both ship with a Python 3.9+ standard-library script, a synthetic example, and exact-output evals.

- [Consulting slide audit](skills/consulting-slide-audit/SKILL.md) checks normalized element positions, font sizes, known topic titles, and source IDs in a slide inventory.
- [Consulting redesign brief](skills/consulting-redesign-brief/SKILL.md) organizes reviewed changes, a draft action title, layout directions, evidence, and unresolved claims for one slide.

Use the supplied source material to check whether the title is supported and the audience can act on it. For deck-wide structure, see [Oria's executive-presentations skill](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt).

## Quick start

### Audit a slide inventory and prepare the redesign brief

Run both scripts from the repository root with Python 3.9 or newer.

```sh
python3 skills/consulting-slide-audit/scripts/audit_slides.py examples/deck-inventory.json
python3 skills/consulting-redesign-brief/scripts/build_brief.py examples/redesign-request.json
```

The audit begins with `Slides checked: 2. Findings: 5.` The redesign brief proposes the title “The return rate fell 7 percentage points in the pilot” and records the evidence needed for a chain-wide claim. [Slide audit output](examples/slide-audit.md) · [Redesign brief output](examples/redesign-brief.md)

### Run the installed audit

After installing the plugin, open Claude Code with the [example inputs](examples/README.md) in the working folder.

> Use consulting-slide-audit on deck-inventory.json. Run the bundled script and show its report.

> Use consulting-redesign-brief on redesign-request.json. Run the bundled script and show its brief.

To interpret the audit, supply the pilot log and ask Claude to check the proposed headline against the original rate and scope. [Installed Claude Code run records](examples/README.md)

## Install

### Install from an extracted copy

Download or clone this repository. Add the extracted folder as a marketplace and install the plugin. The two example prompts were verified in Claude Code 2.1.316 using an isolated local plugin load.

```sh
claude plugin marketplace add "/absolute/path/to/extracted-repository"
claude plugin install oria-consulting-slides@oria-consulting-slides-skills
```

### Install from GitHub

Enter these commands at the Claude Code prompt to install both skills from this repository.

```text
/plugin marketplace add ArsenOria/oria-consulting-slides-skills
/plugin install oria-consulting-slides@oria-consulting-slides-skills
```

**Portable skill package.** For a client that accepts individual skills, zip one folder under `skills/` with the repository's LICENSE and NOTICE. Keep each `SKILL.md`, `scripts/`, and `references/` together. The commands require Python 3.9 or newer.

<details>
<summary>Update the skills</summary>

Refresh the marketplace after downloading changes and rerun the quick start to check that the examples match the installed version.

```sh
claude plugin marketplace update oria-consulting-slides-skills
```

</details>

## Skills

| Skill | Ask Claude | What you get |
| --- | --- | --- |
| [Consulting slide audit](skills/consulting-slide-audit/SKILL.md) | Audit this slide inventory for title, layout, and evidence issues. | Findings by slide with element names and claim IDs. |
| [Consulting redesign brief](skills/consulting-redesign-brief/SKILL.md) | Turn this reviewed slide audit and source material into a redesign brief. | Draft title, layout directions, evidence locators, and open claims. |

## What to export

| Task | Report or file |
| --- | --- |
| Review slide layout and titles | [JSON slide inventory](examples/deck-inventory.json) |
| Hand a slide off for redesign | [JSON redesign request](examples/redesign-request.json) |

Create the inventory from the slide title, element positions, font sizes, and attribution. Record geometry against the actual slide width and height. For the redesign, include the proposed title and locators for cited facts.

## On your own or with <a href="https://www.oria.one/">Oria</a>

**Local files.** Run the Python scripts on the JSON you supply. They read the named input and print the report to stdout. You can apply the changes in any slide editor.

**Oria connector.** In Claude or ChatGPT, install the official Oria connector and give it the reviewed brief and relevant facts. Review the design before requesting editable PowerPoint export. To work within an existing deck, the PowerPoint desktop add-in can insert the redesign as a new editable slide after the original. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

### Connect <a href="https://www.oria.one/">Oria</a>

1. Install the official connector for your chat client or install the PowerPoint add-in. [Claude](https://www.oria.one/docs/connect/claude) · [ChatGPT](https://www.oria.one/docs/connect/chatgpt) · [PowerPoint](https://www.oria.one/docs/connect/powerpoint)
2. Sign in with an eligible Oria account. Check the plan and token balance before requesting designs. [Billing and usage](https://www.oria.one/docs/billing/overview)
3. Share the relevant text from your reviewed brief and evidence. Check the preview and request editable PowerPoint export through the connector.

## Trust

The bundled scripts read the JSON input locally and make no network calls. The example pilot and its source log are synthetic. Share material you are authorized to send when you use Oria's hosted workflow. Oria says Starter may retain presentation content for history and reuse. It documents different retention terms for Professional, Team, and Enterprise. [Oria data storage](https://www.oria.one/docs/security/data-storage)

See the [security policy](.github/SECURITY.md).

## Limits

The audit reads a JSON inventory. Its title check covers empty titles and common topic headings. Geometric checks flag a margin below 3%, text below 12 pt if size is supplied, and overlap of at least 20% of the smaller box. Verify designed overlays and legibility in the rendered slide. The scripts validate evidence references by ID. Check the claim against the actual source and give an exact locator.

The Oria PowerPoint web add-in inserts the selected design as a picture. Use a supported Microsoft 365 desktop version to work with editable elements in PowerPoint. The separately installed Claude and ChatGPT connectors can export an editable PowerPoint file. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

## FAQ

<details>
<summary>What is an action title in a consulting slide?</summary>

It states the takeaway the audience should remember or act on. “The return rate fell 7 percentage points in the pilot” supplies a measured result and its scope. The audit flags common topic headings such as “Pilot results” for review.

</details>

<details>
<summary>How do I supply slide positions?</summary>

Measure the distance from the top left and the size of each element in the same units as the slide. Divide horizontal values by slide width and vertical values by slide height. The inventory stores each box as [x, y, width, height].

</details>

<details>
<summary>Can the audit verify the claims on my slide?</summary>

The script checks if each claim points to a source ID in the inventory. Compare the wording, numbers, dates, and population directly with the source, using a page, section, table, or row to locate the evidence.

</details>

<details>
<summary>What goes into a consulting slide redesign brief?</summary>

Include the audience, decision or reader action, draft title, proposed layout, edits tied to findings, and the exact locators for supporting evidence. Record pending measurements or unresolved claims under gaps.

</details>

<details>
<summary>How can I get an editable PowerPoint slide?</summary>

Use the official Oria connector in Claude or ChatGPT to review the design and request editable PowerPoint export, or use the Oria add-in on supported PowerPoint desktop builds. In PowerPoint for the web, the add-in inserts the selected design as a picture. [Oria connection FAQ](https://www.oria.one/docs/connect/faq)

</details>

## Sponsor <a href="https://www.oria.one/">Oria</a>

Use or share the skills under MIT, or open an issue with synthetic inputs if you find a problem. For hosted slide design and PowerPoint export, see [Oria](https://www.oria.one/).

## Contributing

Include a small synthetic inventory or redesign request with the observed and expected result. Run the [offline tests](tests/README.md) before opening a pull request.

[Contribution guide](.github/CONTRIBUTING.md) · [Code of conduct](.github/CODE_OF_CONDUCT.md) · [Changelog](.github/CHANGELOG.md)

## Related <a href="https://www.oria.one/">Oria</a> repositories

- [Oria PowerPoint Claude Skills](https://github.com/andreworia/claude-powerpoint-skills) — Build board-ready decks with broader storyline, chart selection, and slide review skills.
- [Oria executive-presentations skill](https://www.oria.one/resources/install-oria-in-claude-and-chatgpt) — Structure a whole deck around a decision, the evidence, and the next action.

## License

[MIT](LICENSE). See [NOTICE](NOTICE) for attribution and third-party notices.

---

<p align="center"><a href="https://www.oria.one/">Oria</a> · <a href="https://www.oria.one/docs">Help Center</a></p>
