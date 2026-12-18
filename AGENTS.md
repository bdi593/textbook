# AGENTS.md

This repository is a work-in-progress online textbook for **BDI 199/593: Advanced Analytics Applications in Business**. The content is organized around business analytics case studies for undergraduate and graduate learners.

:::{important} Primary authoring stack
This project uses **Jupyter Book v2** with **MyST Markdown**. When editing prose content, prefer valid MyST syntax and patterns that fit the existing book structure in `myst.yml`.
:::

## Repository structure

- `myst.yml` defines the book metadata and table of contents.
- `requirements.txt` pins the Python packages that every notebook runs with.
- `content/` contains the textbook chapters, case studies, notebooks, and supporting markdown pages.
- Most folders inside `content/` represent a **case study**.
- Case study folders typically include:
  - a case overview markdown file
  - one or more teaching notebooks (`.ipynb`)
  - optional supporting markdown files, images, or data assets

:::{tip} Case-study convention
For new case-study folders, include a clear overview page, preferably named `case-overview.md`, unless an existing folder already uses a different filename that is referenced in `myst.yml`.
:::

## Content authoring guidance

- Keep the **case study** as the central organizing unit.
- Write for advanced business analytics learners and connect methods to realistic business questions.
- Prefer clear section headings, short paragraphs, and instructional scaffolding.
- Use **MyST directives** to highlight teaching moments, caveats, and optional enrichment.

Named admonitions commonly used in this project include:

- `{note}`
- `{attention}`
- `{important}`
- `{caution}`
- `{hint}`
- `{warning}`
- `{seealso}`
- `{danger}`
- `{tip}`
- `{error}`

Example:

:::{tip} Teaching emphasis

Use admonitions to call out practical advice, conceptual reminders, warnings about mistakes, and links to related ideas. Add blank lines before and after the directive for readability, and add lines between the directive and its content to visually separate it from the surrounding text.

:::

## Editing expectations

- Preserve existing paths referenced by `myst.yml`, or update `myst.yml` in the same change if files are renamed or added to the table of contents.
- Keep filenames, headings, and navigation consistent with the surrounding case-study materials.
- Prefer minimal, focused edits that align with the existing instructional style.
- When adding a new case study, add both:
  - the case-study folder content
  - the corresponding entry in `myst.yml`

:::{caution} Build note
The standard validation command is `jupyter-book build --html` from the repository root. In restricted environments, the build may fail if the MyST template API cannot be reached.
:::

## Notebook guidance

- Re-run a notebook top to bottom in the pinned environment before committing it. The book build does not execute notebooks, so the saved outputs are what readers see.
- Every notebook states the Python and package versions its outputs came from. Right after the setup (imports) cell, add a markdown cell and a code cell like the ones below, and list every package from `requirements.txt` that the notebook imports or relies on: for example, `pyarrow` for `pd.read_parquet()` or `.to_pandas()`, `statsmodels` for `trendline="ols"`, and `en_core_web_sm` for `spacy.load()`. Print versions only in this cell, not with ad-hoc `__version__` prints.

  > The cell below prints the Python and package versions used to produce the outputs on this page. If you run the notebook with different versions, some numbers may differ slightly.

  ```python
  import sys
  from importlib.metadata import version

  print(f"{'Python':<16}{sys.version.split()[0]}")
  for package in ["pandas", "numpy", "plotly", "scikit-learn", "xgboost"]:
      print(f"{package:<16}{version(package)}")
  ```

- Every interpretation, takeaway, and summary cell must match the output it describes. Check them again after any re-run.
- Do not commit saved errors, local file paths in outputs, or widget outputs.
- Keep each notebook under 5 MB. Plotly histograms and box plots store every input row, so aggregate large data first (for example, `value_counts()` or `np.histogram()` followed by `px.bar()`).
- Run `python .github/scripts/check_notebooks.py` before opening a pull request.
- Load data from the `bdi593/datasets` repository with `https://raw.githubusercontent.com/bdi593/datasets/main/<path>`. Parquet files there are stored in Git LFS, so use `https://media.githubusercontent.com/media/bdi593/datasets/main/<path>` for them.

## Plotting guidance

When using **Plotly** (including Plotly Express), always use the `"simple_white"` template so the visual style is consistent across the textbook.

Two equivalent ways to apply it:

1. Set it once near the top of the notebook (preferred for notebooks with many plots):

   ```python
   import plotly.io as pio

   pio.templates.default = "simple_white"
   ```

2. Pass it explicitly on each call:

   ```python
   import plotly.express as px

   px.bar(df, x="category", y="value", template="simple_white")
   ```

:::{tip} Horizontal bar charts
Horizontal bar charts (`px.bar(..., orientation="h")`) often have many categories on the y-axis. Set an explicit `height=` (e.g., `height=600` or larger, depending on the number of categories) so each bar remains readable.
:::
