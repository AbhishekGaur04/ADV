# Meena Advocates website

A Vite multipage website for Adv. Ram Ratan Meena and Adv. Sunil Meena.
The existing Hindi/English homepage, practice filters, court reference and supporting pages are preserved.

## Run locally

Requires Node.js 20.19+ or 22.12+ (Node 22 LTS recommended).
From the parent `sunil` folder:

```powershell
cd .\meena-advocates
npm install
npm run dev
```

Open http://127.0.0.1:5173. Keep the terminal open; stop with Ctrl+C.
Source edits update through Vite. `start.cmd` also runs the dev command.
If the port is occupied, use `npm run dev -- --port 5174`.
For a phone on the same Wi-Fi, run `npm run dev -- --host 0.0.0.0` and
open the displayed network URL on the phone.

## Production build

```powershell
npm ci
npm run check
npm run build
npm run preview
```

Open http://127.0.0.1:4173. The preview serves the production build.
`npm ci` installs the exact versions in package-lock.json.
There is no Python dependency for development, builds or deployment.

## Source layout

- Root `*.html`: nine editable page entry points.
- `premium.css`, `premium.js`: homepage appearance and interactions.
- `styles.css`, `app.js`: supporting pages.
- `assets/`: court photo and site mark.
- `vite.config.js`: automatically discovers HTML entries; preserves multipage routing.
- `dist/`: generated production output; do not edit or commit it.
- `build.py`, `premium_home.py`, `legal_sections.py`, `source/`: optional legacy Python templates.
  Running `python build.py` overwrites root HTML from these templates; use only deliberately.
- `run.py`: optional Python wrapper that runs the npm production build then serves it.

## Vercel

Import `AbhishekGaur04/ADV`, branch `main`:

| Setting | Value |
| --- | --- |
| Root Directory | Repository root (blank), not meena-advocates or dist |
| Framework | Vite |
| Install Command | npm ci |
| Build Command | npm run build |
| Output Directory | dist |

These commands are also set in vercel.json. Redeploy the latest commit after migration.
The source index.html is now at the repository root; Vite generates dist/index.html.
Every existing .html route is built automatically. No catch-all rewrite is needed.
Unknown paths should return 404 instead of the homepage.
Verify /, /practice.html, /resources.html and /consultation.html?matter=Criminal%20matters
by opening directly and refreshing. Check scripts, styles and images on the deployment
URL and any custom domain, on desktop and mobile browsers.

## Additional checks

After npm run build, optional Python checks:

```powershell
python verify_content.py
python -m unittest test_local_server.py
```

## Integration status

Language preference stays on the visitor's device. The inquiry panel provides local
information only; automated WhatsApp messaging awaits the business number and provider setup.
Google Fonts uses the internet, with system font fallbacks. The court photograph is
credited to LiveLaw; the practice is independent of the court.
