# Meena Advocates website

Responsive legal-practice website for **Adv. Ram Ratan Meena**, with **Adv. Sunil Meena**, serving Kota and Jaipur.

## Run locally

The ready-to-run website is plain HTML, CSS and JavaScript in `dist/`.
There is no login, account requirement or visitor access list in the local website.
Serve it directly from the project folder:

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open http://localhost:8000. On Windows, `./start.cmd` runs the same server.
Edit the files inside `dist/` and refresh the browser to see changes. No build or
package installation is required. Keep the terminal open and stop with **Ctrl+C**.

### Optional: regenerate pages from the Python templates

Requires Python 3.9 or later. No packages, hosting account, Node.js or Vercel setup are needed.

```sh
python run.py
```

Open http://127.0.0.1:8000/ in your browser. The command builds all pages, checks
their content and links, then starts the server. Keep the terminal open; stop it
with **Ctrl+C**. Restart after editing Python source. Refresh after CSS/JS edits.

Windows PowerShell, from any directory:

```powershell
cd "C:\Users\pulki\OneDrive\Documents\ChatGPT\sunil\meena-advocates"
py -3 run.py
```

On macOS/Linux, use `python3 run.py`. Absolute paths to `run.py` also work from any directory.
Regenerating overwrites generated HTML in `dist/`, so keep permanent HTML changes
in the Python templates if you use this optional workflow.

If port 8000 is occupied, use `python run.py --port 8001`. Build and check without
starting a server with `python run.py --check`.

### Open on a phone on the same Wi-Fi

```sh
python run.py --host 0.0.0.0 --port 8000
```

Find the computer's local IPv4 address with `ipconfig` on Windows. On the phone,
open `http://<that-address>:8000/`. Keep both devices on the same Wi-Fi and allow
Python on your private network if Windows asks. `localhost` on the phone refers
to the phone, not the computer. This is a local development server, not public hosting.

The pages, scripts, styles and court photograph are served locally. Google Fonts
requires an internet connection; system fonts are used if it is unavailable.

## Project structure

- `premium_home.py`: current homepage, Hindi/English content and inquiry interface.
- `dist/premium.css` and `dist/premium.js`: homepage styling, language selection, filters and inquiry interactions. These assets are edited directly and retained by the build.
- `legal_sections.py`: shared practice areas, commitments and court-reference content.
- `source/original.html`: source sections for the supporting pages.
- `build.py`: generates the nine HTML pages in `dist/`.
- `run.py`: builds, verifies and serves only `dist/`, independent of the terminal's working directory.
- `start.cmd`: Windows launcher for serving the static files directly, without rebuilding.
- `verify_content.py`: checks local links, assets and supporting-page content.
- `dist/`: deployable static website.

## Checks

```sh
python build.py
python verify_content.py
python -m unittest test_local_server.py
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
