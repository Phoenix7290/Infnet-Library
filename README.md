# Infnet Library v2

Chronological Software Engineering academic archive (Instituto Infnet, 2024–2025) built with **Astro 7.4**, **React 19 islands**, **Tailwind CSS v4**, and **SQLite WebAssembly (`sql.js`)**.

The site statically catalogs **60 academic works** (41 from 2024, 19 from 2025) across Portuguese (`/pt/`) and English (`/en/`), pairing each entry with verified dates, authorial technical objectives, browsable sanitized source code (`public/code-index/`), live isolated browser demos (`public/demos/`), deterministic backend API simulators, and in-browser SQLite WASM sandboxes.

## Features

- **Bilingual Timeline (`PT` / `EN`)**: Filterable by year (`2024`, `2025`), academic term (`24E1`–`25E4`), work kind (`TP` playgrounds vs `AT` / `PB` / `EXT` case studies), and full-text search.
- **Isolated Browser Demos**: Static HTML/CSS/JS exercises, Vite multi-entry apps, and Expo Web builds rendered inside a viewport-switchable iframe (`Desktop` / `Tablet` / `Mobile`).
- **In-Browser SQL Playground**: Runs real SQLite queries client-side via `sql.js` and `/wasm/sql-wasm.wasm` with one-click reset and assignment presets.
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

`npm run build` validates all 60 JSON catalog entries via Zod (`src/content.config.ts`) and outputs **123 static HTML pages** to `dist/`.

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
