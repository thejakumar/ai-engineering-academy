# Day 1 — separate solutions

## 1. Train and freeze

Use sorted vocabulary and a versioned artifact. Deep-copy the counts before prediction and compare afterward. Store tokenizer version, training-data hash and smoothing configuration. Keep predictions and audit logs outside the artifact.

## 2. Build a baseline

Write the test examples before inspecting outputs. Report confusion counts and examples of both false positives and false negatives. A tiny convenience set only demonstrates behavior; it is not a population-level accuracy estimate.

## 3. Trace a score

For each class add log(classDocs/8), log((count(cold)+1)/(classTokenTotal+|V|)) and log((count(food)+1)/(classTokenTotal+|V|)). Use the vocabulary from training only and natural logs in both implementations.

## 4. Add a safe API contract

Use Pydantic min/max length plus a whitespace validator. Return structured data, not an interpreted action. Do not log raw reviews by default. Integration-test 422 invalid inputs and an explicit abstain response.

## 5. Estimate memory and evaluate risk

Decimal raw weights are 0.5/1/2 GB. Add quantization metadata, KV cache, activations, allocator and runtime overhead. For auto-responses protect tenant data, separate review content from instructions, bound tool permissions and require review for external sends.

## How do AI, ML, deep learning and generative AI relate?

AI is broad; ML learns from data; deep learning uses multilayer neural networks. Generation is an objective or capability, often implemented with deep learning, rather than a separate mutually exclusive category.

## What distinguishes supervised and self-supervised learning?

Supervised training uses supplied task targets. Self-supervised training derives a target from the input data, such as predicting the next token. Both optimize a learning objective.

## Is every classifier discriminative?

No. Naive Bayes models class priors and input likelihoods and derives a posterior; it is a generative classifier. Logistic regression directly models the conditional target distribution.

## What changes during training versus inference?

Training fits model state from data. Ordinary inference runs a fitted artifact on new input without changing weights. Context and external memory may change independently. State exceptions such as online adaptation.

## What is a parameter versus a hyperparameter?

A parameter is fitted model state; a hyperparameter configures learning or architecture, such as smoothing or learning rate. The distinction depends on the optimization setup.

## What makes a checkpoint deployable?

A checkpoint alone is insufficient: pair it with preprocessing/tokenizer, config, label semantics, runtime versions, evaluation, intended use and reproducible artifact metadata.

## Why separate validation and test sets?

Validation supports model selection. Test estimates later generalization after choices are fixed. Repeated tuning on test results contaminates that estimate.

## How is an agent different from reinforcement learning?

An agent is a system that chooses actions from observations/state. It may use an LLM with fixed weights and tools. RL is a training method using interaction rewards; it is not required for an agent loop.

## Why are GPUs useful, and when might a CPU suffice?

Parallel tensor operations can exploit GPUs, subject to memory and transfer overhead. Small classical models and orchestration often run well on CPUs. Benchmark rather than assuming.

## Why does token probability not guarantee truth?

It measures likelihood under a learned text distribution. Factual correctness requires evidence and evaluation; a plausible sequence can describe a false event.

## A supermarket needs next-week unit forecasts. Would you begin with an LLM?

Begin with a time-aware baseline such as seasonal naive forecasting or regression, account for stockouts/promotions, measure forecast error and business costs. Use an LLM only for a justified separate language task.

## A bank assistant cites a document from another tenant. What failed?

Authorization must constrain candidate retrieval before context construction. Investigate principal/tenant propagation, index filters, cached results and source access. Test cross-tenant isolation, not just output text.

## Your app remembers a user preference. Did the model train?

Not necessarily. The app may have saved a preference in external storage and injected it into context. Distinguish database state, context state and model weights.

## A small review model reports 100% on four examples. Can it go live unattended?

No production conclusion follows. Expand representative held-out evaluation, quantify failure costs, test out-of-distribution inputs, add human review and monitor after a controlled rollout.

## A customer demands an offline AI analyst on a 4 GB phone. What do you commit to?

Define devices, runtime/operator support, privacy constraints and workload. Benchmark model quality, memory, thermal/latency behavior and fallback options. Do not promise universal compatibility or automatic cloud processing.

## Quiz key

1. A random forest churn classifier — A random forest learns splits from data and does not require neural layers.

2. The context supplied to the model — Conversation context changes the input. It does not ordinarily update model weights.

3. The validation set — Use validation for model selection and hold the test set apart.

4. Its fitted feature weight — Feature weights are fitted state; learning rate and batch size configure the procedure.

5. Self-supervised — The data supplies its own next-token target.

6. No, it models class priors and input likelihoods — It is a generative classifier that applies Bayes’ rule to derive the class posterior.

7. 0.5 GB before overhead — 1e9 × 4 / 8 bytes = 0.5e9 bytes. Runtime memory needs are higher.

8. Before evidence enters model context — Retrieval must be constrained by the authenticated principal and tenant.

9. Representative evaluations, failure tests and operational evidence — Readiness depends on demonstrated behavior and reliability, not completion counters.

10. Runtime and operator support must be verified on the target device — Hardware capability depends on compatible runtimes, operators and actual memory/latency behavior.