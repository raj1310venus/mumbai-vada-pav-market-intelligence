# Design decisions

1. **Separate rankings instead of one score.** Rating, price and evidence answer different questions. A combined score would hide which one drives a result and imply precision the data does not have.
2. **Benchmarks use grade A only.** Mixing old press prices with current menus would understate today's price. Other grades are shown for context.
3. **Evidence points count documentation.** A well-documented bad vendor and a poorly documented good vendor should be distinguishable from the data's quality, not its flavour.
4. **Source link and date on every change.** The change log lets a reviewer trace any number back to a page.
5. **No geocoding by guesswork.** Coordinates appear only where a listing states them; blanks are better than wrong points.
6. **Counts with uncertainty instead of a correlation.** With about 10 vendors per source, a correlation coefficient would be noise; Wilson intervals make the uncertainty visible.
7. **Phone numbers are not published.** The page only knows that a number exists.
8. **Static page.** Data is embedded at build time so the dashboard runs on GitHub Pages with no server.
9. **Tests encode the rules.** Evidence points, tiers, coordinate bounds and grade rules are checked on every push.
