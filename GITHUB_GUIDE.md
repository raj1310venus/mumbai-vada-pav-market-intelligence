# Turning this into a GitHub project that impresses employers

Prepared for Rajkumar Thakur, who is looking for BI, data and analytics roles in Canada. The repo folder is `mumbai-vada-pav-market-intelligence/`.

## 1. What hiring managers look for in a data project

Reviewers spend about two minutes on a repo. They look for:
1. **A clear business question** in the first screen of the README, not a list of tools.
2. **Proof you can work with messy data**: sources, a change log, tests, stated limits.
3. **Reproducibility**: someone can clone it and run it.
4. **Communication**: findings in plain words, with the caveats.
5. **Judgement**: why you chose a method, and what you refused to claim.

This project is strong on 2, 4 and 5 already: separate rankings, grade-A-only benchmarks, a source-linked change log, charts that say what to decide, and honest limits. Your README leads with those.

## 2. What is already in the repo

| File or folder | Why it helps |
|---|---|
| `README.md` | Question, findings with numbers, skills table, how to run, limits, licence |
| `data/processed/*.csv` | Clean, source-linked data (business phone numbers removed) |
| `src/` | Hours parser and a build script that turns the CSVs into the dashboard |
| `tests/` | 18 checks: unique IDs, evidence points equal the sum of flags, coordinates inside Mumbai, grade rules, no phone numbers published |
| `.github/workflows/ci.yml` | Runs the tests on every push and shows a green badge |
| `docs/` | `index.html` is the live dashboard; METHODOLOGY, LIMITATIONS, DECISIONS and DATA_DICTIONARY are the written case study |

The tests already found a real gap: 51 of 95 rating rows have no source link. It is documented in LIMITATIONS instead of hidden, which employers read as maturity.

## 3. Publish it (about 20 minutes)

1. On github.com click **New repository**. Name it `mumbai-vada-pav-market-intelligence`, set it **Public**, and do not add a README (you already have one).
2. In the repo folder on your computer:
   ```bash
   git init
   git add .
   git commit -m "Initial release: dataset, tests and dashboard"
   git branch -M main
   git remote add origin https://github.com/YOUR-USERNAME/mumbai-vada-pav-market-intelligence.git
   git push -u origin main
   ```
3. **Turn on the live page:** Settings, Pages, Source "Deploy from a branch", Branch `main`, folder `/docs`, Save. After a minute your dashboard is at `https://YOUR-USERNAME.github.io/mumbai-vada-pav-market-intelligence/`.
4. **Replace the placeholders** in `README.md`: `YOUR-USERNAME` (three places) and `YOUR-PROFILE` (your LinkedIn address). Commit and push.
5. **Repo About box** (gear icon next to About): one sentence ("Source-linked dataset and dashboard of 78 Mumbai vada pav outlets"), the Pages link as the website, and topics: `data-analysis`, `business-intelligence`, `dashboard`, `python`, `pandas`, `data-quality`, `chartjs`, `mumbai`.
6. **Add a screenshot**: open the live page, capture the Answers and Vendor comparison tabs (about 1400 px wide), save as `docs/img/dashboard.png`, and replace the HTML comment in the README with `![Dashboard](docs/img/dashboard.png)`. I could not capture charts from here because the chart library needs the internet.
7. **Pin the repo** on your GitHub profile and add a **Release** named `v1.0`.
8. Check the green **CI** badge after your first push. If the build step fails because of line endings on Windows, run `python src/build_dashboard.py`, commit `docs/index.html`, and push again.

## 4. Make it more impressive (in priority order)

1. **Record a 60-second walkthrough GIF** of the live page and put it at the top of the README. A short demo gets more views than any text.
2. **Write a one-page case study** (LinkedIn article or `docs/CASE_STUDY.md`): problem, approach, three findings, what you would do next, what surprised you. Reuse the "Key findings" section.
3. **Add a Tableau or Power BI version** of two pages from `vendors.csv`. You have Tableau experience, and employers hiring for BI want to see the tools in their job descriptions. Link it from the README.
4. **Load the CSVs into SQL** (SQLite or PostgreSQL) with a `schema.sql` and five analysis queries in `sql/`. SQL is the most common requirement in analyst postings.
5. **Fill the biggest data gap**: source Instagram, Facebook and Google profile links for the 78 vendors using the CSV from the Digital tab. Commit the results with the change log style you already use.
6. **Replace example costs** in the break-even calculator with real quotes from two suppliers and one landlord, and cite them.
7. **Commit in small steps from here on**, with clear messages ("Add price grade tests", "Fix Ghatkopar address conflict"). A real commit history looks better than one large upload.

## 5. Describing it on your resume and LinkedIn

Use numbers that are true for this repo.

**Resume bullets (pick two or three):**
- Built a source-linked dataset of 78 Mumbai food outlets and a 13-page interactive dashboard (Python, pandas, JavaScript, Chart.js) published on GitHub Pages.
- Designed an evidence-scoring method (0–7) and a price-grading scheme (A–D) so benchmarks use only current platform prices; documented every changed value with source and date.
- Wrote 18 automated data-quality tests (pytest, GitHub Actions) that caught a source-link gap affecting 51 of 95 rating rows, and documented it as a limitation.
- Turned analysis into decisions: each chart states its axes, result and the decision it supports; added break-even, combo-pricing and event-quote calculators.

**LinkedIn post (edit to your voice):**
> I built an open dataset and dashboard on 78 Mumbai vada pav outlets to ask: where should a new vendor open, and how sure can we be? The most useful lesson was about what not to claim. Locality counts show where I looked, not market share, and only 6 current classic prices were available, so the price benchmark is a rough guide. Code, data, tests and the live dashboard are on GitHub: [link]. Feedback welcome.

**Interview talking points (be ready for these):**
- *Why not one combined score?* The three measures answer different questions and a blend would hide the driver (DECISIONS #1).
- *What is the biggest weakness?* Small samples and missing source links on older ratings; how you would fix it (roadmap).
- *What did the tests find?* The 51 unlinked rating rows.
- *What would you do with a bigger budget?* Footfall counts, rent quotes, a real survey of customers.

## 6. Be upfront about how it was built

The research, code and writing were done with AI assistance (Claude). The README says so. Employers care less about that than about whether **you can explain every part**. Before sharing the link, read `docs/DECISIONS.md` and `src/*.py`, run the tests yourself, and be ready to explain the evidence score, the price grades and one test. If you cannot explain a piece, simplify or remove it.

## 7. Checks before you share

- [ ] Placeholders replaced; links work in a private browser window.
- [ ] Live page opens and all tabs load; downloads work.
- [ ] No personal data: the repo omits business phone numbers; do not add any others.
- [ ] Sources: you collected facts from public pages. Do not copy long text or photos from them. Keep the "verify before relying" wording.
- [ ] Your name and contact details are only the ones you want public.
- [ ] No passwords, keys or private files in the folder (`.gitignore` already skips `.env`).

## 8. Honest limits to keep in view

The dataset cannot say where a stall would sell best (no footfall, rent or sales). Do not present it as demand analysis; present it as a transparent research base with a clear plan to improve it. That framing is what makes it credible.
