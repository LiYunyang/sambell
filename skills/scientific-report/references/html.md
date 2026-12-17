# HTML reports

Start from [the single-file HTML template](../assets/html/index.html) and save the deliverable as `report/v1.html` or the appropriate version. The template includes the CSS and report JavaScript from the SPTpost `SPT_lensing` style. It loads [Libertinus Sans from Fontsource](https://fontsource.org/fonts/libertinus-sans/cdn) and falls back to the browser's local sans-serif fonts when offline.

Embed PNG copies of final figures as `data:image/png;base64,…` URLs in the HTML. Read the source figures from the shared `report/fig/` directory when preparing each version. With embedded figures and scripts, the recipient can open the HTML in a browser using just the file you share.

Set the image's display width to the figure's intended width and let its height adjust proportionally. A high-DPI PNG can have many more pixels than its display width needs. Check that the plot fonts are close in size to the report body text at the rendered width.

## Page and content

- Set the document title and the single `<h1 id="top" class="page-title">` to the report title.
- For AI-generated HTML content, fill in the visible author and date under the title. Use the actual agent name followed by “(AI agent)” in `<p class="page-author">`, such as `Codex (AI agent)`. In `<p class="page-date">`, use the date that version was prepared. List any supplied human author credit on its own author line.
- Lead with the summary. Give each `h2` and `h3` a stable, unique ID for the contents navigation. Keep each figure and table with the result it supports. Use readable captions and include units, inputs, or selections needed to interpret the result.
- Use `<figure id="fig-result">` with an image, meaningful `alt` text, and a `<figcaption>` for a standalone plot. Reference it with `<a href="#fig-result"></a>` to insert its figure number. Use `<thead>` and `<tbody>` for tables.
- Place an optional `<h2 id="references">References</h2>` directly before `<ul class="referecence-item">`. Give each destination link a stable `id` such as `baseline` and an optional `data-text` for the short label. Cite it in the text with `<a class="ref" href="#baseline"></a>`. This links directly to the destination.
- Keep `<div class="footnotes" id="footnotes"></div>` after the references or at the end of the article. Insert a note with `<sup class="footnote-ref" data-footnote="Details."></sup>`. The script uses the note text for both the entry and its preview.

## Figure selectors

Prefer a section-local pager for comparisons of related plots. The HTML template includes `Pager`. Use `pager-v` to put the figure above the selector. Use `pager-h` when the selector fits alongside it.

Pass the intended display width as the final `Pager` argument, using a CSS length such as `"3.35in"`. Keep that width fixed across variants and use [aligned figure exports](../../scientific-figures/references/export.md#pager-comparisons). Click through the variants to check that axes, text, and controls stay in place.

```html
<div id="pager-result" class="pager pager-v">
    <script>
        {
            const resultImages = {
                baseline: "data:image/png;base64,BASELINE_IMAGE_DATA",
                alternate: "data:image/png;base64,ALTERNATE_IMAGE_DATA"
            };
            new Pager(
                "pager-result",
                variant => resultImages[variant],
                { variant: ["baseline", "alternate"] },
                "Result by analysis variant.",
                { variant: ["Baseline", "Alternate"] },
                { variant: "Analysis variant" },
                "3.35in"
            );
        }
    </script>
</div>
```

Replace the placeholders with the final images' Base64 data. Give each pager a unique container ID and keep its image definitions in a local block. The option keys set the argument order for the image callback. Supply an embedded image for every offered combination. Link to `<a href="#pager-resultimg"></a>` for the pager's figure number.

## Math and code

Render all mathematical notation with LaTeX and MathJax CommonHTML, using the same AMS numbering as SPTpost. Use `$...$` for inline math and `\[...\]` or AMS environments for display math. Add the following in the head whenever the report contains math. The CDN form requires a network connection for rendering. For offline sharing, embed equations rendered from LaTeX as SVG.

```html
<script>
    window.MathJax = {
        tex: {
            tags: "ams",
            useLabelIds: true,
            inlineMath: [["$", "$"], ["\\(", "\\)"]]
        }
    };
</script>
<script src="https://cdn.jsdelivr.net/npm/mathjax@4.1.0/tex-mml-chtml.js" defer></script>
```

Use math delimiters and ASCII LaTeX commands for every mathematical symbol, including single Greek letters, such as `$\ell$` or `$\sigma$`.

Use `<code>` for short identifiers and `<pre><code>` for blocks. If using SPTpost-style syntax highlighting, inline the highlighted markup and its `stackoverflow-light` styles.

Before delivering, open a copy of the HTML on its own at a desktop and a narrow width. Check internal and external destinations, images, each pager option, and any equations or footnotes used in the page.
