# Meena Advocates website

Responsive legal-practice website for **Adv. Ram Ratan Meena**, with **Adv. Sunil Meena**, serving Kota and Jaipur.

## Run locally

Requires Python 3. No package installation is needed.

```sh
python build.py
python -m http.server 8766 --bind 127.0.0.1 --directory dist
```

Open http://127.0.0.1:8766/ in your browser.

## Project structure

- `premium_home.py`: current homepage, Hindi/English content and inquiry interface.
- `dist/premium.css` and `dist/premium.js`: homepage styling, language selection, filters and inquiry interactions. These assets are edited directly and retained by the build.
- `legal_sections.py`: shared practice areas, commitments and court-reference content.
- `source/original.html`: source sections for the supporting pages.
- `build.py`: generates the nine HTML pages in `dist/`.
- `verify_content.py`: checks local links, assets and supporting-page content.
- `dist/`: deployable static website.

## Checks

```sh
python build.py
python verify_content.py
node --check dist/premium.js
node --check dist/app.js
```

Node.js is needed only for the optional JavaScript syntax checks.

## Deploy to Vercel

Import the `AbhishekGaur04/ADV` repository and use `main` as the production branch.
Keep the project Root Directory at the repository root (`.`), not `dist`.
The included `vercel.json` selects the static-site preset and serves the committed
`dist/` directory without an installation or build step. The homepage is
`dist/index.html`; the supporting pages and assets remain at their existing URLs.

After changing Python source, run `python build.py` and `python verify_content.py`,
then commit the updated source and generated `dist/` files together. A connected
Vercel project can deploy each push automatically. If an existing deployment still
returns 404, confirm the root directory and redeploy the latest `main` commit.

## Current integration status

The homepage remembers Hindi/English preference on the visitor's device. The inquiry panel currently offers browser-local topic guidance only. **Automated WhatsApp messaging is not connected**: the business number and provider configuration are still required. No inquiry messages are sent by this preview.

The hosting manifest preserves the existing deployment identity. Pushing to GitHub does not itself publish the website.

The Jaipur High Court photograph is an existing project asset attributed to LiveLaw in the website footer. Confirm image usage rights before public redistribution. The practice is independent of the court.
