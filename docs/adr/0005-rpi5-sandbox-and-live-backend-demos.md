# ADR 0005 — RPi5 Code-Execution Sandbox and On-Demand Live Backend Demos

- **Status:** Accepted
- **Date:** 2026-12-23
- **Context:** Phase 2 of Infnet Library v2 expands selected 2025 backend and CLI works beyond static code browsing by offering real compilation/execution for **Java 21**, **C# (.NET 8)**, and **Python 3**, plus a live **ASP.NET Core 8 Razor Pages (`TurisManager`)** demo.

## Decision

Keep the Astro frontend strictly static (`output: "static"`) and offload dynamic execution to two isolated ARM64 Docker services on the Raspberry Pi 5 (`192.168.1.210`), exposed through the existing Caddy reverse proxy and Cloudflare Tunnel:

1. **`code-runner` (`runner.marcosryan.com` → port `3330`):**
   - Native `linux/arm64` image based on `mcr.microsoft.com/dotnet/sdk:8.0-noble` with `openjdk-21-jdk-headless`, `python3`, FastAPI, and Uvicorn.
   - Pre-restores a minimal `net8.0` console project during image build so runtime C# execution uses `dotnet build --no-restore` without network access.
   - Supports Infnet's `Exercise.Run()` convention in C# via an auto-generated reflection entry point when no `Main()` method is present.
   - Security & resource controls: non-root user (`uid 10001`), `cap_drop: [ALL]`, `no-new-privileges`, `mem_limit: 1024m`, `cpus: "1.5"`, `pids_limit: 128`, per-IP sliding-window rate limit (`12 req / 60s`), global concurrency semaphore (`2`), `RLIMIT_CPU`/`RLIMIT_FSIZE`/`RLIMIT_NOFILE`, strict timeouts (`15s` compile, `6s` run), output truncation (`32 KB`), and explicit CORS allowlist (`infnet.marcosryan.com`, `infnet-library.vercel.app`, `localhost:4321`).

2. **`turismanager` (`turismanager.marcosryan.com` → port `3335`):**
   - Multi-stage ARM64 build of `Phoenix7290/TurisManager` patched locally (leaving the original academic repository untouched) to use `Microsoft.EntityFrameworkCore.Sqlite` 9.0.6 with `EnsureCreated()` and startup seed data (`PaisesDestinos`, `CidadesDestinos`, `Clientes`, `PacotesTuristicos`).
   - Configured with `ForwardedHeaders`, `SameSite=None; Secure` cookies/antiforgery, and Caddy `Content-Security-Policy: frame-ancestors` (replacing `X-Frame-Options`) so authentication works inside an `<iframe>` across both hosted frontends.
   - Loaded strictly **on-demand** in `DemoViewer.tsx` (click-to-launch card before mounting the `<iframe>`, with an unload button).

## Consequences

- **Positive:** Static site remains fast and deployable anywhere (Vercel / RPi5 Nginx). Zero backend requests occur until a user clicks **Run** or **Launch live application**.
- **Trade-off:** Live execution depends on RPi5 availability and incurs cold compile latency (~1–4s for Java/C# on ARM64).
- **Networking Constraint:** Both stacks use `network_mode: bridge` due to exhausted default Docker subnet pools on the RPi5 host.
