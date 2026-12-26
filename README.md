# Malaysia Property Press

A static, no-tracking editorial preview for 10 Malaysian regions. Each region is self-contained with its own homepage, guides and assets so it can be migrated independently to a custom domain. The public site uses neutral editorial branding, with sponsorship disclosure: Ursa Warrior Technology Sdn Bhd. It does not support listings, lead collection, account creation, payments or other business transactions.

## Preview publishing

GitHub Pages: select **Settings → Pages → Deploy from a branch → main / (root)**.

## Regional URLs

Each site is served from one directory (e.g. `/kuala-lumpur/` or `/johor/`). The root directory lists all 10 regions.

## Content maintenance

- Edit `src/news.json` for publication names, homepage features and dated regional stories. Put the lead story first. Include source links for each article, distinguish claims from findings and check subsequent developments. Keep original slugs for previously published stories.
- Each edition is sponsored by Ursa Warrior Technology Sdn Bhd. Preserve this disclosure on every page.
- After building, run `python3 scripts/validate.py` to check links, disclosures and local pages.


- `src/regions.json` contains the 20 reported neighbourhood features. Preserve the existing guide paths for incoming links. Each source URL has one corresponding evidence label.
- `src/site.css` styles the regional directory only.
- The regional layout rules, palettes and responsive styles are in `src/editions.css`. Chart rendering lives in `scripts/market.py` and photography and insight charts in `scripts/art.py`.
- `scripts/regional_designs.py` maps local publications and their article paths. Each region retains a portable, independent copy of its stylesheet.
- The original illustration assets are unused. Build the regional sites with their local WebP photographs in place.
- `python3 scripts/build.py` regenerates the portable regional output at the repository root. Commit updated source and generated output together.
- The preview uses `noindex, follow` intentionally. When migrating a region to its production domain, set its canonical URL, build its sitemap and remove the preview-only indexing directive after approval. Use hosting appropriate for the business and comply with the provider's policies.

## Editorial guidelines

Maintain genuinely distinct local content. Verify factual, regulatory and financial claims against reliable current sources before publication. Caption photographs by location. Avoid implying a regional scene shows a specific incident or a property available for sale. Do not invent listings, prices, testimonials, legal assurances, claims of independent third-party endorsement, affiliations or conversion metrics. Clearly identify material commercial relationships if publishing any promotional or sponsored content. Keep all internal marketing strategies and credentials out of this public repository.

Use the order in each entry of `src/news.json` to select the lead and three supporting stories. Indices 0 and 1 refer to the two news articles and 2 and 3 to the two neighbourhood features. Keep the lead, cover, headline and description aligned.

Maintain the 15 article photographs per region in the regional assets folder and src/photographs.json. Preserve author, source page, licence, caption and local WebP file. Display crops use CSS. Each article uses its photograph as its social preview. The new key identifies the feature in src/insights.json. Update that feature, calculation notes and the corresponding chart in scripts/art.py together.

Market articles and chart data are in src/market.json. Source workbooks are linked per story. Q3 2026 figures are preliminary. Update reporting periods, bylines, publication dates, numbers and analysis together.

Regional layouts and story selection live in scripts/editions.py and src/editions.css. Run python3 scripts/build.py followed by python3 scripts/validate.py to check links, the 15 article layouts per region and duplicate market copy.


## Story tools and discovery

- The directory search in `scripts/finder.py` runs in the browser. It builds a compact keyword index of the 150 articles at generation time.
- `scripts/reader.py` holds the deployed root URL for social previews. Update this for a domain move. Article sharing uses the current page URL. Cost and time examples run locally and discard entered amounts on reload.
- `src/budgets.json` uses NAPIC transaction tables for the 16 markets, with the source URLs and table identifiers attached to each. The three rows represent Q3 2025, Q2 2026 and preliminary Q3 2026 in that order. Each row contains ten consecutive RM100,000 bands followed by the count over RM1 million. The corresponding plots entry gives the number of vacant residential plots at all prices. Reconcile both tables before updating the series and article text together.
- `scripts/budgets.py` derives lower and upper bounds for the number of transactions after excluding plots. These limits cannot establish the condition or availability of any home.
