# Architecture and implementation boundaries

## Shipped increment

React + TypeScript + Vite compiles to static assets. React state handles navigation; the deterministic numerical core is in `src/engine.mjs` with TypeScript declarations. Structured lesson content stays in `src/day1.ts` and `src/content.ts` rather than being interleaved with the math engine.

Browser storage owns single-device learning records. `src/store.ts` derives assessment scores independently of completion, XP and self-recorded milestones. Exports preserve the accelerator schema; legacy Academy IDs are deliberately not equated with accelerator day IDs. Keep the original website’s export when moving between programs.

The optional local FastAPI service loads a fixed trained Naive Bayes artifact in memory. Pydantic validates the HTTP boundary. Its allowed operation is prediction, never arbitrary Python execution. The hosted Site serves the frontend only; it does not host Python or .NET services.

## Target production architecture — not yet implemented

```mermaid
flowchart TD
  A["Authenticated learning client"] --> B["API and tenant authorization"]
  B --> C["Learning records: PostgreSQL"]
  B --> D["Job queue and isolated runners"]
  D --> E["Python AI services"]
  D --> F["Model gateway"]
  E --> G["Object store and retrieval index"]
  F --> H["Local or consented cloud model"]
  B --> I["Telemetry and evaluation records"]
  E --> I
  F --> I
```

Use SQLite for local relational development and PostgreSQL for production once server-owned progress is implemented. Introduce migrations and an outbox/idempotency design when durable state actually exists; do not add unused database scaffolding. ASP.NET Core is appropriate for existing enterprise identity/data APIs and controlled MCP-backed data sources.

A remote code runner needs short-lived containers or equivalent isolation with no host mounts, bounded CPU/RAM/time, network deny-by-default, per-user authorization, artifact quarantine and resource cleanup. FastAPI itself is not a sandbox. The current app offers editing/download and trusted numerical execution only.

## Pocket Analyst target

1. Immutable CSV/Excel/document ingestion and provenance.
2. Deterministic schema profiling, quality reports and reversible cleaning plans.
3. Isolated analytics engine with a read-only query role and bounded execution.
4. Model adapter selected by measured RAM/runtime/task constraints.
5. Private/offline policy that forbids cloud routing; optional cloud processing requires specific consent.
6. Task-based evaluation, operational traces, audit records and tested source deletion.

No LLM parameter count alone establishes device support. Record raw weights, metadata, activations, KV cache, context, free RAM, storage, runtime version, p50/p95 and task quality on actual devices.

## Repository layout

| Path | Responsibility |
| --- | --- |
| `src/` | Frontend, UI, numerical visualizers and structured course content |
| `src/engine.mjs` | Inspectable numerical/model core |
| `services/` | Optional local Python model API and integration tests |
| `public/` | Standalone lab and source-linked research snapshot |
| `tests/` | Numerical and persistence contract checks |
| `exercises/` | Attempt-first lab requirements |
| `solutions/` | Separate reference implementation/guidance |
| `docs/` | Roadmap, research, architecture, implementation checklist |
| `.github/workflows/` | Proposed CI checks for the accelerator |
| `Dockerfile`, `compose.yaml` | Local deployment configuration |

## Boundaries to preserve

- Input or tool-returned text is data, not authority.
- Tenant authorization precedes context construction.
- Schema validity is separate from factual accuracy.
- Self-reported completion is separate from measured competence.
- Teaching features and fixed weights are separate from trained semantic embeddings/LLMs.
- Research snapshots and manual worksheet updates are separate from live monitored sources.
