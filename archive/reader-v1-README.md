# AI Engineering Academy

A practical learning website for AI engineering, tailored to developers familiar with **C#, .NET, Azure, SQL Server, Python and RAG**.

## Current GitHub Pages version

- A responsive course reader covering **Days 1–17**.
- Concise real-world examples, fundamental concepts, hands-on exercises and knowledge checks.
- 90-day, 180-day and 365-day track selectors.
- Searchable lesson navigation.
- Browser-local notes, completion tracking and progress export.

> **Important:** This deployed code reader is a **lightweight edition**, not the full previously generated website archive. The larger archive includes additional course data, Python labs and interactive lesson resources.

## Publish with GitHub Pages

1. Open **Settings → Pages** in this repository.
2. Under **Build and deployment**, select **Deploy from a branch**.
3. Select the **main** branch and the **/(root)** folder.
4. Click **Save**.
5. GitHub should publish the website at:
   **https://thejakumar.github.io/ai-engineering-academy/**

The public URL is not confirmed live until Pages deployment completes. GitHub Pages availability and build status can be checked in the repository's Pages settings.

## Development

This version is a single static `index.html`; no build tools or backend needed. You can open it locally or serve it via:

```bash
python -m http.server 8000
```

Then visit http://localhost:8000.

## Progress storage

Lesson progress and notes are stored in the current browser's `localStorage`, not your GitHub account or ChatGPT. Use the **Export my progress** button to save a backup.

## Roadmap

The current published sequence is Days 1–17, from foundational AI and statistics through classic ML, vector similarity, and clustering. Planned topics include PCA, anomaly detection, deep learning, transformers, LLMs, RAG, agents, MCP, MLOps, secure architecture and on-device AI.

## Publishing future lessons

Update `index.html` to add new lesson data, or migrate the inline lesson dataset to a separate JSON file before automating publication. No automatic ChatGPT-to-GitHub sync is configured.
