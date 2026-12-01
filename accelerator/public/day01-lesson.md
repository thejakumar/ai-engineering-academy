# Day 1 — Think like an AI engineer

## Objectives

- Choose rules, supervised ML, retrieval or generation for a concrete product problem.
- Distinguish AI, ML, deep learning and generative AI without treating them as disjoint boxes.
- Explain supervised, unsupervised, self-supervised and reinforcement learning.
- Trace data, features, parameters, loss, updates, checkpoint and inference.
- Explain discriminative versus generative modeling and why probability is not proof.
- Map a production AI service onto familiar .NET API, identity, storage and telemetry boundaries.
- Compare CPU, GPU, TPU and NPU roles without assuming hardware compatibility.
- Train, evaluate and inspect a small text classifier; record limitations honestly.

## Start with a product problem

A restaurant receives customer reviews. The owner wants a queue of reviews likely to need a response. An exact rule such as “contains refund” is fast, explainable and useful for mandatory escalation. It misses paraphrases and can be fooled by “no refund needed.” A trained classifier can learn statistical associations from labeled examples. A generative assistant can draft a response, but drafting is a separate task from deciding which reviews need review.

You already know how to build the API, store reviews and authorize staff. The new engineering challenge is that model behavior depends on data and is fallible. Your service contract needs an uncertain outcome, an abstention path and measured quality, in addition to input validation and HTTP error handling.

Our objective today is deliberately small: train a real, inspectable model locally, expose the difference between training and prediction, and inspect its mistakes. We are not claiming that a tiny classroom dataset is representative of restaurant operations.

- Understand: where learned behavior enters an ordinary software system.
- Implement: a bag-of-words classifier and explicit trace, with no API key.
- Explain in interviews: why a model needs held-out evaluation and a fallback.
- Study later: neural representations, calibration and production drift.

## AI, ML, deep learning and generation

Artificial intelligence is the broad field of building systems that perform tasks associated with intelligence. It includes search, planning, symbolic rules and learned models. Machine learning is the subset where behavior is learned from data rather than encoded solely as rules. Deep learning uses multilayer neural networks to learn representations. Generative AI describes systems that model or produce data such as text, images or audio; modern examples often use deep learning, but a simple probabilistic language model can also be generative.

These terms describe overlapping properties, not four competing products. A fraud decision tree is ML without deep learning. A convolutional image classifier is deep learning with a discriminative objective. An autoregressive transformer is usually a deep generative model. A rule-based route planner can be AI without being ML.

An analogy: conventional programming is giving a chef an explicit recipe. Supervised learning is showing labeled dishes and learning how ingredient patterns map to a label. A generative model learns patterns that let it propose a new dish. The analogy ends there: a model optimizes a mathematical objective; it does not acquire a chef’s lived experience or guaranteed judgment.

- Use the nested-set visual in the landscape lab to classify examples.
- Business objective first: predict churn, retrieve a policy, generate an email, or execute an approved action are different contracts.
- A larger or newer model is not automatically the right solution. Start with a measurable baseline.

## Four ways a model learns

Supervised learning uses examples (x, y): a shipment’s features and whether it arrived late. A loss measures disagreement between a prediction and the supplied target. Labels can be expensive, inconsistent or proxies for the actual business objective. Classification predicts categories; regression predicts continuous values. A demand forecast predicts units, while a fraud classifier predicts a label or score.

Unsupervised learning finds structure without a target label for each input. A supermarket might cluster products by sales patterns. Cluster IDs are not automatically meaningful customer segments, and a low reconstruction error does not establish business usefulness. Evaluate stability and usefulness for the intended decision.

Self-supervised learning creates targets from the data itself. For text, an autoregressive model predicts the next token from earlier tokens. The target is the observed continuation. It is a training setup, not a claim that the dataset is ethically neutral, perfectly clean or free of human influence. It helps exploit abundant unlabeled data before task-specific adaptation.

Reinforcement learning learns a policy from interactions and rewards, often with delayed consequences. A routing simulator can reward successful deliveries and penalize fuel use. The policy must handle exploration and long-term credit assignment. A reward can be misspecified: minimizing delivery time alone might encourage unsafe routes. RL is not synonymous with every agent loop, and ordinary inference does not imply online weight updates.

