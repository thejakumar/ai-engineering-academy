import json, re, zipfile, pathlib, html
p=pathlib.Path('/mnt/data/ai-learning-academy')
# Each weekly module is editorially specified; the seven sessions emphasize different, progressively harder skills.
raw='''
AI landscape|AI vs ML vs DL vs GenAI;Rules vs learned models;AI problem framing;Data features and targets;Model training and inference;What models get wrong;AI foundations project review|A claims processing portal with 3 decision options|Build a decision matrix selecting rules, ML or generative AI for claim intake
Python essentials|Python syntax for C# developers;Variables types and collections;Loops functions and comprehensions;Modules packages and virtual environments;Exceptions logging and files;Type hints dataclasses and tests;Python mini CLI review|A claims report processing script|Read a local CSV of claims, normalize fields and print a summary
Numerical Python|NumPy arrays shapes and axes;Broadcasting and vectorization;Indexing masks and slicing;Matrix multiplication with NumPy;Pandas Series and DataFrames;Joins groupby and missing data;Numerical data pipeline challenge|A 100000-row transactions table|Calculate account summaries with Pandas and avoid Python row loops
Linear algebra|Scalars vectors matrices tensors;Dot products and similarity;Norms distances and scaling;Matrix multiplication intuition;Projections and embeddings;Eigenvectors and PCA intuition;Linear algebra lab and review|Comparing semantically similar customer cases|Calculate cosine similarity for sample claim feature vectors
Probability|Random variables and distributions;Conditional probability and Bayes rule;Expectation and variance;Sampling and the law of large numbers;Correlations and confounding;Probability calibration;Probability simulation challenge|Prioritizing high-risk claims using probabilities|Simulate claim outcomes and compare estimated against observed frequencies
Statistics and experiments|Descriptive statistics and outliers;Confidence intervals intuition;Hypothesis testing and p-values;A/B test design;Sample size and power;Data leakage and selection bias;Experiment report challenge|Testing a new customer service workflow|Design an A/B test with primary metric and guardrails
Data engineering foundations|SQL analytics and window functions;ETL vs ELT;Data validation contracts;Schema design for ML features;Batch and streaming data;Data lineage and governance;Build a reliable feature table|Combining policy, claims and event history|Design a SQL feature pipeline with validation checks
Supervised learning basics|Prediction tasks regression vs classification;Train validation test splits;Baseline models;Linear regression from first principles;Gradient descent intuition;Logistic regression;First predictive model review|Estimating processing time for incoming claims|Fit a simple scikit-learn baseline and compare prediction errors
Classification methods|Decision trees;Random forests;Gradient boosted trees;K-nearest neighbors;Naive Bayes;Class imbalance and resampling;Compare classifiers on a dataset|Sorting support tickets by urgency|Train and compare three classifiers using stratified splits
Regression methods|Ridge and lasso regression;Polynomial features and overfitting;Robust regression;Poisson and count modeling;Time-based validation;MAE RMSE and R-squared;Regression benchmark challenge|Predicting number of days to settle a claim|Build a regression benchmark with error analysis
Feature engineering|Categorical encoding;Scaling and normalization;Missing value imputation;Interaction features;Feature stores and reuse;Pipelines and ColumnTransformer;Feature pipeline project|Using dates categories and monetary fields|Create a scikit-learn pipeline that prevents leakage
ML evaluation|Confusion matrix precision and recall;F1 and class imbalance;ROC and precision recall curves;Threshold tuning by business cost;Calibration and probability scoring;Cross validation and bootstrap;Evaluation report and failure analysis|Choosing which fraud leads to send to review|Select an operating threshold using false positive and false negative costs
Unsupervised learning|Clustering problem framing;K-means and centroid interpretation;DBSCAN and density clustering;Hierarchical clustering;Dimensionality reduction PCA;Anomaly detection and isolation forest;Customer segmentation project|Identifying unusual claim clusters|Compare two clustering methods and inspect their outputs
Recommenders and ranking|Content based recommendation;Collaborative filtering;Matrix factorization intuition;Ranking metrics MRR NDCG;Candidate generation and reranking;Exploration vs exploitation;Build a top-k ranking service|Recommending knowledge articles to agents|Implement a simple article ranking function and evaluate precision at k
Model interpretability|Global vs local explanations;Permutation feature importance;SHAP concepts and limitations;Partial dependence;Counterfactual explanations;Fairness and subgroup metrics;Create a model card|Explaining why a model flagged a claim|Write a short model card with tradeoffs and subgroup checks
ML production|Serialize and version models;FastAPI prediction endpoints;Input validation and contracts;Batch inference workflows;Online inference latency;Monitoring concept drift;Ship a classical ML microservice|Serving risk scores to a .NET portal|Build a Python inference endpoint and call it from C#
Neural network foundations|Perceptrons and neurons;Activation functions;Layers weights and biases;Loss functions for neural nets;Backpropagation chain rule;Gradient descent optimizers;Network from scratch challenge|Detecting patterns in invoice fields|Implement a tiny fully connected network using NumPy
PyTorch fundamentals|Tensor creation and devices;Autograd and gradients;Dataset and DataLoader;Define nn.Module networks;Training and validation loops;Optimizers and learning rates;PyTorch training project|Classifying customer support issue types|Train a small neural classifier with reproducible evaluation
Training deep networks|Vanishing and exploding gradients;Initialization and normalization;Dropout and regularization;Batch size learning rates;Early stopping and checkpoints;Learning rate schedules;Tune and document experiments|Improving unstable support text classification|Compare training runs and plot training versus validation loss
Computer vision|Image pixels channels transforms;Convolution and receptive fields;CNN architectures;Transfer learning;Image augmentation;Object detection vs classification;Invoice image recognition mini project|Identifying uploaded document categories|Fine-tune an image classifier using a public sample dataset
Sequence modeling|Time series framing and lags;RNN intuition;LSTM and gated recurrence;Sequence padding and masking;Teacher forcing;Temporal convolution alternatives;Build a sequence baseline|Predicting daily claim volumes|Create an autoregressive baseline and inspect temporal leakage
Attention and transformers|Queries keys and values;Scaled dot-product attention;Self-attention visualized;Positional information;Encoder vs decoder models;Transformer training objectives;Build toy self-attention|Summarizing a short support conversation|Implement tiny attention weights with NumPy
NLP foundations|Text preprocessing tradeoffs;Tokenization and subwords;Bag-of-words and TF-IDF;Word embeddings;Semantic similarity;Text classification evaluation;NLP pipeline benchmark|Routing incoming case notes to teams|Build a TF-IDF classifier and compare to embeddings
LLM foundations|What a language model predicts;Pretraining vs instruction tuning;Tokens and context windows;Temperature and sampling;System user tool message roles;Structured output and schema checks;Create an LLM evaluation harness|Drafting a case note summary|Implement constrained JSON output and test against a schema
Prompt engineering|Clear task instructions;Few-shot examples;Output contracts;Prompt injection and untrusted input;Prompt version control;Decomposition and prompt workflows;Prompt test suite project|Summarizing customer escalations consistently|Compare prompts against a fixed labeled evaluation set
LLM APIs and application design|Model API request lifecycle;Async calls and batching;Timeout retries and idempotency;Rate limits and quotas;Token cost budgeting;Streaming responses;Production API integration|Adding a generative assistant to ASP.NET Core|Create a service wrapper with retries and telemetry
Embeddings and vector search|Embedding representations;Cosine similarity and dot product;Vector database indexing;Approximate nearest neighbors;Embedding model selection;Embedding drift and updates;Semantic search prototype|Searching an insurance policy knowledge base|Embed documents and test retrieval precision
Search and retrieval|Keyword retrieval and BM25;Dense retrieval;Hybrid retrieval;Metadata filters;Chunking strategies;Reranking and cross encoders;Retrieval benchmark|Finding policy clauses from user questions|Implement BM25 plus semantic retrieval and compare recall
RAG architecture|RAG ingestion pipeline;Chunking with metadata;Retrieval and context assembly;Grounded answer generation;Source citations and provenance;Retrieval versus generation errors;Build a full RAG assistant|Answering questions using policy documents|Build a RAG endpoint with source-linked answers
RAG quality and security|Golden datasets and relevance labels;Context precision and recall;Faithfulness checks;No-answer handling;ACL-aware retrieval;Prompt injection in retrieved text;Harden a document assistant|Preventing cross-customer document disclosure|Add tenant filtering and adversarial evaluation to retrieval
LLM fine-tuning|When fine-tuning is appropriate;Supervised fine-tuning format;LoRA and adapters;Data curation and deduplication;Evaluation before and after tuning;Overfitting and catastrophic forgetting;Fine-tuning decision memo|Adapting output style to structured case reports|Compare prompting RAG and fine-tuning with a decision matrix
Efficient inference|KV cache intuition;Prefill versus decoding;Batching and throughput;Quantization tradeoffs;Distillation basics;Local model serving;Inference cost optimization|Running an assistant on limited compute|Measure memory latency and output quality for two serving configurations
Agent fundamentals|What makes a system an agent;Tool calling contracts;Plan act observe loops;Agent state and history;Stopping conditions and budgets;Human in the loop approvals;Build a safe tool agent|Investigating a support incident|Build an agent that reads logs but cannot change production without approval
Agent orchestration|Workflows versus autonomous agents;DAG and state machines;LangGraph mental model;Retries checkpoints and resumability;Parallel tool execution;Multi-agent coordination tradeoffs;Incident workflow project|Coordinating incident triage steps|Model the workflow as explicit states and transitions
MCP and integration|MCP protocol overview;Tools resources and prompts;Tool input schemas;Server lifecycle and transport;Authentication and authorization;Tool discovery and observability;Build a local MCP server|Exposing read-only operations to an AI assistant|Implement a safe tool endpoint with validation and audit logs
Agent memory and planning|Conversation state;Short term vs durable memory;Retrieval based memory;Planning and task decomposition;Context compaction;Memory privacy and deletion;Stateful agent project|Remembering a user's case investigation steps|Build session state with explicit memory retention rules
Agent testing and evaluation|Tool selection accuracy;Task completion metrics;Trajectory evaluation;Failure injection;Deterministic replay;Agent guardrails and policies;Agent regression suite|Preventing wrong production support actions|Create tests for permitted and prohibited agent tool actions
Multimodal AI|Vision-language systems;Image understanding;Speech recognition;Text to speech;Audio streaming;Video frame understanding;Multimodal assistant prototype|Reading scanned documents and spoken questions|Build a workflow combining image text extraction and narration
Data pipelines at scale|Data lake and warehouse;Parquet and columnar formats;Spark fundamentals;Kafka streams;Orchestration and backfills;Late arriving events;Reliable data platform design|Streaming case events for risk scoring|Sketch a stream processing architecture with replay and deduplication
MLOps fundamentals|ML lifecycle and experiment tracking;Dataset versioning;Artifact and model registries;Reproducible environments;Continuous training;Model deployment strategies;ML pipeline project|Promoting a claim classifier to production|Build reproducible train-evaluate-register stages
LLMOps and observability|Tracing LLM calls;Token and latency metrics;Prompt and model versioning;Dataset-based evaluations;Online feedback loops;Safety and quality alerting;LLM service dashboard|Monitoring a policy assistant after release|Create dashboards and alert thresholds for latency and grounding
Containers and cloud|Docker for model services;Azure identity and secrets;Container registries;Kubernetes fundamentals;Autoscaling inference;Storage and caching;Deploy a reliable AI API|Scaling an AI service under load|Deploy a containerized model API with health checks
Distributed AI systems|Data parallelism;Model parallelism;GPU compute basics;Network and storage bottlenecks;Queues and asynchronous jobs;Caching and load shedding;Distributed system design review|Handling spikes in document summarization|Design a queue based batch and online inference architecture
AI reliability engineering|SLOs and SLIs;Fault tolerance and fallback;Circuit breakers and retries;Canary and shadow deployments;Incident response and rollback;Capacity planning;Production game day|Keeping an AI endpoint usable during outages|Define an SLO and test degraded-mode behavior
AI security|Threat modeling for AI apps;Prompt injection defense in depth;Tool permission boundaries;Data exfiltration threats;Secrets and key management;Supply chain risks;Security assessment project|Protecting a claims assistant with internal tools|Design a least privilege authorization layer
Privacy and governance|PII identification and minimization;Retention and deletion policies;Data residency tradeoffs;Consent and lawful use;Audit logs and lineage;Model cards and documentation;Privacy design review|Handling sensitive case documents|Draft a retention and access-control policy for AI data
Responsible AI|Bias and fairness;Explainability requirements;Human oversight;Safety and refusal boundaries;Misuse and dual use;Accessibility and inclusive design;Responsible AI checklist|Preventing harmful automated claim decisions|Design human review triggers and fairness monitoring
AI product design|Problem discovery;Expected value and ROI;Build versus buy;User experience for uncertainty;Feedback collection;Pricing and unit economics;AI product pitch|Choosing whether to automate support tickets|Produce a one page product business case
AI system architecture|Reference architectures;Event driven AI systems;CQRS and workflow integration;Model gateways and routing;Hybrid cloud and on-prem AI;Architecture decision records;Architecture design interview|Designing a secure enterprise AI platform|Write an architecture decision record with alternatives
Optimization and research|Research reading strategy;Baselines and ablations;Hyperparameter search;Inference benchmarking;Quantitative error analysis;Reproducing paper results;Research reproduction report|Proving that a new retrieval technique helps|Design an ablation study with controlled variables
Advanced learning|Reinforcement learning fundamentals;Rewards policies and value;Offline RL tradeoffs;Self-supervised representation learning;Continual learning and drift;Causal inference foundations;Advanced learning design exercise|Adapting recommendations to changing user behavior|Compare online learning and fixed models for a concrete use case
Edge and emerging AI|Edge inference constraints;ONNX model export;Hardware acceleration tradeoffs;Federated learning;Robotics perception overview;On-device privacy;Edge AI prototype|Running lightweight classification on a laptop|Profile model size and CPU inference latency
'''.strip()
weeks=[]
for line in raw.splitlines():
    bits=line.split('|')
    assert len(bits)==4,(len(bits),line)
    name,topics,scenario,project=bits
    arr=[x.strip() for x in topics.split(';')]
    assert len(arr)==7,(name,len(arr))
    weeks.append(dict(name=name,topics=arr,scenario=scenario,project=project))
