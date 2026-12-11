"""Summarize cereal ratings and generate portfolio charts using Python's stdlib."""

import csv
import html
import math
import statistics
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "cereal_data.csv"
CHARTS = ROOT / "assets"


def load_cereals():
    with DATA.open(newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    for row in rows:
        for field, value in row.items():
            if field not in {"name", "mfr", "type"}:
                row[field] = float(value) if value else None
    return rows


def valid_value(row, field):
    value = row[field]
    return value is not None and value != -1


def pearson(rows, field, target="rating"):
    pairs = [
        (row[field], row[target])
        for row in rows
        if valid_value(row, field) and valid_value(row, target)
    ]
    xs, ys = zip(*pairs)
    mean_x, mean_y = statistics.mean(xs), statistics.mean(ys)
    numerator = sum((x - mean_x) * (y - mean_y) for x, y in pairs)
    denominator = math.sqrt(
        sum((x - mean_x) ** 2 for x in xs)
        * sum((y - mean_y) ** 2 for y in ys)
    )
    return len(pairs), numerator / denominator


def write_scatter(rows, field, filename):
    width, height = 760, 380
    left, right, top, bottom = 65, 24, 28, 54
    plot_width, plot_height = width - left - right, height - top - bottom
    x_max, y_min, y_max = 15, 15, 100
    n, correlation = pearson(rows, field)
    points = []
    for row in rows:
        if not valid_value(row, field):
            continue
        x = left + row[field] / x_max * plot_width
        y = top + (y_max - row["rating"]) / (y_max - y_min) * plot_height
        points.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4" fill="#176b52" '
            'fill-opacity=".72"><title>'
            f'{html.escape(row["name"])}: {field} {row[field]:g}, '
            f'rating {row["rating"]:.1f}</title></circle>'
        )

    y_ticks = [20, 40, 60, 80, 100]
    x_ticks = [0, 5, 10, 15]
    grid = []
    for tick in y_ticks:
        y = top + (y_max - tick) / (y_max - y_min) * plot_height
        grid.append(
            f'<line x1="{left}" y1="{y:.1f}" x2="{left + plot_width}" '
            f'y2="{y:.1f}" stroke="#dfe4dc"/>'
            f'<text x="{left - 10}" y="{y + 4:.1f}" text-anchor="end">{tick}</text>'
        )
    for tick in x_ticks:
        x = left + tick / x_max * plot_width
        grid.append(
            f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" '
            f'y2="{top + plot_height}" stroke="#e8ebe5"/>'
            f'<text x="{x:.1f}" y="{height - 24}" text-anchor="middle">{tick}</text>'
        )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">Cereal sugar and dataset rating</title>
<desc id="desc">Scatter plot of {n} cereals. Pearson correlation is {correlation:.3f}; higher sugar generally aligns with a lower supplied rating.</desc>
<style>text{{font:12px system-ui,sans-serif;fill:#64716c}} .axis{{font-size:13px;fill:#172521}}</style>
<rect width="{width}" height="{height}" rx="12" fill="#f2f4ed"/>
{''.join(grid)}
{''.join(points)}
<text class="axis" x="{left + plot_width / 2}" y="{height - 2}" text-anchor="middle">Sugar per serving (g)</text>
<text class="axis" transform="translate(16 {top + plot_height / 2}) rotate(-90)" text-anchor="middle">Dataset rating</text>
<text x="{width - right - 4}" y="{top + 17}" text-anchor="end">n = {n} · r = {correlation:.3f}</text>
</svg>'''
    (CHARTS / filename).write_text(svg, encoding="utf-8")


def write_top_rated(rows, filename):
    top_rows = sorted(rows, key=lambda row: row["rating"], reverse=True)[:5]
    width, height = 760, 260
    left, top, row_gap, bar_height = 230, 28, 44, 24
    max_rating = 100
    bars = []
    for index, row in enumerate(top_rows):
        y = top + index * row_gap
        bar_width = row["rating"] / max_rating * 425
        label = html.escape(row["name"])
        bars.append(
            f'<text x="{left - 12}" y="{y + 17}" text-anchor="end">{label}</text>'
            f'<rect x="{left}" y="{y}" width="{bar_width:.1f}" height="{bar_height}" '
            'rx="5" fill="#176b52"/>'
            f'<text x="{left + bar_width + 9:.1f}" y="{y + 17}">'
            f'{row["rating"]:.1f}</text>'
        )
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">
<title id="title">Five highest supplied cereal ratings</title>
<desc id="desc">{"; ".join(f'{row["name"]}, rating {row["rating"]:.1f}' for row in top_rows)}.</desc>
<style>text{{font:12px system-ui,sans-serif;fill:#43534a}}</style>
<rect width="{width}" height="{height}" rx="12" fill="#f2f4ed"/>
{''.join(bars)}
</svg>'''
    (CHARTS / filename).write_text(svg, encoding="utf-8")


def main():
    rows = load_cereals()
    CHARTS.mkdir(exist_ok=True)
    sugar_n, sugar_r = pearson(rows, "sugars")
    fiber_n, fiber_r = pearson(rows, "fiber")
    calories_n, calories_r = pearson(rows, "calories")
    top = max(rows, key=lambda row: row["rating"])

    print(f"Cereals: {len(rows)}")
    print(f"Mean supplied rating: {statistics.mean(r['rating'] for r in rows):.2f}")
    print(f"Sugar vs rating: n={sugar_n}, Pearson r={sugar_r:.3f}")
    print(f"Fiber vs rating: n={fiber_n}, Pearson r={fiber_r:.3f}")
    print(f"Calories vs rating: n={calories_n}, Pearson r={calories_r:.3f}")
    print(f"Highest supplied rating: {top['name']} ({top['rating']:.2f})")

    write_scatter(rows, "sugars", "cereal_sugar_rating.svg")
    write_top_rated(rows, "top_rated_cereals.svg")


if __name__ == "__main__":
    main()
