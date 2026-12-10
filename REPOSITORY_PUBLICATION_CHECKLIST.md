# Repository Publication Checklist (Owner Sign-Off Required)

Do **not** push publicly until you review and tick each item below.

## Pre-Publish Review
- [ ] Review root [`README.md`](README.md) and confirm the wording, attribution, and contact email (`michaelcutajar@yahoo.com`).
- [ ] Confirm you are happy with the approved Invictum visuals staged in [`assets/`](assets/) (`suncrest_before_after.png`, `material_lab_v5_vs_v62.png`, `s01_qa_before/after.png`, `studio_perf_and_lod.png`).
- [ ] Confirm [`PUBLIC_DISCLOSURE_AND_SANITISATION_REPORT.md`](PUBLIC_DISCLOSURE_AND_SANITISATION_REPORT.md) meets your privacy expectations (phone number excluded).
- [ ] Locally open [`docs/index.html`](docs/index.html) in a browser and click 2–3 interactive Plotly charts (`v34-btc-surface.html`, `v31-wallet-coverage.html`) to confirm rendering.

## Publishing Commands (Run Only After Approval)
1. Create a new **Public** GitHub repository named **`Michael-Cutajar-AI-Portfolio`** under `github.com/MichaelCutajar` (leave it empty—no initial README/license).
2. From this staged repository folder, push the clean commit:
   ```powershell
   git branch -M main
   git remote add origin https://github.com/MichaelCutajar/Michael-Cutajar-AI-Portfolio.git
   git push -u origin main
   ```
3. Enable **GitHub Pages** for the Interactive Visualisation Gallery:
   - Go to **Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `main` / Folder: `/docs` → Save**.
   - Live gallery URL will be: `https://michaelcutajar.github.io/Michael-Cutajar-AI-Portfolio/`

## Post-Publish CV & PDF Portfolio Integration
- Once live, flip `USE_CENTRAL_REPO_URL = True` in `build_upgraded_cvs.py` and re-run to switch the CV GitHub link to `https://github.com/MichaelCutajar/Michael-Cutajar-AI-Portfolio` (while keeping `CrazyGames-Scrapper` linked inside the repo and portfolio).
- Export the clean employer copy of the 14-page portfolio PDF with the live central repository URL included.