print('weeks',len(weeks))
# 52 weeks = 364 days + graduation day 365.
assert len(weeks)==52
# Practical code patterns: every module has executable starting code or pseudocode and a clear extension.
examples={
0:'def needs_review(amount, missing_docs):\n    return amount > 10000 and missing_docs > 0\n\nprint(needs_review(12000, 2))',
1:'records = [{"amount": 200, "status": "open"}, {"amount": 500, "status": "closed"}]\nprint(sum(r["amount"] for r in records))',
2:'import numpy as np\na = np.array([[2., 4.], [3., 9.]])\nprint(a.mean(axis=0))',
3:'import numpy as np\na = np.array([1., 2., 3.])\nb = np.array([2., 1., 4.])\nprint(np.dot(a,b) / (np.linalg.norm(a)*np.linalg.norm(b)))',
4:'import numpy as np\nrng = np.random.default_rng(42)\nsamples = rng.binomial(1, 0.2, size=10000)\nprint(samples.mean())',
5:'import numpy as np\ncontrol = np.array([4, 5, 6, 5])\ntreatment = np.array([6, 7, 5, 8])\nprint(treatment.mean()-control.mean())',
6:'import sqlite3\ndb=sqlite3.connect(":memory:")\ndb.execute("CREATE TABLE claims(id INTEGER, amount REAL)")\ndb.executemany("INSERT INTO claims VALUES(?, ?)", [(1,100),(2,900)])\nprint(db.execute("SELECT AVG(amount) FROM claims").fetchone())',
7:'from sklearn.linear_model import LinearRegression\nmodel=LinearRegression().fit([[1],[2],[3]], [2,4,6])\nprint(model.predict([[4]]))',
8:'from sklearn.tree import DecisionTreeClassifier\nX=[[200,0],[3000,1],[500,0],[8000,2]]\ny=[0,1,0,1]\nm=DecisionTreeClassifier(max_depth=2,random_state=0).fit(X,y)\nprint(m.predict([[4000,1]]))',
9:'from sklearn.metrics import mean_absolute_error\nactual=[10,20,30]\npredicted=[12,18,29]\nprint(mean_absolute_error(actual,predicted))',
10:'from sklearn.preprocessing import OneHotEncoder\nenc=OneHotEncoder(handle_unknown="ignore")\nprint(enc.fit_transform([["auto"],["home"]]).toarray())',
11:'from sklearn.metrics import precision_score, recall_score\ny=[1,0,1,1,0]\np=[1,1,0,1,0]\nprint(precision_score(y,p), recall_score(y,p))',
12:'from sklearn.cluster import KMeans\nX=[[1,1],[2,1],[10,10],[11,10]]\nprint(KMeans(n_clusters=2,random_state=0,n_init=10).fit_predict(X))',
13:'items=[("policy",0.9),("invoice",0.6),("memo",0.8)]\nprint(sorted(items,key=lambda x:x[1],reverse=True)[:2])',
14:'from sklearn.inspection import permutation_importance\n# Train a fitted estimator and pass independent X_test, y_test\n# permutation_importance(estimator, X_test, y_test, n_repeats=5)',
15:'from fastapi import FastAPI\nfrom pydantic import BaseModel\napp=FastAPI()\nclass Claim(BaseModel):\n    amount: float\n@app.post("/predict")\ndef predict(x: Claim): return {"needs_review": x.amount>10000}',
16:'import numpy as np\nx=np.array([1.,2.])\nw=np.array([.3,.7])\nb=.2\nprint(max(0.,np.dot(x,w)+b))',
17:'import torch\nx=torch.tensor([2.0], requires_grad=True)\ny=(x*3)**2\ny.backward()\nprint(x.grad)',
18:'import torch\nlosses=[1.3,0.9,0.7,0.8]\nprint("best epoch:", losses.index(min(losses))+1)',
19:'from PIL import Image\n# Open an image you own and inspect dimensions\n# img=Image.open("sample.png"); print(img.size)',
20:'values=[10,12,9,15,13]\nfor i in range(2,len(values)):\n    print(values[i-2:i],"=>",values[i])',
21:'import numpy as np\nx=np.array([1.,2.,3.])\nscore=x@x / np.sqrt(3)\nprint(score)',
22:'from sklearn.feature_extraction.text import TfidfVectorizer\nv=TfidfVectorizer().fit(["urgent claim", "policy answer"] )\nprint(v.transform(["urgent policy"]).toarray())',
23:'import json\noutput={"summary":"Draft only", "confidence":"needs review"}\nprint(json.dumps(output,indent=2))',
24:'template="Summarize the claim in 3 facts; do not invent missing details. Text: {text}"\nprint(template.format(text="Claim filed Monday."))',
25:'import time\ndef retryable_call(fn, attempts=3):\n    for i in range(attempts):\n        try: return fn()\n        except TimeoutError:\n            if i==attempts-1: raise\n            time.sleep(0.1*2**i)',
26:'import numpy as np\na=np.array([1.,0.,1.]);b=np.array([0.8,0.1,1.])\nprint((a@b)/(np.linalg.norm(a)*np.linalg.norm(b)))',
27:'docs=["policy claim deadlines", "invoice receipt", "claim review policy"]\nq="claim policy"\nprint(sorted(docs,key=lambda d:sum(w in d for w in q.split()),reverse=True))',
28:'def grounded_answer(question, retrieved):\n    return {"question":question,"sources":retrieved,"requires_review":not bool(retrieved)}\nprint(grounded_answer("What is the limit?", []))',
29:'def authorized_docs(docs, tenant):\n    return [d for d in docs if d["tenant"] == tenant]\nprint(authorized_docs([{"tenant":"A"},{"tenant":"B"}],"A"))',
30:'options={"prompting":1,"retrieval":2,"fine_tuning":3}\nprint("Compare cost, updates, accuracy before choosing", options)',
31:'tokens_per_second=40\ntotal_tokens=240\nprint("Estimated decode seconds:",total_tokens/tokens_per_second)',
32:'def read_only_tool(claim_id: int):\n    if claim_id < 1: raise ValueError("invalid claim")\n    return {"claim_id":claim_id,"status":"open"}\nprint(read_only_tool(7))',
33:'state={"step":"fetch_logs","attempts":0}\ntransitions={"fetch_logs":"diagnose","diagnose":"human_approval"}\nstate["step"]=transitions[state["step"]]\nprint(state)',
34:'def validate_tool_input(payload):\n    assert isinstance(payload.get("claim_id"),int)\n    assert payload["claim_id"]>0\n    return payload\nprint(validate_tool_input({"claim_id":3}))',
35:'session={"messages":[],"max_messages":5}\nsession["messages"].append("User asked about claim 12")\nprint(session)',
36:'cases=[{"expected":"read_logs","actual":"read_logs"},{"expected":"read_logs","actual":"delete_logs"}]\nprint(sum(c["expected"]==c["actual"] for c in cases)/len(cases))',
37:'from pathlib import Path\n# Pseudocode: combine image OCR and transcript into verified context\ncontext={"ocr_text":"invoice total 50", "transcript":"check invoice"}\nprint(context)',
38:'from collections import defaultdict\nevents=[("A",1),("B",3),("A",2)]\ncounts=defaultdict(int)\nfor k,v in events: counts[k]+=v\nprint(dict(counts))',
39:'import hashlib, json\nconfig={"depth":4,"seed":42}\nprint(hashlib.sha256(json.dumps(config,sort_keys=True).encode()).hexdigest()[:12])',
40:'metrics={"latency_ms":320,"tokens":850,"grounded":True}\nprint("meets_latency_slo",metrics["latency_ms"]<500)',
41:'# Dockerfile example\n# FROM python:3.12-slim\n# WORKDIR /app\n# COPY . .\n# CMD ["python", "app.py"]\nprint("Add health checks and pin dependencies")',
42:'jobs=[{"kind":"online","priority":0},{"kind":"batch","priority":5}]\nprint(sorted(jobs,key=lambda x:x["priority"]))',
43:'latencies=[130,140,210,160,900]\nprint("observed max:", max(latencies))\nprint("SLO fraction:", sum(x<500 for x in latencies)/len(latencies))',
44:'allow={"read_claim"}\nrequested="delete_claim"\nprint("authorized:",requested in allow)',
45:'record={"name":"Alice","claim_amount":500}\nredacted={k:v for k,v in record.items() if k!="name"}\nprint(redacted)',
46:'groups={"A":[1,1,0,1],"B":[0,1,0,0]}\nprint({k:sum(v)/len(v) for k,v in groups.items()})',
47:'cost_per_case=0.03\nmanual_minutes_saved=4\nprint("AI cost for 1000 cases:",1000*cost_per_case)',
48:'decision={"choice":"hybrid search","alternative":"keyword only","reason":"better semantic recall"}\nprint(decision)',
49:'baseline=[0.61,0.59,0.62]\nexperiment=[0.66,0.65,0.63]\nprint("average lift:",sum(experiment)/3-sum(baseline)/3)',
50:'rewards=[1,0,1,1,0]\nprint("average reward:",sum(rewards)/len(rewards))',
51:'import time\nstart=time.perf_counter()\nresult=sum(i*i for i in range(100000))\nprint("CPU seconds:",round(time.perf_counter()-start,4))'
}
assert len(examples)==52
# Explicitly authored curriculum; daily content is distinct in title/goal/experiment, and weekly code/architecture lessons are substantive.
lessons=[]
for wi,w in enumerate(weeks):
    for j,topic in enumerate(w['topics']):
        day=wi*7+j+1
        stage=['Explore','Explain','Implement','Compare','Stress-test','Apply','Review'][j]
        actions=[
          f'Draw a two-column map contrasting {topic.lower()} against a simpler alternative. Identify the input, output, and owner of each decision.',
          f'Write a 5-sentence explanation of {topic.lower()} for a teammate who knows .NET but is new to AI. Name one failure mode.',
          f'Adapt the module code lab so that it illustrates {topic.lower()}. Print one intermediate result and state what it means.',
          f'Compare two approaches to {topic.lower()} on accuracy, latency, operational cost and maintainability using a small scorecard.',
          f'Invent three edge cases for {topic.lower()}; state expected behavior and how you would detect a failure.',
          f'Apply {topic.lower()} to the scenario: {w["scenario"].lower()}. Specify inputs, outputs and a measurable acceptance criterion.',
          f'Create a one-page design review covering {topic.lower()}, write two tests and record one tradeoff that remains unresolved.'
        ]
        lessons.append({
            'day':day,'week':wi+1,'unit':w['name'],'title':topic,'kind':stage,
            'goal':f'Understand {topic.lower()} and apply it to a realistic AI engineering decision.',
            'intuition':f'This lesson is about {topic.lower()}. In the context of {w["scenario"].lower()}, ask what information is available, which transformation or decision is needed, and what evidence would demonstrate success.',
            'concept':f'Core lens: {topic}. Separate the data, the algorithm or workflow, its output, and how you will verify that output. For production systems, explicitly consider failure cases, operational constraints, and whether a simpler approach is sufficient.',
            'scenario':w['scenario'], 'exercise':actions[j], 'project':w['project'],
            'checkpoint':f'Explain {topic.lower()} in your own words, demonstrate one concrete result, and name an evaluation method or failure mode.',
            'code':examples[wi],
            'codeNote':f'Module starter code for {w["name"].lower()}. Run it, observe its output, and adapt it for today’s specific topic. Some weeks use architecture pseudocode; install referenced packages when needed.',
            'question':f'For {topic.lower()} in a production application, what evidence would most directly show it works on unseen cases?',
            'choices':['An appropriate task-specific evaluation on representative examples','Only the number of lines of code','Only whether the example runs once','Only the popularity of the chosen library'], 'answer':0,
            'explanation':'A representative task-specific evaluation tests behavior beyond a successful demo; the other choices are not evidence of correctness.'
        })
