# Sambell

![Sambell logo](badge-dark.svg)

Sambell is my style guide for scientific analysis, figures, and reports. Workflows include [scientific figures](skills/scientific-figures/SKILL.md) and [HTML scientific reports](skills/scientific-report/SKILL.md).

## Use Sambell

Point the agent to this checkout when describing the task.

> Use Sambell at `/path/to/sambell` as the style guide for this Matplotlib figure.

The shared [agent instructions](AGENTS.md) explain how to choose a workflow from the descriptions under `skills/`. If the agent is already working in this checkout, “Use Sambell” is enough to point it here.

### Install with pip

Install from the checkout in the Python environment your agent uses.

```sh
python -m pip install /path/to/sambell
sambell
```

`sambell` and `python -m sambell` print the directory containing the installed `SKILL.md` files and their assets.

> Use Sambell for this figure. Run `sambell` to find the skills and follow the workflow that matches.

Use `python -m pip install -e /path/to/sambell` if you want the command to point to the live checkout while you edit it.

## Add a preference

Write a short note under the relevant workflow's `references/` and link it from that workflow's `SKILL.md`. State the preference and why it helps. Short snippets can live in the note. Put reusable styles and templates in the workflow's `assets/` directory when available.

Add new workflows as sibling skills, such as `skills/scientific-analysis/`. Give each `SKILL.md` a description that explains when the workflow applies.
