# Architecture Overview

Infnet Library v2 is a **static archive (`output: "static"`)** generated at build time by Astro and hydrated selectively in the browser with React 19 islands, complemented by optional click-triggered RPi5 live runtimes.

## System Flow

```mermaid
flowchart LR
  Repos["Local Course Repos (2024-2026)"] --> Sync["scripts/sync-*-demos.sh & generate-*-catalog.py"]
  Sync --> Works["src/content/works/*.json (74 entries)"]
  Sync --> Demos["public/demos/ (Prebuilt HTML/Vite/Expo)"]
  Sync --> CodeIdx["public/code-index/ (69 sanitized JSONs)"]
  Sync --> Notebooks["public/notebooks/2026/ (3 JSONs + 22 plots)"]
  Works --> Astro["Astro 7.4 SSG + Zod Schema"]
  Wasm["public/wasm/sql-wasm.wasm"] --> Astro
  Demos --> Astro
  CodeIdx --> Astro
  Notebooks --> Astro
  Astro --> Dist["dist/ (151 static pages: /pt/ & /en/)"]
  Dist --> Browser["Browser Runtime"]
  Browser --> Timeline["TimelineFilter.tsx (client:load)"]
  Browser --> Viewer["DemoViewer.tsx (client:load)"]
  Viewer --> Iframe["Sandboxed iframe (/demos/...)"]
  Viewer --> Sql["SqlPlayground.tsx (sql.js WASM)"]
  Viewer --> Mermaid["MermaidDiagram.tsx (lazy)"]
  Viewer --> Notebook["NotebookViewer.tsx (static JSON)"]
  Viewer --> Security["SecurityReportPanel.tsx (AppSec/ZAP)"]
  Viewer --> Runner["CodeRunnerPanel.tsx (opt-in)"]
  Runner -.->|"Click to run"| RunnerAPI["runner.marcosryan.com (RPi5)"]
  Viewer -.->|"Click to launch"| Turis["turismanager.marcosryan.com (RPi5)"]
  Viewer -.->|"Click to launch"| MedSync["medsync.marcosryan.com (RPi5)"]
```

## Core Layers

### 1. Content & Schema Layer (`src/content.config.ts`, `src/content/works/`)

- Uses Astro's `glob` content loader over `src/content/works/**/*.json`.
- Enforces strict Zod validation for localized fields (`pt`/`en`), academic terms (`24E1`–`26E4`), assessment types (`TP`, `AT`, `PB`, `EXT`), demo statuses (`live-browser`, `planned-api-proxy`, `cataloged`), optional `testSummary`, `endpoints`, `consoleOutput`, `sqlSandbox`, `exercises`, `erDiagrams` (with `kind`: `er`, `dfd`, `architecture`, `sequence`), `notebookUrl`, `securityReport`, `reportSections`, `codeRunner`, and `liveDemo`.

### 2. Static Routing & Internationalization (`astro.config.mjs`, `src/pages/`, `src/i18n/ui.ts`)

- `astro.config.mjs` enables prefixed locale routing (`pt` default, `en` secondary).
- `src/pages/index.astro` redirects `/` → `/pt/`.
- `src/pages/[lang]/index.astro` prerenders `/pt/` and `/en/` timelines sorted chronologically by `date`.
- `src/pages/[lang]/works/[id].astro` generates 148 localized detail pages (`74 works × 2 locales`), totaling 151 static HTML pages.

### 3. Interactive Client Islands (`src/components/`)

- **`TimelineFilter.tsx`**: Client-side 2-row filter bar across year, term, kind, and search query, with default discipline grouping, status indicator legend, and Light/Dark theme toggle support.
- **`DemoViewer.tsx`**: Multi-tab viewer (`preview`, `security`, `notebook`, `er-diagram`, `sql`, `api-tests`, `code`, `notes`):
  - Renders prebuilt static demos inside an `<iframe>` with Desktop/Tablet/Mobile viewport toggles (plus `allow-modals` for interactive JS exercises).
  - Mounts click-to-load `liveDemo` cards for containerized backend previews (e.g., `TurisManager`, `MedSync API`) with unload support.
  - Lazily fetches `codeIndexUrl` JSON bundles for source browsing, clipboard copy, and an opt-in **Run (RPi5)** toggle when `codeRunner` is configured.
  - Simulates backend API endpoints offline using static controller/DTO metadata.
- **`SqlPlayground.tsx`**: Dynamically imports `sql.js`, loads `/wasm/sql-wasm.wasm`, executes `setupSql` in memory, switches presets per question, runs arbitrary user/preset SQL locally, and caps rendered table output at 200 rows per result set.
- **`MermaidDiagram.tsx`**: Lazy-loads `mermaid` v13 (`securityLevel: 'strict'`) to render generalized `er`, `dfd`, `architecture`, and `sequence` diagrams on demand.
- **`NotebookViewer.tsx`**: Renders converted static `.ipynb` JSON notebooks (`public/notebooks/2026/`) and extracted PNG plots safely via React nodes (no `dangerouslySetInnerHTML`).
- **`SecurityReportPanel.tsx`**: Displays authorized scope banners, methodology tags, OWASP ZAP Baseline vs. After comparison deltas, and CVSS-ranked findings with sanitized PoCs.
- **`CodeRunnerPanel.tsx`**: Opt-in sandbox panel invoking `runner.marcosryan.com` (`Java 21`, `C# .NET 8`, `Python 3.12`) only when the user explicitly clicks Run.

### 4. Ingestion & Sanitization Pipeline (`scripts/`)

- `scripts/sync-2024-demos.sh`, `scripts/sync-2025-demos.sh`, and `scripts/sync-2026-demos.sh` (paired with `scripts/generate-*-catalog.py`) build historical course projects into `public/demos/`, patch routers to `createHashRouter`, replace external API clients (TMDB, Supabase) with offline mocks, exclude `instructions.md`/`enunciados.txt` and sensitive config files, convert `.ipynb` notebooks into `public/notebooks/2026/`, and emit `public/code-index/`.

## Phase 2: Optional On-Demand RPi5 Runtimes

While the site itself remains `output: "static"`, three isolated ARM64 Docker stacks on the Raspberry Pi 5 (`192.168.1.210`) provide opt-in live execution behind Caddy + Cloudflare Tunnel:

- **`runner.marcosryan.com` (`/opt/stacks/code-runner`, port `3330`)**: FastAPI microservice compiling/running Java 21, C# (.NET 8, with auto-entry for `Exercise.Run()`), and Python 3 snippets invoked from `CodeRunnerPanel.tsx` inside the `Code` tab.
- **`turismanager.marcosryan.com` (`/opt/stacks/turismanager`, port `3335`)**: Containerized ASP.NET Core 8 Razor Pages + SQLite adaptation of `TurisManager`, mounted lazily via click-to-launch `<iframe>` in `DemoViewer.tsx`.
- **`medsync.marcosryan.com` (`/opt/stacks/medsync-api`, port `3336`)**: Containerized FastAPI + ephemeral SQLite (`/tmp/medsync_demo.db`) sandbox for `MedSync API`, mounted lazily via click-to-launch `<iframe>` pointing to Swagger UI (`/docs`) with `ENVIRONMENT=development` strictly for this demo instance.

See [ADR 0005](./adr/0005-rpi5-sandbox-and-live-backend-demos.md) and [ADR 0006](./adr/0006-2026-catalog-notebooks-security-reports-and-medsync-live.md) for isolation, CORS, rate-limiting, and 2026 viewer details.

## Related ADRs

See [docs/adr/README.md](./adr/README.md) for the rationale behind each architectural choice.
