# ADR-0003: Run Demos Offline via Sandboxed Iframes, Mocks, and SQLite WASM

- **Status:** Accepted
- **Date:** 2026-12-23
- **Deciders:** Phoenix7290 (Marcos Ryan)

## Context

Historical coursework spans vanilla HTML/JS, React/Vite, Expo Web, SQL modeling, and C#/Java/Python backends. Hosting live backends or shipping live TMDB/Supabase API keys in a public static portfolio would create security exposure, recurring infrastructure cost, and bit-rot.

## Decision

Execute all interactive experiences 100% client-side with zero live backend keys:
1. Prebuild frontend demos into `public/demos/` using `createHashRouter` and offline mocks (`tmdbService`, `supabaseClient`) via `scripts/sync-*-demos.sh`, mounted in `DemoViewer.tsx` inside a sandboxed `<iframe>`.
2. Execute SQL coursework directly in the browser using `sql.js` backed by the local binary `public/wasm/sql-wasm.wasm` (`SqlPlayground.tsx`).
3. Present backend projects via verified build/test summaries, console captures, and deterministic offline API endpoint simulators derived from real controllers/DTOs.

## Alternatives Considered

| Option | Pros | Cons / Why Rejected |
| :--- | :--- | :--- |
| **Offline Mocks + WASM + Static Simulators (Chosen)** | Zero leaked API keys, zero backend hosting cost, resilient to third-party API deprecation | Demos reflect snapshot mocks rather than live external data |
| **Hosted Live Backends + API Proxy** | Real end-to-end network execution | High maintenance, uptime risk, credential management and abuse surface |
| **Screenshots / Links Only** | Minimal build effort | Loses interactive portfolio value |

## Consequences

- **Positive:** Every demo works reliably offline/statically without exposing credentials or requiring database containers.
- **Trade-offs / Risks:** Precompiled demo bundles in `public/demos/` inherit static frontend code from historical assignments; iframe sandboxing and static asset hygiene must be audited carefully (see `SECURITY.md`).
- **Follow-up / Invariants:** Never embed live API tokens in `public/demos/`; keep `sql-wasm.wasm` self-hosted under `public/wasm/`.

## Verification

Inspect `src/components/DemoViewer.tsx`, `src/components/SqlPlayground.tsx`, and `scripts/sync-2024-demos.sh`, then build with `npm run build`.
