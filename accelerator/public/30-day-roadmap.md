# AI Engineering Academy — 30-Day Career Accelerator

Research pass: November 30, 2026. This is the detailed roadmap. Day 1 is fully taught in the current app; Days 2–30 remain full-lesson implementation milestones.

## 5 hours per day

Theory and visuals: 60 minutes · Coding: 60 minutes · Portfolio: 90 minutes · Interview: 45 minutes · Revision: 15 minutes · Career: 30 minutes

150 hours across 30 days. Your original schedule, preserved exactly.

## 3 hours per day

Theory and visuals: 30 minutes · Coding: 35 minutes · Portfolio: 60 minutes · Interview: 25 minutes · Revision: 10 minutes · Career: 20 minutes

90 hours. Keep P0 and the flagship project; spread P1/P2 material beyond the month.

## 2 hours per day

Theory and visuals: 20 minutes · Coding: 25 minutes · Portfolio: 40 minutes · Interview: 15 minutes · Revision: 5 minutes · Career: 15 minutes

60 hours. Focus on Python, retrieval, evaluation and Pocket Analyst. Extend the full program.

## Day 1 — AI engineering landscape

P0 · E-commerce · 1 · Model playground

Distinguish learning paradigms, discriminative and generative models; trace training versus inference; understand checkpoints, parameters, compute and the model lifecycle.

**Lab:** Build and trace a restaurant review classifier with a trained local model.

**Evidence:** Show frozen model parameters during inference; compare held-out predictions with a rules baseline.

## Day 2 — Python for AI engineers

P0 · Logistics · 1 · Model playground

Bridge C# async, records and LINQ to Python async, Pydantic and NumPy; use generators, Pandas/Polars, packaging, vectorization and memory profiling.

**Lab:** Build a typed shipment-processing FastAPI service.

**Evidence:** Reject invalid payloads, stream a large CSV, benchmark vectorized versus row-wise processing.

## Day 3 — Mathematics you can use

P0 · Entertainment · 1 · Model playground

Scalars through tensors; dot products, shapes, norms, cosine and linear transformations; probability, Bayes, statistics, derivatives, gradients and chain rule.

**Lab:** Implement similarity and gradient checks in an interactive math lab.

**Evidence:** Explain a 3×3 matrix as a rank-2 tensor; verify analytical derivatives with finite differences.

## Day 4 — Classical machine learning

P0 · E-commerce · 1 · Model playground

Split before preprocessing; engineer features; compare regression, logistic models, trees, forests, boosting, clustering and PCA; measure bias, variance and imbalanced metrics.

**Lab:** Train a churn classifier with scikit-learn pipelines and cross-validation.

**Evidence:** Keep an untouched test set; report PR/F1, ROC-AUC, slices and leakage checks against a baseline.

## Day 5 — Deep learning from scratch

P0 · Manufacturing · 1 · Model playground

Implement perceptrons, nonlinearities, forward pass, losses, backpropagation and optimizers; understand dropout, normalization, CNN/RNN fundamentals, autograd and device placement.

**Lab:** Build a NumPy neural network, then reproduce it in PyTorch.

**Evidence:** Check gradients numerically and compare train/validation curves across three seeds.

## Day 6 — Tokens & embeddings

P0 · Supermarkets · 1 · Model playground

Compare TF-IDF and Word2Vec with contextual representations; implement merge-based tokenization; study SentencePiece, dense/sparse vectors and semantic search.

**Lab:** Build product search with a measured pretrained embedding model.

**Evidence:** Clearly label bag-of-words versus learned embeddings; evaluate labeled product-query pairs.

## Day 7 — Inside the transformer

P0 · Software development · 1 · Model playground

Trace Q/K/V, masking, scaled attention, heads, RoPE, encoder/decoder, residuals, normalization, FFN, softmax, autoregression, KV cache, MoE and prefill/decode.

**Lab:** Train a tiny causal language model on a small public text corpus.

**Evidence:** Prove no future-token leakage; report loss, shape trace, parameter count and generation limits.

## Day 8 — Modern LLM engineering

P0 · Education · 2 · Knowledge copilot

Connect pretraining, instruction SFT, RLHF and DPO to behavior; evaluate reasoning budgets, context, sampling, hallucinations and hosted/open-weight model choices.

**Lab:** Build a multi-provider comparison harness with configurable model IDs.

**Evidence:** Use the same evaluation set; measure cost and p50/p95 latency; verify supported request parameters.

## Day 9 — Prompt & context engineering

P0 · Banking · 2 · Knowledge copilot

Construct role-aware context, examples, decomposition and compression; validate JSON Schema, structured outputs and tool calls; version prompts and test injection boundaries.

