# Figure export

Save final figures as PDF or PNG. Prefer vector PDF where possible so lines, markers, and text stay sharp when resized. For image-based panels, the image pixels can stay raster within the PDF while axes and labels stay vector.

Use PNG when the output needs a raster image, including figures embedded in HTML. Use 350 dpi, tight bounds, a 0.01-inch margin, and an opaque background as starting settings. Adapt these to the figure and its destination.

```python
fig.savefig(
    "figures_d3_gpa/widesummer_respcor_steps.pdf",
    bbox_inches="tight",
    pad_inches=0.01,
    transparent=False,
)
fig.savefig(
    "figures_d3_gpa/widesummer_respcor_steps.png",
    bbox_inches="tight",
    pad_inches=0.01,
    transparent=False,
    dpi=350,
)
```
