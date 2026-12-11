# Jimmy Bares — Data Analytics Portfolio

A lightweight, responsive portfolio site highlighting selected Python, pandas, and SQL learning exercises. The projects are described accurately as coursework/practice—not professional engagements—and example datasets are labeled as illustrative.

## Contents

- `index.html` — accessible, responsive portfolio with project summaries, code explanations, and an inline illustrative chart.
- `examples/pandas_series.py` — pandas Series and DataFrame practice.
- `examples/inventory_summary.py` — dictionary updates and descriptive summaries.
- `examples/weekly_incident_counts.sql` — SQL date bucketing and aggregation exercise.
- `examples/cereal_analysis.py` — reproducible cereal rating analysis and SVG chart generation.
- `data/cereal_data.csv` — 77 records converted from the uploaded cereal workbook; see `data/README.md` for limitations.

## Preview locally

Open `index.html` in a browser. The site has no build step or external runtime dependencies. The cereal analysis and inventory example require only Python 3:

```sh
python examples/cereal_analysis.py
python examples/inventory_summary.py
```

The pandas example requires Python 3 and pandas:

```sh
python -m pip install pandas
python examples/pandas_series.py
```

The SQL example uses a table referenced in the original exercise. The dataset itself was not in the uploaded archive, and the query may need syntax changes for a different SQL engine.

## Publish with GitHub Pages

The included GitHub Actions workflow deploys the site on pushes to `main`. If Pages is not enabled automatically, open **Settings → Pages** and choose **GitHub Actions** as the build and deployment source. The shareable site URL is:

`https://jimmybares.github.io/jimmy-bares-data-analytics-portfolio/`

The uploaded archive also contained notebooks and answer documents; this site uses a curated set of examples rather than publishing every original file.