Supervised objective: θ* = argminθ (1/N) Σᵢ L(fθ(xᵢ), yᵢ). The objective describes what is optimized; it does not prove usefulness.

## Prediction versus generation

A discriminative model focuses on a decision boundary or a conditional target distribution p(y | x). Given a review, predict the sentiment label. A generative model models data or joint structure, for example p(x), p(x, y), or a conditional generation distribution. An autoregressive language model factorizes a sequence probability into next-token conditionals.

For a three-token continuation, p(t₁,t₂,t₃ | context) = p(t₁ | context) × p(t₂ | context,t₁) × p(t₃ | context,t₁,t₂). Multiplication of these probabilities is a probability of the sequence under that model, not a probability that its content is factually true. Plausible wording and true claims are different properties.

Our Day 1 classifier is multinomial Naive Bayes. Despite being used for classification, it is a generative probabilistic classifier: it models token likelihoods conditioned on a class plus class priors, then applies Bayes’ rule for p(class | review). This is a useful correction to the misleading shortcut “all classifiers are discriminative.” Logistic regression, in contrast, directly models p(y | x).

Use a classifier for a bounded routing label, retrieval for matching evidence, and generation for composing language when the product needs it. A system can combine all three. For a bank support email, classify the request, retrieve the relevant policy under the user’s permissions, then generate a draft with citations and human review.

Naive Bayes score(c) = log P(c) + Σw count(w, review) × log P(w | c). With Laplace smoothing: P(w | c) = (count(w,c)+1)/(totalTokens(c)+|V|).

- The conditional-independence assumption makes the model inexpensive but ignores word order and context.
- “Not good” can fool a small bag-of-words model. Treat this as an experiment to run, not an accuracy claim.
- A normalized class score is not automatically calibrated confidence on unfamiliar inputs.

## Training, inference and a checkpoint

Training adjusts a model’s parameters using data. In gradient-based training, a forward pass produces predictions, the loss compares them with targets, backpropagation calculates gradients, and an optimizer changes weights. Not every ML model uses gradient descent: Naive Bayes learns counts and probabilities; a tree learns splits. Today we train counts explicitly and inspect them.

Inference uses an already trained artifact to produce an output for a new input. Loading a checkpoint is like loading versioned compiled behavior plus configuration, rather than deploying source code alone. The analogy is useful but incomplete: the artifact’s behavior also depends on tokenizer, preprocessing, library versions and prompt/context for LLM systems. A checkpoint is a saved state; a production artifact needs additional metadata and validation.

Parameters are learned state, such as weights, biases or token-class probabilities. Hyperparameters are configuration choices such as learning rate, tree depth or smoothing strength. A dataset contains examples. A batch is a subset processed together. An epoch is a pass through the chosen training set. The distinction is about the procedure: a value optimized in an outer loop may itself become a learned quantity in another setup.

In an ordinary chat request, adding conversation history changes context, not the model’s weights. Persistent memory may be stored externally and retrieved on later requests. Fine-tuning changes weights; RAG changes supplied evidence. Some specialized systems adapt online, so state your assumptions instead of saying inference can never involve learning.

Gradient update preview: θₜ₊₁ = θₜ − η∇θL. η is the learning rate. We derive the chain rule on Day 3 and backpropagation on Day 5.

## Data and the model lifecycle

Begin with a measurable decision: reduce missed critical reviews while bounding unnecessary staff review. Define the input, output, stakeholder, cost of mistakes and an existing baseline. Collect or generate a permitted dataset and document its source. Separate training, validation and test data before learning transformations. For forecasts use time-aware splits; for repeated customers consider group splits. Random splitting alone is not a universal leakage defense.

Use training data to fit the model and learned preprocessing. Use validation data for model and hyperparameter selection. Reserve the final test set for a later unbiased estimate. Repeatedly choosing based on the test score turns it into validation data in practice. A four-item classroom test is a functional demonstration with huge statistical uncertainty, not proof of production performance.

Package the artifact with dataset hash, training command, preprocessing version, label meanings, runtime dependencies and intended use. Evaluate representative slices and known adversarial cases. Deploy behind an authenticated boundary, observe quality and latency, investigate drift, and roll back or retrain with an explicit approval process. Drift means inputs or relationships changed; it does not always mean a model needs immediate retraining.

