# Infnet Library v2

Chronological Software Engineering academic archive (Instituto Infnet, 2024–2025) built with **Astro 7.4**, **React 19 islands**, **Tailwind CSS v4** (Light/Dark mode), **SQLite WebAssembly (`sql.js`)**, **Mermaid v13**, and optional on-demand **Raspberry Pi 5** Docker runtimes.

**Live Site:** [infnet.marcosryan.com](https://infnet.marcosryan.com) (primary — RPi5 + Caddy + Cloudflare Tunnel) · [infnet-library.vercel.app](https://infnet-library.vercel.app) (Vercel mirror)

The site statically catalogs **61 academic works** (42 from 2024, 19 from 2025) across Portuguese (`/pt/`) and English (`/en/`), pairing each entry with verified dates, authorial technical objectives, **57 sanitized source-code bundles** (`public/code-index/`), live isolated browser demos (`public/demos/`), deterministic backend API simulators, in-browser SQLite WASM sandboxes, lazy-loaded Mermaid ER/DER diagrams, and opt-in live execution runtimes.

## Features

- **Bilingual Timeline (`PT` / `EN`)**: 2-row filter bar by year (`2024`, `2025`), academic term (`24E1`–`25E4`), work kind (`TP` playgrounds vs `AT` / `PB` / `EXT` case studies), and full-text search, with default discipline grouping, status indicator legend, and Light/Dark Mode toggle.
- **Isolated Browser Demos**: Static HTML/CSS/JS exercises, Vite multi-entry apps, and Expo Web builds rendered inside a viewport-switchable iframe (`Desktop` / `Tablet` / `Mobile`) with `allow-modals` enabled for interactive JS exercises.
- **In-Browser SQL Playground & Mermaid Diagrams**: Runs real SQLite queries client-side via `sql.js` and `/wasm/sql-wasm.wasm` with per-question presets and one-click reset, alongside lazy-loaded Mermaid ER/DER database diagrams.
- **On-Demand Live Runtimes (RPi5 ARM64)**: Opt-in `runner.marcosryan.com` sandbox (Java 21, C# .NET 8, Python 3.12) inside the Code tab and click-to-load live ASP.NET Core 8 + SQLite `TurisManager` demo (`turismanager.marcosryan.com`). Zero network requests are made until triggered.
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

`npm run build` validates all 61 JSON catalog entries via Zod (`src/content.config.ts`) and outputs **125 static HTML pages** to `dist/`.

### Adding Future Terms (e.g., 2026)

Astro's `glob` Content Collection loader automatically picks up new entries. Add validated JSON files under `src/content/works/2026/`, extend the allowed academic term enum in `src/content.config.ts` (e.g., `26E1`–`26E4`), and run `npm run build` to generate the corresponding `/pt/` and `/en/` pages.

### Re-Syncing Archive Demos (Maintainer Workflow)

The scripts under `scripts/` rebuild precompiled demos and regenerate `public/code-index/` from local archived course repositories:

- `npm run sync:demos` — Syncs 2024 exercises, Vite builds, Expo Web builds, and code indexes (`scripts/sync-2024-demos.sh`).
- `bash scripts/sync-2025-demos.sh` — Builds 2025 web demos and extracts sanitized 2025 code indexes.
- `python3 scripts/generate-2024-catalog.py` / `python3 scripts/generate-2025-catalog.py` — Regenerates `src/content/works/` metadata JSON files.

## Documentation

- [Architecture Overview](./docs/ARCHITECTURE.md)
- [Architecture Decision Records (ADRs)](./docs/adr/README.md)
- [Agent & Contributor Context Map](./AGENTS.md)
- [Security Policy](./SECURITY.md)
