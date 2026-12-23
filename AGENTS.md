# Project Context Map (`AGENTS.md`)

> Compact operational map for contributors and AI agents. Keep under 50 lines.

## Commands

- **Install:** `npm install`
- **Dev server:** `npm run dev`
- **Production build (static SSG):** `npm run build` (outputs 123 static pages to `dist/`)
- **Preview build:** `npm run preview`
- **Sync 2024 demos & code indexes:** `npm run sync:demos` (`scripts/sync-2024-demos.sh`)
- **Sync 2025 demos & code indexes:** `bash scripts/sync-2025-demos.sh`

## Repository Layout

- `src/content.config.ts` — Zod schema for the `works` Astro Content Collection
- `src/content/works/{2024,2025}/` — 60 bilingual catalog entries (41 in 2024, 19 in 2025)
- `src/pages/[lang]/` — Static routes for `/pt/` and `/en/` timelines and work detail pages
- `src/components/` — React 19 islands (`TimelineFilter.tsx`, `DemoViewer.tsx`, `SqlPlayground.tsx`)
- `src/i18n/ui.ts` — PT/EN UI dictionary
- `public/demos/` — Prebuilt static HTML/Vite/Expo Web demos mounted in iframes
- `public/code-index/` — 56 sanitized JSON source bundles loaded lazily by `DemoViewer`
- `public/wasm/sql-wasm.wasm` — Local SQLite WebAssembly binary for `sql.js`
- `scripts/` — Archive sync & catalog generator scripts (`sync-*-demos.sh`, `generate-*-catalog.py`)
- `docs/` — Architecture guide ([ARCHITECTURE.md](./docs/ARCHITECTURE.md)) and ADRs ([docs/adr/](./docs/adr/README.md))

## Non-Negotiable Invariants

- **No institutional exam text:** Never republish verbatim exam statements (`instructions.md` is excluded). Use authorial technical objectives in `pt` and `en`.
- **Zero live secrets in `public/`:** Never ship real API keys, `.env`, `settings.py`, or `appsettings*.json` in `public/demos/` or `public/code-index/`. Patch external integrations to offline mocks.
- **100% static output:** Do not introduce runtime server dependencies; interactive demos must run purely client-side (iframe, deterministic API simulator, or SQLite WASM).
- **Schema integrity:** Every file in `src/content/works/` must validate against `src/content.config.ts` and pass `npm run build`.

## Change Checklist

- Record non-trivial architectural decisions in [docs/adr/](./docs/adr/README.md).
- Run `npm run build` after content, component, or i18n changes.
- Follow [SECURITY.md](./SECURITY.md) when adding demos, dependencies, or sync rules.
