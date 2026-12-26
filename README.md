# Malaysia Home Guide — Regional Editorial Network

A static, no-tracking editorial preview for 10 Malaysian regions. Each region is self-contained with its own homepage, guides and assets so it can be migrated independently to a custom domain. The public site uses neutral editorial branding, with publisher disclosure: Ursa Warrior Technology Sdn Bhd. It does not support listings, lead collection, account creation, payments or other business transactions.

## Preview publishing

GitHub Pages: select **Settings → Pages → Deploy from a branch → main / (root)**.

## Regional URLs

Each site is served from one directory (e.g. `/kuala-lumpur/` or `/johor/`). The root directory lists all 10 regions.

## Content maintenance

- `src/regions.json` is the single source of region-specific public article and homepage content.
- `src/site.css` styles the regional directory only.
- `src/regional-base.css` contains common accessible layout primitives; `src/themes/<region-slug>.css` contains the individual region-specific visual identity.
- `scripts/regional_designs.py` defines the separate homepage structures and editorial mastheads. Each region retains a portable, independent copy of its stylesheet.
- `src/images/<region-slug>.jpg` is an AI-generated editorial illustration; none depicts a real available property.
- `python3 scripts/build.py` regenerates the portable regional output at the repository root. Commit updated source and generated output together.
- The preview uses `noindex, follow` intentionally. When migrating a region to its production domain, set its canonical URL, build its sitemap and remove the preview-only indexing directive after approval. Use hosting appropriate for the business and comply with the provider's policies.

## Editorial guidelines

Maintain genuinely distinct local content. Verify factual, regulatory and financial claims against reliable current sources before publication. Keep images clearly labeled as illustrations. Do not invent listings, prices, testimonials, legal assurances, claims of independent third-party endorsement, affiliations or conversion metrics. Clearly identify material commercial relationships if publishing any promotional or sponsored content. Keep all internal marketing strategies and credentials out of this public repository.
