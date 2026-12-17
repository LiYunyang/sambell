# Figure export

Choose one format per final figure. Prefer PNG for HTML reports and vector PDF for PDF reports. For image-based panels in a PDF, keep the image pixels raster and the axes and labels vector.

## PNG export

Use 350 dpi, tight bounds, a 0.01-inch margin, and an opaque background as starting settings for a standalone PNG. Size PNGs in large pager sets for their display width as described below.

```python
fig.savefig(
    "figures_d3_gpa/widesummer_respcor_steps.png",
    bbox_inches="tight",
    pad_inches=0.01,
    transparent=False,
    dpi=350,
)
```

## PDF export

```python
fig.savefig(
    "figures_d3_gpa/widesummer_respcor_steps.pdf",
    bbox_inches="tight",
    pad_inches=0.01,
    transparent=False,
)
```

## Pager comparisons

Generate all variants with the same `figsize`, DPI, and fixed axes positions. Use explicit subplot margins and reserve space for the longest label or title. Keep titles, axis labels, legends, and colorbars anchored to the same positions. Share the axis limits and ticks where the comparison permits.

Export every variant on the same canvas so the PNGs have identical pixel dimensions. Use `plt.rc_context({"savefig.bbox": None})` around `savefig` to keep the full canvas with the Sambell style. A fixed bounding box shared by all variants also works.

For a pager with many large HEALPix maps, use raster PNGs and size them for the intended HTML display. A plot displayed at 800 CSS pixels needs an 800-pixel-wide PNG at 1×, or 1600 pixels for a 2× display. Set the export DPI to produce that canvas width and choose `mollview`'s `xsize` to match the map area within it. Check legibility at the displayed size.