- Mistake: fitting a vocabulary or normalization step on the final test data. Fit the pipeline on training data only.
- Mistake: reporting training accuracy as generalization. Keep held-out examples separate.
- Mistake: treating “confidence ≥ 0.9” as universal safety. Select thresholds based on measured tradeoffs and calibration.
- Enterprise usage: customer-service triage, machine fault prediction, demand forecasts and account-risk queues each need different failure costs.

## An AI application is still a software system

Use your existing .NET instincts. The browser sends a typed request to an API; authentication establishes the actor; authorization constrains which records may be read. A model gateway or local inference adapter receives validated input and a versioned contract. For a retrieval system, authorization must shape document retrieval before evidence enters the model context. A later output filter cannot undo disclosure inside a prompt.

Keep model access behind a server when it needs provider secrets. The browser may run a deliberately downloaded local model or a no-key numerical teaching lab; that is a different execution boundary. Do not put a cloud API key into a public JavaScript bundle. Add request deadlines, bounded retries, rate limits and cancellation. If a model output asks to call a tool, validate arguments and the user’s authority in trusted code.

Observe stage-level traces: input validation, retrieval, model call, postprocessing and response streaming. Record model/prompt versions, latency, token usage where supplied and evaluation results. Avoid logging raw sensitive documents by default. A successful HTTP response can still be a failed AI task, so operational monitoring and task-quality monitoring must be separate.

The first hosted increment stores your learning records in this browser, with JSON export/import. Its visualizers compute actual small numerical examples, while model internals use labeled teaching weights. The downloadable FastAPI service runs the real Day 1 classifier locally. The hosted site does not remotely execute arbitrary Python, share progress across devices or secretly call paid model APIs.

- Architecture lab: step through identity, validation, features, inference and audit stages.
- Python: Pydantic validates the boundary and FastAPI handles HTTP. C#: records/DTOs, ASP.NET Core endpoint filters and dependency injection play comparable roles.
- Keep the model interface narrow: predict(input, modelVersion) → output + trace metadata. Treat provider output as untrusted data.

## CPU, GPU, TPU and NPU

A CPU is a flexible general-purpose processor suited to orchestration, parsing, database work and small-model inference. A GPU executes many similar numerical operations in parallel and is often efficient for large matrix multiplication and neural training. A TPU is a specialized accelerator family optimized for tensor workloads within its supported ecosystem. An NPU is a neural accelerator common in mobile and some laptop systems, but model/operator/runtime support varies by device.

A useful analogy is a workshop: a CPU is a flexible craftsperson, a GPU is many workers applying similar operations to different material, and a specialized accelerator is a purpose-built production line. Real performance still depends on memory bandwidth, batching, supported numerical types and data movement. “Has an NPU” is not evidence that your model will run on it.

Raw weight storage is approximately parameter count × bits per parameter / 8 bytes. A 1-billion-parameter model at 4 bits has about 0.5 GB of raw weight bits in decimal units, before quantization metadata, activations, runtime buffers, KV cache and operating-system memory. A 7-billion-parameter model at 16 bits needs about 14 GB just for raw weights. These are estimates, not measured device requirements.

Your older 8 GB laptop can run the small classifier and numerical labs. Selecting an LLM for Pocket Analyst requires benchmarking available RAM, storage, supported runtime, context length, latency and task quality on that actual machine. A phone adds thermal, battery, OS and memory constraints. No course should promise that every model runs efficiently on every device.

Raw weights (GB, decimal) ≈ parameters × precisionBits / 8 / 10⁹. Total inference memory > raw weights; training memory adds gradients and optimizer state.

## Roles, evidence and your path

Applied AI engineers turn model capabilities into dependable product behavior: data ingestion, retrieval, tool interfaces, evaluations and production services. AI Full Stack engineers also own the user experience and end-to-end application. ML engineers often spend more time on training, feature pipelines, deployment and model operations. Data scientists often focus on experiments, analysis and statistical modeling. Titles vary; the actual job description is more informative than the label.

