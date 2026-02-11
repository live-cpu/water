# Water (WebGL hand-controlled fluid)

- Entry point: `index.html` (copy of `water.html`).
- Background: uses `back.png`; if blocked (file:// CORS), auto-falls back to embedded data URI.
- Controls: Mediapipe Hands via CDN.

## GitHub Pages
GitHub Actions workflow (`.github/workflows/deploy.yml`) publishes the root on every push to `main`.
Published URL will be `https://live-cpu.github.io/water/` once Actions finishes.

## Local run
- Recommended: `python -m http.server 8000` then open `http://localhost:8000`.
- `file://` also works because of data-URI fallback, but camera permissions may still prompt.
