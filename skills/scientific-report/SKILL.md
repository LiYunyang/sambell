---
name: scientific-report
description: Prepare, revise, or deliver scientific reports, analysis notes, and validation write-ups in PDF or HTML. Use for Sambell report delivery and for HTML reports in the SPTpost style.
---

# Scientific reports

Put the main result in the summary. Include enough information about the inputs, comparison, and checks for the intended reader to interpret and reproduce the result. Use the supplied results and distinguish observations from interpretations.

## Deliverables

Keep final data products in the analysis directory and present the versioned reports in its `report/` subdirectory.

```text
A/
├── out.npz
└── report/
    ├── v1.html
    ├── v1.pdf
    └── v2.pdf
```

- Keep plot-generation scripts, intermediate plots, and build files in the analysis workspace. Reuse the same source assets across iterations and create only the requested final `.pdf` or `.html` for each revision. Give each new report a clear version tag and retain earlier versions.
- Deliver HTML as a single file by default, with the CSS, report scripts, and final figures embedded so the page can be shared on its own. The template loads Libertinus Sans online. If an HTML report is deliberately delivered with separate assets, share a single `report/assets/` directory across versions and preserve earlier reports' links.

For an HTML report, follow the [HTML report guide](references/html.md) and start from [the page template](assets/html/index.html).

For AI-generated HTML content, place a visible sign-off beneath the title with the agent's name, the label “AI agent,” and the date that report version was prepared. Credit any supplied human authors alongside the agent.
