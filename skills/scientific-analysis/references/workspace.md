# Analysis workspace

Organize each research analysis as three top-level directories (unless specified otherwise). Keep every file inside one of them, with no scripts, figures, notebooks, logs, or data files loose at the top level.

```text
workdir/
├── code/
│   ├── compute_spectra.py
│   └── plot_spectra.py
├── data/
│   ├── spectra.npz
│   └── fits.npz
└── report/
    ├── fig/
    │   ├── spectra_ratio.png
    │   └── covariance.pdf
    ├── v1.html
    └── v2.pdf
```

- `code/` holds the scripts and notebooks that compute results and make plots.
- `data/` holds inputs, intermediate products, and final data products written by `code/`.
- `report/` holds every report version. All versions share `report/fig/`, which contains the figure files the reports use. Do not create per-version figure directories or figure directories elsewhere.

## Let the code evolve

Edit the scripts in `code/` in place as the analysis changes. Do not keep backward compatibility or the ability to regenerate earlier versions.

- Do not copy scripts into versioned variants such as `plot_v2.py` or `compute_old.py`.
- Do not add flags, branches, or shims that preserve old behavior. Delete code paths the current analysis no longer uses.
- Overwrite figures in `report/fig/` when a script reruns. Each delivered report already contains its figures, through embedding in HTML or compilation into PDF, so earlier versions stay readable. Use a new figure filename only when the new report shows the old and new figures side by side, or when an HTML report links to the figure file instead of embedding it.
- Do not record environment snapshots, commit hashes, or provenance metadata unless the user asks.

The report itself still states the configuration, selections, and inputs a reader needs to interpret the result.
