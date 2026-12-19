# Mumbai Vada Pav Market Intelligence

[![CI](https://github.com/YOUR-USERNAME/mumbai-vada-pav-market-intelligence/actions/workflows/ci.yml/badge.svg)](https://github.com/YOUR-USERNAME/mumbai-vada-pav-market-intelligence/actions)

An open, source-linked dataset and interactive dashboard on **78 Mumbai vada pav outlets**, built to answer one practical question: *where would a new vendor have the best chance, and how sure can we be?*

**[Live dashboard](https://YOUR-USERNAME.github.io/mumbai-vada-pav-market-intelligence/)** · [Methodology](docs/METHODOLOGY.md) · [Data dictionary](docs/DATA_DICTIONARY.md) · [Limitations](docs/LIMITATIONS.md) · [Design decisions](docs/DECISIONS.md)

<!-- Add a screenshot or short GIF here: docs/img/dashboard.png -->

## What this project shows

| Skill | Where to look |
|---|---|
| Messy data collection and cleaning | `data/processed/`, `data/processed/change_log.csv` (every changed value, old and new, with source) |
| Data-quality thinking | `tests/` (18 automated checks), `docs/DECISIONS.md` |
| Careful analysis | Separate rating, price and evidence rankings; benchmarks use current platform prices only |
| Python and reproducible builds | `src/` (hours parser, dashboard builder) |
| Dashboard design and communication | `docs/index.html`: every chart states its X axis, Y axis, result and the decision it supports |
| Honest limits | Coverage is not market share; ratings from different platforms are never pooled |

## Key findings (snapshot 25 Oct 2026)

- **78** outlet records in **57** locality labels. Locality counts show research coverage, not market share.
- **Evidence quality is thin:** 10 records are strongly documented, 21 moderately, 47 thinly.
- **Classic vada pav price:** current delivery-platform (grade A) prices run **₹24–35, median ₹29**, from only 6 observations, so a rough guide.
- **Coordinates:** 20 outlets have sourced coordinates; 7 address conflicts between sources remain open.
- **Opening hours:** listed for 56 outlets; mean opening time 09:59, median 09:00.
- **Digital presence:** 2 of 78 records have an official website; Instagram, Facebook and WhatsApp were not captured (a research gap, not proof of absence).

## Dashboard pages

Answers · Market overview · Vendor comparison · Where to open · Break-even · Price and menu · Opening hours · Digital and events · Brand and digital plan · Combos and pairing · Map and locality · Data quality and research queue · Data downloads.

## Run it

```bash
git clone https://github.com/YOUR-USERNAME/mumbai-vada-pav-market-intelligence.git
cd mumbai-vada-pav-market-intelligence
pip install -r requirements.txt
python src/parse_hours.py        # parse opening hours
python src/build_dashboard.py    # write docs/index.html
pytest                           # run the data-quality checks
```

Open `docs/index.html` in a browser. The charts load Chart.js 4.4.1 from a CDN, so they need an internet connection.

## Repository layout

```
data/processed/   vendors, ratings, price observations, coordinates, change log (CSV)
data/Mumbai_Vada_Pav_Dashboard.xlsx   formula-driven workbook behind the dashboard
src/              parse_hours.py, build_dashboard.py
dashboard/        template.html (data injected at build time)
docs/             index.html (GitHub Pages) and written documentation
tests/            data-quality and build tests
```

## Method in brief

- Each price carries a grade: **A** current platform menu, **B** recent in-store price quoted by a reviewer, **C** 2026 guide or press price, **D** older. Benchmarks use grade A only.
- **Evidence points (0–7)** count what is documented about a record: address, rating with count, named platform, recent and current prices, coordinates, two or more sources. They measure documentation, not food quality.
- Rating, price and evidence are ranked **separately**; there is no combined score until the data can justify one.

## Roadmap

- Add the script that generates the Excel workbook so every file is reproducible.
- Add sourced Instagram, Facebook and Google profile links for all 78 records.
- Add a map view with Leaflet once more coordinates are sourced.
- Replace example costs with measured supplier and rent quotes.

## Limitations

Small samples, delivery-platform prices that run above street prices, ratings from different platforms, and 51 older rating rows with no source link. Footfall, rent and sales are not in the data, so the dashboard cannot say where a stall would sell best. See [docs/LIMITATIONS.md](docs/LIMITATIONS.md).

## Data sources and ethics

Facts (names, addresses, prices, ratings, hours) were collected by hand from publicly viewable listings, guides and press, with source links kept per observation. No personal data is included: business phone numbers are not published here. This is independent research, not affiliated with any vendor or platform. Verify before relying on any record.

<img width="1650" height="930" alt="classic_price_benchmark" src="https://github.com/user-attachments/assets/2b0c64eb-be9c-44fd-b4b7-21d347497d3b" />

<img width="1650" height="930" alt="combo_pairing" src="https://github.com/user-attachments/assets/b41c928a-1261-4089-9a7c-6a15e2c7d537" />

<img width="1904" height="1204" alt="dashboard_answers" src="https://github.com/user-attachments/assets/083e0be6-d169-42d1-b664-c0961bc967b8" />

<img width="1904" height="1204" alt="dashboard_hours" src="https://github.com/user-attachments/assets/6b113a20-b6e3-489a-936e-147337c663e1" />

<img width="1904" height="1204" alt="dashboard_pair" src="https://github.com/user-attachments/assets/d28cf851-83ee-4652-b6a1-d986f594a2d0" />

<img width="1904" height="1204" alt="dashboard_quality" src="https://github.com/user-attachments/assets/b3d2ba20-af53-43f2-8650-89fcb1fb54e9" />

<img width="1650" height="930" alt="digital_presence" src="https://github.com/user-attachments/assets/54e97088-fc43-4175-9159-ccb1d2092afb" />

<img width="1650" height="930" alt="evidence_tiers" src="https://github.com/user-attachments/assets/1d39615d-7f99-4b65-9bd4-1327eaaaa068" />

<img width="1650" height="930" alt="field_completeness" src="https://github.com/user-attachments/assets/62e9e4d3-a0b3-44f9-981f-443dbbf83986" />

<img width="1650" height="930" alt="opening_time" src="https://github.com/user-attachments/assets/0ffad9fd-651e-4ff8-9d0d-88da1ee6ab72" />

<img width="1650" height="930" alt="research_coverage_by_locality" src="https://github.com/user-attachments/assets/52ce4564-4ae5-455c-ba00-574e6452fefe" />









https://github.com/user-attachments/assets/d0111174-4825-4220-8c71-80805f64f988




## Licence

Code: MIT. Data and documentation: CC BY 4.0. See [LICENSE](LICENSE). If you reuse the data, credit this repository and check the original sources.

## Author

Rajkumar Thakur · [LinkedIn](https://www.linkedin.com/in/YOUR-PROFILE) · Built with AI assistance (Claude) for research, code and writing; all data choices and checks are documented so they can be reviewed.
