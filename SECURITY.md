# Security Policy

## Supported Versions

| Version | Supported |
| :--- | :---: |
| `main` (v2 — Astro 7.4 Static Archive) | ✅ |
| Legacy / pre-v2 snapshots | ❌ |

## Reporting a Vulnerability

**Please do not report security vulnerabilities through public GitHub issues.**

Report suspected vulnerabilities privately using:
- **GitHub Private Vulnerability Reporting** (preferred): Open the repository's **Security** tab → **Advisories** → **Report a vulnerability**.

### What to Include

- Description of the issue and concrete security impact (e.g., XSS, leaked credential in `public/`, unsafe script injection, supply-chain risk).
- Exact file path(s), URL route, or reproduction steps.
- Affected commit SHA or branch.

### Response Timeline

- **Acknowledgment:** within 72 hours.
- **Triage & severity validation:** within 7 days.
- **Fix & coordinated disclosure:** prioritized by verified exploitability (`Critical` / `High` first).

## Scope & Threat Model Summary

Infnet Library v2 is a **static site (`output: "static"`)** with no backend server embedded in the build, paired with three optional, click-triggered ARM64 Docker runtimes hosted on Raspberry Pi 5 (`runner.marcosryan.com`, `turismanager.marcosryan.com`, and `medsync.marcosryan.com`).

### In Scope

- **Static application & React islands (`src/`):** XSS, unsafe URL handling, or iframe/WASM boundary bypasses in `DemoViewer.tsx`, `SqlPlayground.tsx`, `MermaidDiagram.tsx`, `NotebookViewer.tsx`, `SecurityReportPanel.tsx`, and `CodeRunnerPanel.tsx`.
- **Opt-in RPi5 live runtimes (`runner.marcosryan.com`, `turismanager.marcosryan.com`, `medsync.marcosryan.com`):** Sandbox escape, CORS bypass, resource exhaustion/DoS, or frame-embedding header misconfiguration. `medsync.marcosryan.com` runs isolated with ephemeral SQLite (`/tmp/medsync_demo.db`), non-root user, synthetic demo seed, and explicit CSP `frame-ancestors` restrictions (see [ADR-0005](./docs/adr/0005-rpi5-sandbox-and-live-backend-demos.md) and [ADR-0006](./docs/adr/0006-2026-catalog-notebooks-security-reports-and-medsync-live.md)).
- **Published static assets (`public/demos/`, `public/code-index/`, `public/notebooks/`):** Accidental exposure of live API keys/tokens, lab CA certificates, unpinned third-party `<script>` tags without SRI, or sensitive config files (`settings.py`, `appsettings*.json`, `.env*`).
- **Maintainer ingestion scripts (`scripts/`):** Arbitrary code execution during dependency installation (`npm install` without `--ignore-scripts`), insecure temporary file handling (`/tmp`), or command injection.

### Out of Scope

- **Non-reachable build-time-only advisories:** Transitive dependencies used strictly by the static generator at build time over trusted local files and absent from `dist/` (for example, `svgo` / `css-what` / `domutils` advisories inside Astro static builds).
- **Simulated offline mocks:** Intentionally mocked authentication or API responses inside demo builds (e.g., `localStorage`-backed demo auth in `baby-track` or static TMDB fixtures in `reelcine`).
- **Missing rate-limiting or server-side controls** inapplicable to static asset hosting.

## Security & Privacy Invariants

1. **Zero live secrets:** Never commit `.env*` files or embed live third-party credentials in `public/demos/` or `public/code-index/`.
2. **Self-contained demos:** Strip external third-party scripts (such as `replit-badge*.js`) across all HTML files during sync; keep `sql-wasm.wasm` self-hosted under `public/wasm/`.
3. **Institutional privacy:** Never republish verbatim institutional exam statements (`instructions.md` excluded from archive sync).
4. **Recommended deployment headers:** When serving `dist/` behind a reverse proxy or CDN (e.g., Caddy, Cloudflare, GitHub Pages), enforce `X-Content-Type-Options: nosniff`, `Referrer-Policy: strict-origin-when-cross-origin`, and a Content Security Policy (CSP) restricting `script-src` to `'self'` (plus `'wasm-unsafe-eval'` for `sql.js`).
