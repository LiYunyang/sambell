---
name: scientific-report
description: Prepare, revise, or deliver scientific reports, analysis notes, and validation write-ups in PDF or HTML. Use for Sambell report delivery and for HTML reports in the SPTpost style.
---

# Scientific reports

Follow the [scientific writing guide](references/writing-style.md) for PDF and HTML reports. Use the supplied results and include enough detail for the intended reader to check or reproduce the comparison.

**Use LaTeX for all mathematical notation in HTML and PDF reports.** This includes individual Greek letters and mathematical symbols in text, headings, captions, and tables. Write them with ASCII LaTeX commands in math mode.

## Deliverables

Follow the [analysis workspace policy](../scientific-analysis/references/workspace.md) for report directories and shared figure files.

- Write the plots each report uses to `report/fig/` and rerun the evolving scripts in `code/` for each revision. Create only the requested final `.pdf` or `.html` for each revision. Give each new report a clear version tag and retain earlier versions.
- Deliver HTML as a single file by default, with the CSS, report scripts, and final figures embedded so the page can be shared on its own. The template loads Libertinus Sans online. If an HTML report is deliberately delivered with separate assets, share `report/fig/` across versions and preserve earlier reports' links.

For an HTML report, follow the [HTML report guide](references/html.md) and start from [the page template](assets/html/index.html).

For AI-generated HTML content, place a visible sign-off beneath the title with the agent's name, the label “AI agent,” and the date that report version was prepared. Credit any supplied human authors alongside the agent.