Your declared experience covers APIs, web interfaces, relational storage, cloud services and enterprise integration. That is useful prior experience, not evidence that every AI-specific skill has been assessed. Your baseline for Python production patterns, ML mathematics, transformer mechanics, leakage-free evaluation, secure agents and device benchmarking remains unassessed until you demonstrate it.

The four portfolio projects build evidence progressively. Pocket Analyst is the flagship: local ingestion and analytics first, then validated language interfaces and a measured local model, with explicit consent for optional cloud processing. Start applications now at roughly two well-matched roles per weekday and two thoughtful networking messages, adjusted to available time. Filter out explicit citizenship or clearance requirements; unknown sponsorship stays unknown. Confirm H-1B transfer support directly with recruiting rather than inferring it from a generic work-authorization question.

- Day 1 career deliverable: select two target roles and write down one evidence gap for each.
- Do not add planned projects to your resume as completed work. Keep real employer work and future portfolio work distinct.
- A job offer in 30 days is not guaranteed. This program aims to produce assessable competence and credible evidence.

## Current technology without framework chasing

The source review dated November 30, 2026 supports a curriculum centered on retrieval, evaluation, typed tool boundaries, reasoning controls and production reliability. Provider documentation describes model-specific reasoning controls; do not assume one temperature or reasoning setting is supported across providers. Microsoft documents Agent Framework alongside an ecosystem that still includes Semantic Kernel integrations. MCP standardizes parts of model-to-tool integration; authorization and safe execution remain application responsibilities.

Established building blocks include supervised ML, transformer inference, retrieval, vector indexes, schema validation, container deployment and access control. Their exact implementation still needs evaluation. Reasoning budgets, multimodal input, compact open-weight models and agent frameworks are workload-dependent production options. Autonomous computer use, cross-organization multi-agent delegation, novel memory policies and advanced research retrieval approaches need tighter controls and baseline comparisons.

Long context does not eliminate retrieval, memory is not the same as training, quantization does not guarantee equal quality, and synthetic data is not automatically representative. On-device support must be measured. A2A addresses agent interoperability at a different boundary from MCP’s host/client/server data-and-tool integration. Protocol support alone does not establish a reliable business process.

- Official references appear below and in the technology center. Prices, context limits and release statuses must be reverified when choosing an actual model.
- No live model leaderboard or continuously running background refresh is implied in this increment.
- The job research manifest separates accessible descriptions, indexed extracts and unavailable pages; a search hit is not a verified open role.

## Python lab

```python
from collections import Counter
import math, re

TRAIN = [
    ("fresh delicious food friendly service", "positive"),
    ("great meal excellent service", "positive"),
    ("tasty pizza quick friendly staff", "positive"),
    ("loved the fresh food", "positive"),
    ("cold food slow rude service", "negative"),
    ("terrible meal long wait", "negative"),
    ("bad pizza rude staff", "negative"),
    ("disappointed cold food", "negative"),
]

def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower())

class ReviewModel:
    def fit(self, rows):
        self.labels = sorted({label for _, label in rows})
        self.vocab = set()
        self.counts = {c: Counter() for c in self.labels}
        self.docs = Counter()
        for text, label in rows:
            words = tokens(text)
            self.vocab.update(words)
            self.counts[label].update(words)
            self.docs[label] += 1
        self.total = len(rows)
        return self

    def predict(self, text):
        words = [w for w in tokens(text) if w in self.vocab]
        if not words:
            return {"label": "abstain", "reason": "No known tokens"}
        scores = {}
        for c in self.labels:
            denominator = sum(self.counts[c].values()) + len(self.vocab)
            scores[c] = math.log(self.docs[c] / self.total) + sum(
                math.log((self.counts[c][w] + 1) / denominator)
                for w in words
            )
        best = max(scores, key=scores.get)
        return {"label": best, "log_scores": scores, "known_tokens": words}

if __name__ == "__main__":
    model = ReviewModel().fit(TRAIN)
    for text in ["friendly tasty meal", "cold rude service", "not good", "xyz"]:
        print(text, model.predict(text))

```

## C# comparison