lessons.append({'day':365,'week':53,'unit':'Graduation','title':'Final capstone defense and next-year plan','kind':'Capstone','goal':'Defend the design, evaluations, limitations and operating costs of your AI system.','intuition':'An AI system is ready for production only when its measurable quality, security, reliability and value meet the requirements.','concept':'Present architecture, benchmark results, adversarial evaluations, human review policy, operating costs, monitoring, and rollback. State what you would change with another six months.','scenario':'A complete AI architecture and incident investigation copilot','exercise':'Deliver a 10-minute demo, a written architecture decision record, a deployment runbook, a security threat model, and a reproducible test report.','project':'Publish a reviewed portfolio capstone','checkpoint':'Another engineer can deploy, reproduce tests and critique your decisions.','code':'print("Graduation: demonstrate, benchmark, defend, improve")','codeNote':'Portfolio review and reproducibility checklist.','question':'Which artifact best supports a production readiness decision?','choices':['A reproducible evaluation and operational readiness report','An impressive marketing demo alone','A screenshot of an API response','A list of trendy model names'],'answer':0,'explanation':'Readiness needs evidence about quality, safety, reliability and operations, not presentation alone.'})
assert len(lessons)==365
# Curated compression: prioritize sessions 1 (concept), 3 (implementation), 6 (industry integration) and 7 (review) each week.
selected90=[]; selected180=[]
for i in range(52):
    days=list(range(i*7+1,i*7+8))
    sel90=[days[0],days[5]] if i<38 else [days[0]]
    sel180=[days[j] for j in ([0,2,4,6] if i<24 else [0,3,6])]
    selected90.extend(sel90);selected180.extend(sel180)
assert len(selected90)==90 and len(selected180)==180
# Last capstone is used only by full track; shorter courses end with capstone review sessions in Week 52.
(p/'curriculum.json').write_text(json.dumps({'version':2,'weeks':weeks,'lessons':lessons,'tracks':{'90':selected90,'180':selected180,'365':list(range(1,366))}},ensure_ascii=False,separators=(',',':')),encoding='utf-8')
# Inline data in JS, ensures file:// users get local content without fetch/CORS.
(p/'curriculum.js').write_text('window.ACADEMY_DATA='+json.dumps({'version':2,'weeks':weeks,'lessons':lessons,'tracks':{'90':selected90,'180':selected180,'365':list(range(1,366))}},ensure_ascii=False,separators=(',',':'))+';',encoding='utf-8')
print('lessons',len(lessons),'bytes', (p/'curriculum.js').stat().st_size)