**Lab:** Extract transactions with schema validation, bounded retries and rejection paths.

**Evidence:** Distinguish schema validity from factual correctness; test malicious document instructions.

## Day 10 — Retrieval infrastructure

P0 · Restaurants · 2 · Knowledge copilot

Compare exact and ANN retrieval, HNSW, IVF, quantization, metadata filters, cosine/dot/distance, BM25 and hybrid fusion; evaluate pgvector, Qdrant, FAISS and managed search.

**Lab:** Benchmark vector, keyword and hybrid search on fixed relevance labels.

**Evidence:** Report Recall@K, indexing cost, query p95 and filtered-search behavior.

## Day 11 — RAG without hidden logic

P0 · Education · 2 · Knowledge copilot

Parse PDF/CSV/HTML/DOCX, OCR, preserve provenance, chunk with overlap, embed, index, retrieve, construct context and cite; handle deletion and document revisions.

**Lab:** Implement an end-to-end document QA pipeline with explicit stages.

**Evidence:** Answer with verified source spans; abstain when evidence is absent; delete stale chunks.

## Day 12 — Enterprise retrieval

P1 · Cybersecurity · 2 · Knowledge copilot

Implement hybrid search, reranking, query rewriting/decomposition, parent-child retrieval, incremental indexes and tenant/ACL filters; compare HyDE, GraphRAG, corrective and agentic retrieval.

**Lab:** Add authorization-aware retrieval and a tenant leakage test suite.

**Evidence:** Prove denied chunks never enter context; compare baseline and advanced variants on a fixed set.

## Day 13 — Orchestration tradeoffs

P1 · Logistics · 2 · Knowledge copilot

Compare direct SDKs, LangGraph, LangChain, LlamaIndex, Semantic Kernel and Microsoft Agent Framework; manage state, async, middleware and streams without framework dependence.

**Lab:** Build one workflow with direct SDKs and two selected orchestrators.

**Evidence:** Record equal inputs, persisted state, failure recovery and framework version/licensing decisions.

## Day 14 — Evaluation as engineering

P0 · Healthcare · 2 · Knowledge copilot

Implement golden sets, retrieval Recall@K/MRR/NDCG, context precision, faithfulness and relevance; calibrate human and model judges; gate regressions by quality, latency and cost.

**Lab:** Ship an evaluation pipeline and finish the knowledge copilot.

**Evidence:** Publish per-case failures, judge disagreement and confidence bounds; do not optimize to the test set.

## Day 15 — Controlled AI agents

P0 · Restaurants · 3 · Automation platform

Choose a deterministic workflow before autonomy; build planning/tool/observation loops with bounded state, memory, approvals, recovery and token/time budgets.

**Lab:** Build an inventory assistant using narrowly scoped tools.

**Evidence:** Fail a tool deliberately; demonstrate retry budgets, duplicate prevention and a denied mutation.

## Day 16 — Model Context Protocol

P0 · Enterprise software · 3 · Automation platform

Learn hosts/clients/servers, tools/resources/prompts, negotiation and current transports; distinguish protocol schemas from authorization; verify remote identity and protect tool boundaries.

**Lab:** Create a Python MCP server around a controlled ASP.NET Core data API.

**Evidence:** Contract-test tool schemas, authorization, rejected arguments and malicious tool content.

## Day 17 — Multi-agent reliability

P2 · Market research · 3 · Automation platform

Compare supervisors, planner/executor, specialists, parallel workers and handoffs; design state ownership, A2A communication, conflict resolution, durable recovery and approvals.

**Lab:** Build a bounded research team with explicit evidence handoffs.

**Evidence:** Compare quality, latency and cost with a single-agent baseline; kill and resume a worker.

## Day 18 — Durable AI automation

P1 · Logistics · 3 · Automation platform

Use event-driven queues, jobs, webhooks and schedules; implement idempotency, retries/backoff, DLQs and human review; compare n8n, Temporal, Functions and Lambda.

**Lab:** Process business documents through a durable review queue.

**Evidence:** Replay an event without duplicate side effects; resume an interrupted job; audit the outcome.

## Day 19 — Multimodal systems

P1 · Accounting · 3 · Automation platform

Compare OCR with vision extraction; process images, screenshots, documents, audio, speech and real-time voice; understand image/video generation limits and multimodal retrieval.

**Lab:** Extract invoices and capture voice questions with consent-aware ingestion.

**Evidence:** Score table/field extraction separately; test low-quality images, audio failures and unsupported formats.

## Day 20 — Fine-tuning & efficiency

P2 · Customer support · 4 · Pocket Analyst

