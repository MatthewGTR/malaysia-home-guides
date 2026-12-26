# Regional property publications

Each publication has its own public origin, source repository and deployment. Readers can start on any homepage without visiting the GitHub Pages directory. The original directory remains a search tool. Its links take readers directly to the publications. Each previous regional bookmark forwards to the same article on its own site.

## Live publications

- [KL Street Report](https://kl-street-report.bronzeyak128.chatgpt.site/)
- [Selangor Neighbourhood Post](https://selangor-neighbourhood-post.bronzeyak128.chatgpt.site/)
- [Johor Property Dispatch](https://johor-property-dispatch.bronzeyak128.chatgpt.site/)
- [The Penang Ledger](https://the-penang-ledger.bronzeyak128.chatgpt.site/)
- [Northern Ground](https://northern-ground.bronzeyak128.chatgpt.site/)
- [Perak Land Journal](https://perak-land-journal.bronzeyak128.chatgpt.site/)
- [Southern Town Record](https://southern-town-record.bronzeyak128.chatgpt.site/)
- [East Coast Current](https://east-coast-current.bronzeyak128.chatgpt.site/)
- [Sabah & Labuan Signal](https://sabah-labuan-signal.bronzeyak128.chatgpt.site/)
- [Sarawak River Post](https://sarawak-river-post.bronzeyak128.chatgpt.site/)

## Updating a publication

This repository contains the editorial source and the legacy GitHub Pages entry points. Each deployed site has a self-contained static copy of its pages, photos and CSS. Pushing to GitHub alone updates the original directory and forwarding pages. Publish a changed regional site separately.

1. Update the content in `src/` and the relevant photos in `<region>/assets/`. Use the region keys in `src/origins.json`. Keep the article slug stable.
2. Run `python3 scripts/build.py` and `python3 scripts/validate.py`. The checker renders the original layout in temporary storage and checks the ten standalone builds, photo rights references, internal navigation and bookmark destinations.
3. Export only the relevant region to an empty directory outside this repository. For example, run `python3 scripts/standalone.py johor /tmp/johor-export`. Check the result with `python3 scripts/check_isolation.py /tmp/johor-export https://johor-property-dispatch.bronzeyak128.chatgpt.site`.
4. Publish the exported contents as the matching Site’s `dist/` after checking for any intervening edits in that project. Keep its existing project ID, public access and hosting configuration. Confirm publication before committing the updated sources, directory and forwards to GitHub.
5. When moving a publication to a custom domain, connect the domain first and update its HTTPS origin in `src/origins.json`. Rebuild and publish that edition and its forwards. The existing `noindex, follow` setting remains on these temporary addresses. Review indexing and sitemap configuration when moving to permanent domains.

The sponsor disclosure is retained on every regional page. Each site is static and uses local images. There are no listing submissions, accounts or payments.

## Content maintenance

- Edit `src/news.json` for publication names, homepage features and dated regional stories. Put the lead story first. Include source links for each article, distinguish claims from findings and check subsequent developments. Keep original slugs for previously published stories.
- Each edition is sponsored by Ursa Warrior Technology Sdn Bhd. Preserve this disclosure on every page.
- After building, run `python3 scripts/validate.py` to check links, disclosures and local pages.


- `src/regions.json` contains the 20 reported neighbourhood features. Preserve the existing guide paths for incoming links. Each source URL has one corresponding evidence label.
- `src/site.css` styles the regional directory only.
- The regional layout rules, palettes and responsive styles are in `src/editions.css`. Chart rendering lives in `scripts/market.py` and photography and insight charts in `scripts/art.py`.
- `scripts/regional_designs.py` maps local publications and their article paths. Each region retains a portable, independent copy of its stylesheet.
- The original illustration assets are unused. Build the regional sites with their local WebP photographs in place.
- `python3 scripts/build.py` regenerates the directory and old bookmark destinations. Commit updated source and generated output together.
- The preview uses `noindex, follow` intentionally. When migrating a region to its production domain, set its canonical URL, build its sitemap and remove the preview-only indexing directive after approval. Use hosting appropriate for the business and comply with the provider's policies.

## Editorial guidelines

Maintain genuinely distinct local content. Verify factual, regulatory and financial claims against reliable current sources before publication. Caption photographs by location. Avoid implying a regional scene shows a specific incident or a property available for sale. Do not invent listings, prices, testimonials, legal assurances, claims of independent third-party endorsement, affiliations or conversion metrics. Clearly identify material commercial relationships if publishing any promotional or sponsored content. Keep all internal marketing strategies and credentials out of this public repository.

The ordering in `src/news.json` sets the local news sequence. The KL, Southern and Sabah editions lead with the first new regional report. Indices 0 and 1 refer to the two news articles and 2 and 3 to the two neighbourhood features. Keep the lead, cover, headline and description aligned.

Maintain one photograph for each distinct report in the regional assets folder and src/photographs.json. Preserve author, source page, licence, caption and local WebP file. Display crops use CSS. Each article uses its photograph as its social preview. The new key identifies the feature in src/insights.json. Update that feature, calculation notes and the corresponding chart in scripts/art.py together.

Market articles and chart data are in src/market.json. Source workbooks are linked per story. Q3 2026 figures are preliminary. Update reporting periods, bylines, publication dates, numbers and analysis together.

Regional layouts and story selection live in scripts/editions.py and src/editions.css. Run python3 scripts/build.py followed by python3 scripts/validate.py to check links, the layouts for each edition and duplicate market copy.


## Story tools and discovery

- The directory search in `scripts/finder.py` runs in the browser. It builds a compact keyword index of the 162 stories and 23 Chinese editions at generation time.
- `scripts/reader.py` holds the deployed root URL for social previews. Standalone site exports replace this path with the matching origin from `src/origins.json`. Article sharing uses the current page URL. Cost and time examples run locally. Readers may save two comparison scenarios per site in browser storage and clear them on demand.
- `src/budgets.json` uses NAPIC transaction tables for the 16 markets, with the source URLs and table identifiers attached to each. The three rows represent Q3 2025, Q2 2026 and preliminary Q3 2026 in that order. Each row contains ten consecutive RM100,000 bands followed by the count over RM1 million. The corresponding plots entry gives the number of vacant residential plots at all prices. Reconcile both tables before updating the series and article text together.
- `scripts/budgets.py` derives lower and upper bounds for the number of transactions after excluding plots. These limits cannot establish the condition or availability of any home.


## Local editions and languages

- `src/reports.json` contains the 12 new reports. Each includes evidence links, reporting periods, local context, a comparison table, a Chinese column and a Bahasa Malaysia summary. Update the matching visual in `scripts/desks.py` when underlying figures change. The Kuching rent feature in `src/regions.json` uses the same language options.
- The 10 features in `src/insights.json` also have Chinese editions. Each Chinese version has a static address under `zh/`, a dedicated title and sharing description, and the same source trail and local photograph as the English version.
- `src/actions.json` holds two reader takeaways for each of the 100 market stories. `src/services.json` and `src/rents.json` supply utility and housing links. Check all dated information with its original agency before a refresh.
- `scripts/desks.py` generates edition and local RSS feeds, regional calculators and reading lists. Update the issue date in the feeds and article template when publishing new material. The feed identifier and on-device revision badge reflect changes to the story. Keep each area's feed number stable.
- The budget examples, saved stories and feed controls use `src/desks.js`. Reader preferences stay in browser storage. These tools do not register email addresses, trigger messages, track visitors or request credentials.

## Reader policies and privacy controls

Each edition has six root pages generated by scripts/policies.py. The footer links to its privacy and cookie policies, terms, regional disclaimer, editorial standards and contact options. The directory uses an independent notice for its own GitHub Pages search. The general editorial contact is unchanged.

- src/privacy.js gates the optional storage in src/desks.js. One dated decision is remembered separately in each publication for 180 days. The banner does not enable third-party analytics, advertising or tracking. The consent choice is local to the current browser and site.
- Visitors can decline, dismiss without deciding, revise their choice and clear saved data. Before consent, saves exist only on the current page. Earlier records stay out of use until opt-in. Withdrawal and expiry clear the optional records.
- Run `node scripts/check_privacy.cjs`, `python3 scripts/build.py` and `python3 scripts/validate.py` before publishing. Include the same tests when adding storage, analytics or third-party embeds. Review the notices whenever services, inboxes, domains or actual data handling change.
