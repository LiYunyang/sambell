---
name: scientific-figures
description: Apply Sambell's figure preferences when creating or revising scientific plots in the user's style. Covers Matplotlib style selection, compact legends, and PDF or PNG export.
---

# Scientific figures

For a single-column Matplotlib figure, start with the [single-column style](assets/matplotlib.stylelib). Load it by file path with `plt.style.context(style_path)` before creating the figure.

Choose the dimensions for the intended output. For a wider or multi-panel figure, you can reuse the style with a figure-specific `figsize` and adjust typography or spacing as needed. Use another style if it better fits the venue, the figure, or the user's instructions.

Read the notes relevant to the figure. Adapt example labels, colors, and styling parameters to the actual data and the user's instructions.

- For independent options encoded by color, line style, or marker, read [Compact legends](references/compact-legends.md).
- When saving a final figure, follow [Figure export](references/export.md) for vector PDF and high-resolution PNG.
