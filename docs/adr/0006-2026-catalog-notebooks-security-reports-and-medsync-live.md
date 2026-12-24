# ADR-0006: 2026 Catalog, Static Notebook Viewer, Security Reports & MedSync Live Demo

- **Status:** Accepted
- **Date:** 2026-12-24
- **Context:** The 2026 academic year (`26E1`–`26E4`) expands the Infnet Library portfolio beyond front-end and classic back-end projects into Linux systems/networking, advanced algorithms in Python/C, exploratory data analysis notebooks (`.ipynb`), machine learning pipelines, AI agents, AppSec (`medsync-api`), and authorized web pentesting (`pentest-web`, `Caua_Guilherme_Gustavo_Marcos`).

## Decision
1. **Static-First Viewers (SSG preserved):**
   - Added `NotebookViewer.tsx` consuming sanitized static JSON (`public/notebooks/2026/*.json`) with extracted PNG plots (`public/demos/2026/notebooks/<slug>/`). Markdown rendering uses safe React nodes (no `dangerouslySetInnerHTML`).
   - Added `SecurityReportPanel.tsx` presenting authorized scope banners, methodology tags, severity KPI cards/filters, OWASP ZAP Baseline vs. After comparison deltas, and expandable finding cards with sanitized PoCs and remediation guidance.
   - Generalized `MermaidDiagram.tsx` to support `er`, `dfd`, `architecture`, and `sequence` diagrams (`securityLevel: 'strict'`).
   - Added structured `reportSections` inside `DemoViewer.tsx` for multi-stage progression summaries (TP1–TP5, complexity tables, DevSecOps gates).
2. **Ingestion & Sanitization Scripts:**
   - `scripts/sync-2026-demos.sh` extracts sanitized `public/code-index/2026/*.json` bundles and converts `.ipynb` files into static JSON + extracted plots while blocking `.env*`, `CA-certificate`, `*.db`, `*.joblib`, `*.mp4`, `*.zip`, `enunciados.txt`, `instructions.md`, and redacting secret patterns.
   - `scripts/generate-2026-catalog.py` generates 13 bilingual (`pt`/`en`) entries in `src/content/works/2026/` grounded in actual repo files, ZAP JSON reports, and technical assessments.
3. **Opt-In Live Backend Demo (`MedSync API` on RPi5):**
   - Deployed an isolated ARM64 FastAPI + ephemeral SQLite container at `/opt/stacks/medsync-api` on RPi5 (`192.168.1.210:3336`, `network_mode: bridge`, `mem_limit: 384m`, `cpus: 0.75`).
   - Routed via Caddy at `https://medsync.marcosryan.com` with `frame-ancestors` allowing embedding from the Infnet Library origins and `liveDemo.lazy: true` click-to-launch behavior.
   - Runs with `ENVIRONMENT=development` solely in this isolated sandbox so Swagger UI (`/docs`) remains interactive for visitors; demo credentials are explicitly synthetic.

## Consequences
- All 2024–2026 works build into a single zero-backend Astro static bundle (**151 pages**).
- Heavy ML binaries, local databases, videos, and raw institutional exam statements stay out of version control and `public/`.
- Pentest and AppSec artifacts are strictly framed defensively with explicit authorized lab scope.
