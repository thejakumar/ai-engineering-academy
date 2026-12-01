# AI Engineering Academy — 30-Day Career Accelerator

A working first increment for an experienced full-stack engineer moving toward applied AI. It preserves the existing [academy](https://github.com/thejakumar/ai-engineering-academy) and its original schedules; this accelerator is an additional app.

## What works now

- A responsive React/TypeScript learning platform, 20 navigable views, light/dark themes, searchable 30-day roadmap and resume-learning access.
- A complete Day 1 lesson: eight objectives, prerequisites, eleven substantive sections, probability/memory math, Python lab, C# comparison, five coding exercises with separate guidance, ten conceptual questions, five scenarios, ten graded quiz questions, notes, flashcards and evidence checklist.
- Actual numerical vector/cosine, logistic-gradient training, sparse text-vector, single-head attention and lexical retrieval experiments. The deterministic agent state simulator includes a retry and human approval. Limits are labeled in the interface.
- A trained Naive Bayes review classifier in the browser and a downloadable Python implementation. A local FastAPI service validates requests and exposes the same model. No arbitrary remote code executor or paid provider integration.
- Browser-local notes, quiz results, completion, flashcards, study sessions, interview attempts, project milestones and job applications. JSON export/import checks records before replacement and exports the current state first.
- A capacity-planning worksheet, local code editor/download flow, 15-question interview seed bank, four editable ATS resume drafts and an application tracker.
- A source-linked research snapshot of 31 readable public postings. Keyword counts are observations from retrieved passages, not market-wide skill prevalence.

**This is not the completed 30-day program.** Days 2–30 are detailed learning plans, not full lessons. The four complete portfolio applications, 150 exercises, 400-question bank, comprehensive final interview, cloud deployments and server-side learning sync remain tracked in [IMPLEMENTATION.md](docs/IMPLEMENTATION.md).

## Run locally

Requires Node 22+ (Node 24 used for this build), npm and Python 3.11+ for the optional backend.

```sh
npm ci
npm run dev
```

The browser app is fully useful without a backend or API key. For the optional trusted lab API:

```sh
python -m venv .venv
. .venv/bin/activate
pip install -r services/requirements.txt
cd services
uvicorn app:app --host 127.0.0.1 --port 8000
```

Use `GET /health`, `POST /predict` with `{"text":"cold rude service"}`, and `http://127.0.0.1:8000/docs`. The hosted frontend does not call localhost automatically. The API is a **local teaching service**, not an authenticated enterprise deployment.

Alternative: `docker compose up --build` serves the website on localhost:5173 and the API on localhost:8000. Ports are bound to loopback. Docker build/run has not been validated in this environment.

## Validate

```sh
npm test
npm run build
python -m unittest discover -s services -p 'test_*.py' -v
```

Frontend checks cover algebra invariants, stable softmax, finite-difference gradients, causal masking, chunking boundaries, frozen model inference and import validation. API tests cover invalid input, known/unknown predictions, trace/version contracts and absence of an arbitrary executor.

## Data and privacy

Learning data lives in this browser under `academy-accelerator-v1`. Clearing browser data removes it; export first. There is no cross-device synchronization, hosted learner database, authentication for individual records, connected GitHub activity tracking or automatic background research update. The Site’s owner-private access gate is separate from application-level progress storage.

No API keys are requested or embedded. Numerical labs run locally in the browser. No cloud inference, GPU purchase or cloud resource deployment is triggered. Provider pricing and device requirements must be verified before paid or hardware-dependent labs.

## Versions and provenance

Official React, Vite and Tailwind documentation was checked before implementation. Installed versions are pinned by `package-lock.json`; this build uses React 19.3.1, Vite 7.3.8, Tailwind 4.3.5 and TypeScript 5.9.3. Future registry versions are not implied. The exact source/build commit is recorded by the hosting workflow.

Source/architecture: [ARCHITECTURE.md](docs/ARCHITECTURE.md). Research method: [RESEARCH.md](docs/RESEARCH.md). Scope/evidence: [IMPLEMENTATION.md](docs/IMPLEMENTATION.md).
