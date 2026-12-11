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

## Current integration status

The homepage remembers Hindi/English preference on the visitor's device. The inquiry assistant currently offers browser-local topic guidance only. **Automated WhatsApp messaging is not connected**: the business number and provider configuration are still required. No inquiry messages are sent by this preview.

The `.openai/hosting.json` file preserves the existing Sites project identity. Pushing to GitHub does not itself publish the website.

The Jaipur High Court photograph is an existing project asset attributed to LiveLaw in the website footer. Confirm image usage rights before public redistribution. The practice is independent of the court.
