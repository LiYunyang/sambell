# Scientific writing

Write for collaborators familiar with the analysis. Give them the context they need for this run and link to earlier work for inherited methods or setup.

## Mathematical notation

Use LaTeX for every equation and mathematical expression in HTML and PDF reports. Write Greek letters and mathematical symbols with ASCII LaTeX commands inside math delimiters, even for single symbols in prose, headings, captions, or tables. Examples include `$\ell$`, `$\Omega_\mathrm{m}$`, `$\sigma(r)$`, `$\pm$`, `$\times$`, `$\leq$`, and `$\rightarrow$`.

## Structure the report around the result

- Open with the main finding or, for an exploratory note, the question being tested. For a follow-up, name the baseline, the change, and the settings held fixed that matter to the comparison.
- State the direction and size of a change with its units, uncertainty, and relevant conditions. Use exact configuration names, simulation counts, or selection cuts when they help the reader reproduce the check or interpret the result.
- Put each figure, table, or equation near the claim it supports. Use the caption to identify the plotted quantities, cases, and visual encodings. Use the prose to say what changed and why it matters.
- Distinguish measurements from proposed explanations. Put assumptions and limitations beside the claim they qualify. End with the decision, unresolved question, or concrete next check when the analysis calls for one.



## Use plain, precise scientific language

- Use direct verbs such as *fit*, *hold fixed*, *compare*, and *rerun*. Use first person when it helps identify who performed a check or made a choice.
- Use common, established terms in mathematics, physics, and astronomy. Keep the terminology of the cited paper or pipeline where it defines the quantity. Preserve distinctions such as best fit versus posterior mean and confidence interval versus credible interval.
- Minimize subjective qualifiers such as *substantial*, *remarkable*, and *robust*. Give the measured size or the check that supports the description. Tie *statistically significant* to the test or criterion used. Retain scientific uncertainty when the evidence is limited.

| Draft | Revision with illustrative numbers |
| --- | --- |
| The correction substantially improves agreement with the input spectrum. | With the correction, the mean residual in the two lowest multipole bins falls from $0.8\sigma$ to $0.2\sigma$. |
