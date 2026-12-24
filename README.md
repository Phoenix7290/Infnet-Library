# Infnet Library v2

Chronological Software Engineering academic archive (Instituto Infnet, 2024–2026) built with **Astro 7.4**, **React 19 islands**, **Tailwind CSS v4** (Light/Dark mode), **SQLite WebAssembly (`sql.js`)**, **Mermaid v13**, and optional on-demand **Raspberry Pi 5** Docker runtimes.

**Live Site:** [infnet.marcosryan.com](https://infnet.marcosryan.com) (primary — RPi5 + Caddy + Cloudflare Tunnel) · [infnet-library.vercel.app](https://infnet-library.vercel.app) (Vercel mirror)

The site statically catalogs **74 academic works** (42 from 2024, 19 from 2025, 13 from 2026) across Portuguese (`/pt/`) and English (`/en/`), pairing each entry with verified dates, authorial technical objectives, **69 sanitized source-code bundles** (`public/code-index/`), **3 static Jupyter Notebooks** (`public/notebooks/2026/`), live isolated browser demos (`public/demos/`), deterministic backend API simulators, OWASP ZAP & AppSec/Pentest reports, in-browser SQLite WASM sandboxes, lazy-loaded Mermaid ER/DFD/Architecture/Sequence diagrams, and opt-in live execution runtimes.

## Features

- **Bilingual Timeline (`PT` / `EN`)**: 2-row filter bar by year (`2024`, `2025`, `2026`), academic term (`24E1`–`26E4`), work kind (`TP` playgrounds vs `AT` / `PB` / `EXT` case studies), and full-text search, with default discipline grouping, status indicator legend, and Light/Dark Mode toggle.
- **Isolated Browser Demos**: Static HTML/CSS/JS exercises, Vite multi-entry apps, and Expo Web builds rendered inside a viewport-switchable iframe (`Desktop` / `Tablet` / `Mobile`) with `allow-modals` enabled for interactive JS exercises.
- **In-Browser SQL Playground & Mermaid Diagrams**: Runs real SQLite queries client-side via `sql.js` and `/wasm/sql-wasm.wasm` with per-question presets and one-click reset, alongside lazy-loaded Mermaid ER/DFD/Architecture/Sequence diagrams.
- **Static Notebook Viewer & AppSec/Pentest Reports**: Safe React rendering of converted `.ipynb` notebooks with extracted static plots (`NotebookViewer.tsx`), plus `SecurityReportPanel.tsx` displaying authorized scope banners, OWASP ZAP Baseline vs. After deltas, and CVSS-ranked findings.
- **On-Demand Live Runtimes (RPi5 ARM64)**: Opt-in `runner.marcosryan.com` sandbox (Java 21, C# .NET 8, Python 3.12) inside the Code tab, click-to-load `TurisManager` (`turismanager.marcosryan.com`), and click-to-load `MedSync API` Swagger UI (`medsync.marcosryan.com`). Zero network requests are made until triggered.
- **Deterministic Backend Showcase**: Displays verified build/test summaries, console captures, and offline controller/DTO request-response simulators for C#, Java, and Python backend projects.
- **Sanitized Source Viewer**: Lazy-loaded JSON code indexes (`public/code-index/`) with one-click copy and strict exclusion of secrets and verbatim institutional prompts.

## Quickstart

### Prerequisites

- Node.js 20+ and `npm`

### Local Development

```bash
npm install
npm run dev
```

Open `http://localhost:4321/` (redirects to `/pt/`).

### Production Build & Preview

```bash
npm run build
npm run preview
```

`npm run build` validates all 74 JSON catalog entries via Zod (`src/content.config.ts`) and outputs **151 static HTML pages** to `dist/`.

### Adding Future Terms (e.g., 2027)

Astro's `glob` Content Collection loader automatically picks up new entries. Add validated JSON files under `src/content/works/2027/`, extend the allowed academic term enum in `src/content.config.ts` (e.g., `27E1`–`27E4`), and run `npm run build` to generate the corresponding `/pt/` and `/en/` pages.

### Re-Syncing Archive Demos (Maintainer Workflow)

The scripts under `scripts/` rebuild precompiled demos and regenerate `public/code-index/` from local archived course repositories:

- `npm run sync:demos` — Syncs 2024 exercises, Vite builds, Expo Web builds, and code indexes (`scripts/sync-2024-demos.sh`).
- `bash scripts/sync-2025-demos.sh` — Builds 2025 web demos and extracts sanitized 2025 code indexes.
- `bash scripts/sync-2026-demos.sh` — Clones/reads 2026 repos, generates sanitized `public/code-index/2026/` bundles, and converts `.ipynb` notebooks into `public/notebooks/2026/` + extracted PNG plots.
- `python3 scripts/generate-2024-catalog.py` / `python3 scripts/generate-2025-catalog.py` / `python3 scripts/generate-2026-catalog.py` — Regenerates `src/content/works/` metadata JSON files.

## Documentation

- [Architecture Overview](./docs/ARCHITECTURE.md)
- [Architecture Decision Records (ADRs)](./docs/adr/README.md)
- [Agent & Contributor Context Map](./AGENTS.md)
- [Security Policy](./SECURITY.md)
