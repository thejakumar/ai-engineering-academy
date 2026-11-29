# AI Engineering Academy

The original three-track Academy interface restored from **ai-engineering-academy-v2 (4).zip**, with expanded teaching, experiments, graded quizzes and local learning records.

Website: https://thejakumar.github.io/ai-engineering-academy/

## Included

- The original dashboard, sidebar, roadmap, themes, responsive layout and illustrated interactive Day 1.
- The original **90-, 180- and 365-session schedules**, unchanged. Shorter schedules select lessons across all 52 modules rather than stopping early.
- Expanded teaching for all 364 original topic sessions and a final capstone. Each topic has an explanation, focused task and expected evidence, supported by a shared seven-topic module lesson and runnable module lab.
- Three graded questions per expanded session, explanations, retry, best score, manual checkpoints, notes and explicit completion/undo.
- Track-specific practice: focused experiment for 90 days; controlled comparison for 180; boundary/failure testing and repeated experiments for 365.
- Interactive vectors, KNN, movie ranking, Bayes, intervals, gradient descent, thresholds, entropy, clustering, attention, matrix products and Ridge shrinkage; additional explicitly simulated systems and cost walkthroughs.
- A separate **Companion Days 1–17** shelf preserving the earlier reader's topic sequence and progress identities.
- Downloadable Python labs, a working C# cosine example and optional local semantic-search extension.

Module teaching, labs and some review questions are shared across sessions in that module. This is **not 635 independent textbook chapters or 365 individually unique full software projects**. Track schedules overlap intentionally: a completed original lesson counts wherever the same ID appears.

## Source fidelity

The exact uploaded ZIP was recovered and inspected. SHA-256:

`6daea78ee330093790256793496d95cabed7b35cf7b38aec6d8ddf3ecd33f9d4`

Day 16 was integrated from the detailed text supplied during this update: 18 sections, KNN playground, cosine simulator, movie-profile recommender, vector storage calculator, original three-question quiz and seven checkpoints. Two truncated Python snippets were completed and tested. The movie scores are calculated from the supplied vectors: Gravity **0.9906**, The Martian **0.9767**, Arrival **0.9073**.

The original detailed text for Days 1–15 and 17 and `ai-engineering-academy-updated-day17.zip` were **unavailable** through accessible history, attachments or focused local searches. Those companion lessons are labeled **reconstructed expansions**, with the earlier reader content preserved inside each lesson. They are not a verbatim restoration of the missing lessons.

Original content remains in `curriculum.json` / `curriculum.js`, collapsible lesson sections and `archive/`. Archived pages are historical snapshots with their old behavior.

Advanced labs are bounded offline numerical or application-contract experiments where labeled. They do not fine-tune an LLM, deploy cloud infrastructure, run a full distributed platform or implement a network MCP server. Their assignments describe the additional implementation and validation required. The site does not execute Python, authenticate users or synchronize to ChatGPT.

## Progress and migration

Current storage key: `ai-academy-v3`. Compatible records migrate on the same origin:

| Legacy record | Destination |
| --- | --- |
| `ai-academy-progress-v1` | Original IDs and legacy Day 1 objectives, notes, theme and five-question score |
| `ai-academy-courses-v2` | Unchanged `original:1` … `original:365` IDs and notes |
| `ai-academy-pages-v1` | `chat:1` … `chat:17` companion IDs and reader notes |

Original Day 2 is rules versus models; reader Day 2 is Python. Migration never silently equates them. Completion flags do not create quiz scores, checkpoint achievements or future lesson completion.

One version-3 export includes all tracks, companion records, notes, checkpoints, quiz scores, legacy Day 1 data and preserved legacy input. Import accepts earlier Day 1, three-track and reader formats and shows a preview before applying. Default merge retains completion and combines conflicting notes; explicit replacement is available. Reset clears Academy records in this browser after confirmation.

**Browser boundary:** Pages cannot read storage from an extracted `file://` copy, localhost, another browser or another device. Export in that old copy, then import on Pages. Scores cannot be reconstructed where the older version did not record them. Invalid records are reported rather than interpreted as completion. Storage errors are reported and in-memory export remains available.

## Run and maintain

Keep the static files together. Open `index.html` or serve the folder with `python -m http.server 8000`, then open http://localhost:8000. GitHub Pages serves `main` at the repository root; `.nojekyll` keeps static assets unprocessed. The committed files need no build step to serve.

Edit `content/*.cjs`, then regenerate expanded data and lab downloads:

```text
node build-content.cjs
node --test tests/content.test.cjs
python -m pip install -r requirements-labs.txt
python tests/run_labs.py
```

Module 18 additionally needs PyTorch. Optional Day 16 semantic search needs `sentence-transformers` and downloads model weights on first use; it is excluded from offline tests. For C#, put `labs/day16_cosine.cs` in a current .NET console project as `Program.cs` and run `dotnet run`.

## Validation

- Eight automated suites passed, including original schedule coverage, all 382 lesson quizzes, numerical invariants, backup formats, ID separation and malformed storage.
- All 52 module Python labs and both core Day 16 Python labs were verified. The HTTP lab passed separately with localhost access after an initial restricted-network failure.
- Day 16 KNN digits: **0.9833** accuracy on a fixed 360-example test split with 1,437 training examples and K=5.
- C# example compiled and ran: **0.9767**.
- Browser checks covered one session per module, graduation, all companion pages, track lengths, search, grading, saved notes, completion/undo, Day 16 controls and DBSCAN. Desktop and mobile layouts were inspected; no console errors appeared.
- Optional embedding-model inference, real cloud deployments and external provider integrations were not executed.

See `UPDATE_REPORT.md` for the change and source audit. Private user progress is never committed to this repository.