```csharp
// C# correspondence for the scoring stage, after training counts.
static double Score(
    string label, IEnumerable<string> knownTokens,
    IReadOnlyDictionary<string, int> classCounts,
    int classTokenTotal, int vocabularySize,
    int classDocs, int totalDocs)
{
    var score = Math.Log((double)classDocs / totalDocs);
    foreach (var token in knownTokens)
    {
        classCounts.TryGetValue(token, out var count);
        score += Math.Log((double)(count + 1) /
            (classTokenTotal + vocabularySize));
    }
    return score;
}
// Counter -> Dictionary<string,int>; dataclass/Pydantic -> record/DTO.
// Keep the same tokenizer, training vocabulary and smoothing in both runtimes.
// This is a scoring comparison, not a complete ASP.NET service.

```

## Exercises — attempt first

### 1. Train and freeze

Run the model, serialize counts and vocabulary to JSON, load it into a new process and predict a review. Assert that prediction does not mutate the learned counts.

### 2. Build a baseline

Implement a rules baseline with “cold”, “rude” and “terrible”. Compare it with the trained model on at least eight held-out examples, including negation and unknown words.

### 3. Trace a score

For “cold food”, calculate the class priors and smoothed token likelihoods by hand. Match your log scores to the program within 1e-9.

### 4. Add a safe API contract

Expose prediction through the included FastAPI service. Reject empty/oversized input, return model version and trace ID, and test the unknown-token abstention path.

### 5. Estimate memory and evaluate risk

Calculate raw weight storage for 1B parameters at 4/8/16 bits. Describe extra memory needs and draft a threat model for a review auto-response feature.

## Interview questions

1. How do AI, ML, deep learning and generative AI relate?
2. What distinguishes supervised and self-supervised learning?
3. Is every classifier discriminative?
4. What changes during training versus inference?
5. What is a parameter versus a hyperparameter?
6. What makes a checkpoint deployable?
7. Why separate validation and test sets?
8. How is an agent different from reinforcement learning?
9. Why are GPUs useful, and when might a CPU suffice?
10. Why does token probability not guarantee truth?
11. A supermarket needs next-week unit forecasts. Would you begin with an LLM?
12. A bank assistant cites a document from another tenant. What failed?
13. Your app remembers a user preference. Did the model train?
14. A small review model reports 100% on four examples. Can it go live unattended?
15. A customer demands an offline AI analyst on a 4 GB phone. What do you commit to?

## References

- [PyTorch — Learn the basics](https://docs.pytorch.org/tutorials/beginner/basics/intro.html): Tensors, datasets, autograd and a full training loop.
- [scikit-learn — model evaluation](https://scikit-learn.org/stable/modules/model_evaluation.html): Classification and regression metrics; verify metric assumptions.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762): Original transformer architecture; later models differ.
- [OpenAI — reasoning guide](https://developers.openai.com/api/docs/guides/reasoning): Reasoning controls are model-specific. Check capabilities before sending parameters.
- [Anthropic — building effective agents](https://www.anthropic.com/research/building-effective-agents): Workflow and agent patterns, including when to prefer simple systems.
- [MCP specification](https://modelcontextprotocol.io/specification/latest): Read the current protocol and security requirements; pin an implementation version.
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/): Current Microsoft agent architecture; compare with existing Semantic Kernel projects.
- [Azure AI Search — hybrid retrieval](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview): Full-text and vector retrieval with reciprocal rank fusion.
- [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/what-is-bedrock.html): Managed model service; availability and capabilities depend on model and region.
- [Hugging Face — LoRA](https://huggingface.co/docs/peft/main/en/conceptual_guides/lora): Low-rank adapters for parameter-efficient fine-tuning.
- [ONNX Runtime GenAI](https://onnxruntime.ai/docs/genai/): The Generate API documentation marks it as preview; validate the selected device.
- [Stanford AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report): Industry context, not a substitute for workload-specific model evaluation.
- [OWASP LLM security guidance](https://owasp.org/www-project-top-10-for-large-language-model-applications/): Threat categories and mitigations for AI applications.
- [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework): Risk governance rather than a product security certification.

## Completion checklist

- [ ] Run the trained classifier and inspect a prediction trace
- [ ] Compare at least two mistakes against a rules baseline
- [ ] Explain training, inference, context and external memory
- [ ] Complete the quiz and review misconceptions
- [ ] Attempt all five exercises before reading solutions
- [ ] Record a portfolio artifact and two relevant target roles