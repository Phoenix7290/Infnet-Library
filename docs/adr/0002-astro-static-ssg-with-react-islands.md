# ADR-0002: Use Astro Static SSG with React Islands and Zod Content Collections

- **Status:** Accepted
- **Date:** 2026-12-23
- **Deciders:** Phoenix7290 (Marcos Ryan)

## Context

The archive catalogs 60+ academic projects across two locales (`pt`, `en`) and must stay fast, cheaply hostable (static CDN/reverse proxy), and strongly typed so broken metadata fails at build time rather than in production.

## Decision

Build Infnet Library v2 using **Astro 7.4** static site generation (`output: "static"`), **Astro Content Collections** backed by a Zod schema in `src/content.config.ts`, **Tailwind CSS v4**, and selective **React 19 islands** (`TimelineFilter.tsx`, `DemoViewer.tsx`, `SqlPlayground.tsx`).

## Alternatives Considered

| Option | Pros | Cons / Why Rejected |
| :--- | :--- | :--- |
| **Astro Static SSG + React Islands (Chosen)** | Zero-JS static pages by default, built-in Zod schema validation, fast build (~1.5s for 123 pages), easy React interactivity where needed | Requires explicit client directives for interactive islands |
| **Next.js / Full-Stack SSR** | Rich ecosystem | Unnecessary Node server runtime and operational surface for a read-only archive |
| **Plain SPA (Vite + React)** | Familiar client routing | Worse SEO/initial paint and no build-time content collection validation |

## Consequences

- **Positive:** Static `dist/` can be deployed anywhere without server secrets or database maintenance; schema errors break the build immediately.
- **Trade-offs / Risks:** Adding new academic terms (e.g., `26E1`) requires updating the `term` enum in `src/content.config.ts` and filter arrays in `src/components/TimelineFilter.tsx`.
- **Follow-up / Invariants:** Keep `astro.config.mjs` strictly static unless a future ADR justifies a server adapter.

## Verification

Run `npm run build` and verify clean static output in `dist/` with zero schema errors.
