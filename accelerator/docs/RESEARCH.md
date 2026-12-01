# Role and technology research — November 30, 2026

## Method and limits

The initial search screened employer ATS links from Ashby, Lever and Greenhouse. Several Ashby pages returned only JavaScript shells; several Lever pages returned access errors. Those results are not counted as analyzed descriptions. The reproducible snapshot in `public/job-research.json` contains **31 readable employer postings** accessed through public web retrieval, with source URLs and verification date.

Retrieved passages may be incomplete. Keyword counts are **observed mentions in retrieved passages**, including some company context and preferred skills. They are lower-bound observations, not normalized mandatory-skill frequencies or a representative estimate of the US labor market. Several postings share employers, the sample favors applied/agent roles by design, and title/seniority varies. A readable page does not guarantee a vacancy remains open.

No recent applicant interview experience was independently verified. Practice questions are instructional material, not claimed reports of a particular employer's interviews. No release date, benchmark, price, context limit or device performance is invented.

## Findings that affect this course

Across the accessible examples, AI evaluation and agent work recur, accompanied by backend engineering, retrieval, security and deployment. Specific examples:

- [Capco, Mid Level AI Engineer](https://job-boards.greenhouse.io/capco/jobs/8178266): Python backend services, retrieval, orchestration and MCP familiarity.
- [GitLab, Agent Foundations](https://job-boards.greenhouse.io/gitlab/jobs/8704363002): Python platform work, graph orchestration and automated behavior checks.
- [Glean, Data and Evals](https://job-boards.greenhouse.io/gleanwork/jobs/4746908005): evaluation data, traces, calibrated judges and experiment infrastructure.
- [Bandwidth, Applied AI Engineer](https://job-boards.greenhouse.io/bandwidth/jobs/8285488): internal platforms, retrieval, containers and integrations. Inspect the posting for current location requirements.
- [Anthropic, Applied AI Engineer](https://job-boards.greenhouse.io/anthropic/jobs/5057647008): production application experience and customer-facing technical reasoning.

These examples support a production/applied focus. They do not establish that these roles are suitable or attainable for this learner without reviewing the complete requirements and demonstrated skills.

## Strengths and missing evidence

| Domain | Existing background supplied by learner | Evidence to produce |
| --- | --- | --- |
| Application engineering | .NET, APIs, Angular/React, SQL | AI boundary validation, async orchestration, quality failure handling |
| Cloud and delivery | Azure/AWS, Docker, Kubernetes, CI/CD | Measured AI deployment, rollout/rollback and quality gates |
| Retrieval | Basic embeddings, RAG and Azure AI Search | Labeled retrieval set, hybrid baseline comparison and ACL tests |
| Python | Existing language knowledge | Typed services, profiling, packaging and reproducible experiments |
| ML mathematics/training | Not yet assessed in this course | Gradient checks, leakage-free splits and model evaluation |
| Transformer internals | Not yet assessed | Shapes, masking, attention trace and tiny trained model |
| Agents/MCP | Not yet assessed | Authorized tools, bounded loops, approval/recovery and audit evidence |
| Local/hybrid inference | Product goal | Real-device memory/latency/quality benchmarks and privacy enforcement |

## Sponsorship and matching

Only an explicit employer statement supports a sponsorship-positive label. The Lab Automation Anthropic page includes such a statement with role/candidate caveats. Generic work-authorization questions do not establish transfer support. The safe default is unknown; ask recruiting about H-1B transfer support directly. Exclude roles whose explicit citizenship/active clearance requirements are incompatible. Rackner's reviewed mission role requires an active DoD Secret clearance. Public Trust language is a distinct requirement and must not be treated as the same clearance category.

Start with roughly two high-fit applications and two relevant networking messages per weekday. Prioritize Applied AI, AI Full Stack and AI Solutions roles; retain ML/platform specializations as stretch options based on demonstrated depth.

## Current technology conclusions

- Provider reasoning controls, structured outputs and tools require exact model/endpoint capability checks. A universal temperature/effort setting is unsafe.
- Microsoft documents Agent Framework; existing Semantic Kernel work should be evaluated on its actual integration and migration needs rather than discarded for a new brand name.
- MCP provides a protocol boundary; application identity, consent and authorization remain engineering responsibilities. A2A addresses a different agent interoperability boundary.
- Azure hybrid search combines text and vector retrieval, with reciprocal rank fusion. Assess retrieval quality on the actual corpus.
- PEFT/LoRA and compact local runtimes are useful options, not substitutes for appropriate data, compute and evaluation.
- ONNX Runtime's Generate API documentation is marked preview; compatibility and device support must be checked.
- Autonomous computer use, broad multi-agent collaboration and novel memory/retrieval research need stronger evaluations and bounded execution before adoption.

The reference shelf links official PyTorch, scikit-learn, OpenAI, Anthropic, Microsoft/Azure, AWS, Hugging Face, ONNX Runtime, Stanford, OWASP and NIST material, plus the original transformer paper. Provider pricing/model comparison is a fillable worksheet until exact model versions and workload benchmarks are verified.