Select prompting/RAG before tuning; prepare instruction and synthetic data; compare SFT, PEFT/LoRA/QLoRA, distillation, FP32/FP16/BF16/INT8/INT4 and forgetting.

**Lab:** Fine-tune a small open model if feasible; retain CPU classifier tuning fallback.

**Evidence:** Separate held-out data, compare pre/post quality, record memory/time and licenses. GPU work requires a declared budget.

## Day 21 — Private local & hybrid AI

P1 · Supermarkets · 4 · Pocket Analyst

Benchmark small models, GGUF, Ollama/llama.cpp, ONNX and supported mobile runtimes; build local embeddings/search, hardware-aware routing and explicit cloud consent.

**Lab:** Build Pocket Analyst ingestion, quality checks and local analytics.

**Evidence:** Measure RAM, disk, p95 and task quality on the actual device; prove private mode never falls back.

## Day 22 — AI system architecture

P0 · Enterprise SaaS · 4 · Pocket Analyst

Design gateways, model routing, caches, streams, state, pipelines, tenancy, high availability and disaster recovery; derive scaling from request rates rather than user counts.

**Lab:** Design for 100,000 registered users with a stated active-user model.

**Evidence:** Calculate peak QPS, concurrent streams, token throughput, storage growth and failure budgets.

## Day 23 — Azure production path

P1 · Manufacturing · 4 · Pocket Analyst

Verify current Azure model services; use AI Search, Blob, Functions/Container Apps/AKS, Key Vault, managed identities, Entra ID, IaC, private networking and monitoring.

**Lab:** Deploy a small private knowledge service to Azure after a cost review.

**Evidence:** Test authentication, access filters, keyless access, health probes and rollback; delete unused resources.

## Day 24 — AWS equivalent path

P1 · Entertainment · 4 · Pocket Analyst

Map Bedrock/SageMaker AI, Lambda/API Gateway, S3/OpenSearch, ECS/EKS, IAM, Secrets Manager, CloudWatch and Step Functions to the same architecture.

**Lab:** Deploy a bounded equivalent or clearly label a local contract simulation.

**Evidence:** Explain service-level differences and IAM paths; report actual deployment evidence separately from simulation.

## Day 25 — MLOps & LLMOps

P1 · E-commerce · 4 · Pocket Analyst

Version models/data/prompts, track experiments with MLflow, register artifacts, build Docker/CI/CD evaluation gates, canaries, A/B tests, rollbacks and drift checks.

**Lab:** Add automated quality gates and a reproducible model artifact build.

**Evidence:** Reject a deliberately degraded model; roll back its version without losing tenant data.

## Day 26 — Security & governance

P0 · Banking · 4 · Pocket Analyst

Threat-model direct/indirect injection, exfiltration and unsafe tools; apply least privilege, PII redaction, tenant isolation, audit trails, OWASP and NIST AI RMF guidance.

**Lab:** Secure an intentionally vulnerable local exercise.

**Evidence:** Run cross-tenant and tool-abuse tests; document residual risks and applicable obligations without legal guesses.

## Day 27 — Inference, cost & observability

P1 · AI infrastructure · 4 · Pocket Analyst

Measure TTFT, decode rate, p95, throughput and tokens; compare continuous batching, prefix/KV cache, FlashAttention, speculative decoding, vLLM, quantization and model routing.

**Lab:** Benchmark a workload and reduce cost under a quality constraint.

**Evidence:** Publish measured before/after values, concurrency, error rates and trace spans; include GPU memory accounting.

## Day 28 — System design interview studio

P0 · Multiple industries · All projects

Practice enterprise assistant, retrieval, service agent, coding assistant, recommendations, multi-agent workflows, private analytics and multimodal pipelines.

**Lab:** Run two timed design interviews with explicit requirements and alternatives.

**Evidence:** Defend API/schema choices, workload math, failure recovery, auth, evals, cost and tradeoffs.

## Day 29 — Capstone evidence & presentation

P0 · Small businesses · 4 · Pocket Analyst

Polish frontend/backend, authentication, SQL validation, offline policy, evaluations, tests, logging, Docker, deployment docs, architecture/security notes and honest README evidence.

**Lab:** Finish Pocket Analyst and create a three-minute demo.

**Evidence:** Another engineer can clone and run; present real metrics, limitations and completed features only.

## Day 30 — Final interview & next steps

P0 · Career · All projects

Assess coding, math, ML, transformers, RAG, agents, MCP, cloud, security, evaluation, architecture, communication and project ownership with explicit rubrics.

**Lab:** Complete a timed interview and evidence-based gap plan.

**Evidence:** Use demonstrated work, independent scoring and targeted remediation; completion alone does not imply readiness.