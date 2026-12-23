# ADR-0001: Record Architecture Decisions

- **Status:** Accepted
- **Date:** 2026-12-23
- **Deciders:** Phoenix7290 (Marcos Ryan)

## Context

Infnet Library v2 combines a static Astro site, precompiled demos from dozens of historical repositories, offline API mocks, and an in-browser SQLite WASM sandbox. Without written rationale, future contributors or AI sessions risk undoing deliberate security, privacy, or static-hosting invariants.

## Decision

We will record non-trivial architectural and policy decisions as concise Markdown files in `docs/adr/NNNN-short-slug.md`, indexed in `docs/adr/README.md`.

## Alternatives Considered

| Option | Pros | Cons / Why Rejected |
| :--- | :--- | :--- |
| **Markdown ADRs in `docs/adr/` (Chosen)** | Versioned with code, zero tooling lock-in, easy for humans and agents to inspect | Requires discipline to update index |
| **GitHub Wiki / External Docs** | Rich web UI | Drifts from commits and invisible in local workspace |
| **Inline README sections only** | Single file | Bloats README and loses rejected alternatives |

## Consequences

- **Positive:** Clear audit trail of why architectural trade-offs were made.
- **Trade-offs / Risks:** Minor overhead when making major structural changes.
- **Follow-up / Invariants:** Supersede outdated ADRs by updating `Status` rather than deleting history.

## Verification

Confirm `docs/adr/README.md` lists every numbered file in `docs/adr/`.
