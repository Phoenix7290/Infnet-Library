# ADR-0004: Enforce Authorial Objectives and Sanitized Code Indexes

- **Status:** Accepted
- **Date:** 2026-12-23
- **Deciders:** Phoenix7290 (Marcos Ryan)

## Context

Academic coursework repositories frequently include original institutional exam prompts (`instructions.md`, prompt screenshots) as well as development configuration files (`settings.py`, `appsettings.json`, `.env`) that may contain dev secrets or sensitive local metadata.

## Decision

1. Never republish verbatim institutional exam statements. Sync scripts exclude `instructions.md` (case-insensitive) and unreferenced prompt screenshots, while catalog entries (`src/content/works/`) provide authorial bilingual (`pt`/`en`) technical objectives and reflections.
2. Exclude sensitive configuration files (`settings.py`, `appsettings.json`, `appsettings.development.json`, `.env`) when generating `public/code-index/` bundles, and redact known placeholder secrets during extraction.

## Alternatives Considered

| Option | Pros | Cons / Why Rejected |
| :--- | :--- | :--- |
| **Allowlist/Denylist Sanitization + Authorial Text (Chosen)** | Protects institutional IP and prevents accidental credential publication in static JSON | Requires maintaining extraction filters in `scripts/sync-*-demos.sh` |
| **Raw Mirror of Source Repos** | Simpler scripts | Risks publishing copyrighted exam statements and dev secrets in `public/` |

## Consequences

- **Positive:** Public archive remains compliant with institutional privacy expectations and avoids credential leaks in client-accessible JSON.
- **Trade-offs / Risks:** Denylist filtering alone can miss secrets inside non-standard files (e.g., hardcoded API keys inside `api/*.js` or compiled bundles in `public/demos/`); periodic secret scanning is still required.
- **Follow-up / Invariants:** Audit `public/code-index/` and `public/demos/` whenever adding new repositories to the sync pipeline.

## Verification

Verify `BLOCKED_NAMES` in `scripts/sync-2025-demos.sh`, `instructions.md` exclusions in `scripts/sync-2024-demos.sh`, and run secret-pattern checks over `public/`.
