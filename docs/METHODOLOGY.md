# Methodology

## Question
Which Mumbai localities and vendors deserve attention for a new vada pav outlet, and how well is each supported by evidence?

## Collection
1. Started from a 78-record vendor workbook compiled from public listings, food guides and press, plus a first-pass workbook used for early prices and menus.
2. A verification pass (25 Oct 2026) re-checked addresses, ratings with review counts, classic prices and coordinates for the most-reviewed vendors. Every changed value is in `data/processed/change_log.csv` with old value, new value, source URL and date.
3. Coordinates are recorded only where a listing states them. No geocoding was possible (the geocoder was unreachable), so 58 records have none.

## Price grades
| Grade | Meaning | Used for benchmarks |
|---|---|---|
| A | Current delivery or ordering platform menu | Yes |
| B | Recent in-store price quoted by a reviewer or article | Context only |
| C | 2026 guide or press price | Context only |
| D | Older than 2026 | Context only |

Platform prices tend to run above street prices, so they are an upper-end reference.

## Evidence points (0–7)
One point each for: address confirmed or refined; rating with a review count; rating from a named platform; recent classic price (grades A–C); current platform price (grade A); valid coordinates; two or more sources. Tiers: Strong 5–7, Moderate 3–4, Thin 0–2. This measures documentation, not quality. A test checks the points equal the sum of the seven flags.

## Research queue score
+3 no recent classic price, +3 address conflict, +3 status flag (closure, demolition), +1 no coordinates, +1 address unconfirmed, +3 for 1,000+ reviews or +2 for 100+ reviews. Higher means check this record sooner.

## Ratings
Kept per platform and never pooled, because platforms use different audiences and rules.

## Opening hours
`src/parse_hours.py` reads the free-text hours, takes the first opening and last closing time, and applies logged manual overrides where listings disagree. Weekday hours are assumed.

## Combos and pairing
Counts how many independent sources show each pairing (vendor guide, platform menus, editorial mentions, event sources). With so few menus, no correlation coefficient is computed; Wilson 95% ranges show the uncertainty. Suitability scores for events are the author's judgement.

## Tools
Python (pandas), Excel (openpyxl with live formulas, recalculated in LibreOffice), HTML, JavaScript and Chart.js for the dashboard, pytest and GitHub Actions for checks.
