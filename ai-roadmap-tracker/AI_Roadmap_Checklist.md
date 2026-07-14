# AI Developer & Architecture Roadmap — Progress Checklist
## Tick ☐ → ☑ when done. ~2–3 hours per session.

**Rule:** finish the practice before moving on.  
**If behind:** use a session for revision — do not skip milestones.

---

## Phase 0 — Foundations

### Setup + Python basics
☐ Install Python, VS Code/Cursor, Git
☐ Create a `ai-learning` folder + first Git repo
☐ Write 5 tiny Python scripts (vars, loops, functions)
☐ Lists, dicts, sets, tuples
☐ Functions + modules
☐ Practice: file read/write JSON
☐ Classes, objects, inheritance
☐ Clean code habits (naming, small functions)
☐ Practice: mini student/library class project
---

### NumPy, Pandas, Visualization
☐ Arrays, indexing, broadcasting
☐ Vector/matrix ops
☐ Practice: rewrite a loop with NumPy
☐ DataFrames, filter, groupby, merge
☐ Missing values + basic EDA
☐ Practice: clean one CSV dataset
☐ Matplotlib basics
☐ Seaborn charts (hist, box, heatmap)
☐ Practice: EDA notebook on a public dataset
☐ Push notes to GitHub
---

### Git, Linux, APIs
☐ Git add/commit/branch/push/pull
☐ Linux basics: cd, ls, grep, pipes
☐ Practice: clone + edit + push a repo
☐ HTTP methods (GET/POST)
☐ Call a public REST API with Python
☐ Parse JSON responses
---

### CS basics
☐ Arrays, linked lists, stacks, queues
☐ Time/space complexity (Big-O)
☐ Practice: 5 easy DSA problems
☐ Hash maps, trees, recursion intro
☐ Searching + sorting intuition
☐ Practice: 5 more easy/medium problems
☐ SELECT, WHERE, JOIN, GROUP BY
☐ Practice: write 10 SQL queries
☐ Intro NoSQL idea (documents vs tables)
☐ HTTP / REST concepts
☐ Status codes, headers, auth token idea
☐ Practice: build a tiny FastAPI “hello” endpoint
---

### Math for ML
☐ Vectors, matrices
☐ Dot product intuition
☐ Practice: NumPy matrix multiply
☐ Eigenvalues / eigenvectors (intuition)
☐ Why this matters in PCA/ML
☐ Distributions, mean/variance
☐ Expectation basics
☐ Practice: compute stats on a dataset
☐ Bayes theorem intuition
☐ Conditional probability examples
☐ Practice: spam/no-spam Bayesian toy example
☐ Derivatives, gradients
☐ Chain rule intuition
☐ Practice: derivative of simple loss by hand
☐ Gradient descent
☐ Convex vs non-convex (intuition)
☐ Practice: GD from scratch on y = wx + b
---

### Phase 0 checkpoint
☐ Recap Math + Python + CS
☐ Phase 0 complete ✅
☐ Prep: install scikit-learn, open Jupyter
---

## Phase 1 — Classical ML

### Core ML concepts
☐ Supervised vs unsupervised vs RL
☐ Train / validation / test split
☐ Overfitting + bias–variance
☐ Feature engineering basics
☐ Scaling, encoding, missing values
☐ Practice: preprocess a tabular dataset
☐ Accuracy, precision, recall, F1
☐ ROC-AUC + RMSE
☐ Practice: compute metrics on a toy model
---

### Algorithms
☐ Linear regression intuition + assumptions
☐ Fit with scikit-learn
☐ Practice: housing price starter
☐ Logistic regression + probability threshold
☐ Practice: binary classification notebook
☐ KNN + Naive Bayes — when to use each
☐ Train both on same dataset and compare metrics
☐ Decision trees — how splits work + overfitting
☐ Practice: visualize a tree
☐ Random Forest — bagging + feature importance
☐ Practice: RF vs Decision Tree
☐ Gradient Boosting — XGBoost / LightGBM intuition
☐ Key hyperparameters
☐ Practice: boost a tabular model
☐ SVM intuition
☐ K-Means clustering
☐ Practice: cluster a dataset + plot
☐ PCA dimensionality reduction
☐ Ensemble methods overview
☐ Practice: PCA before classification
---

### Tools + milestone
☐ Scikit-learn Pipeline + ColumnTransformer
☐ Model registry concept (what/why)
☐ Practice: full pipeline train-eval
☐ Build end-to-end tabular project (housing / churn / fraud)
☐ Write README: problem → data → model → metrics
☐ Phase 1 complete ✅
---

## Phase 2 — Deep Learning

### Neural net foundations
☐ Neuron, layers, forward pass
☐ Perceptron → MLP intuition
☐ Practice: draw a small network on paper
☐ ReLU, sigmoid, softmax
☐ MSE / Cross-entropy
☐ Practice: pick loss for class vs regression
☐ Backpropagation / gradient flow idea
☐ Common failure modes
☐ Dropout, batch norm, weight decay
☐ Practice: train with/without dropout
☐ SGD, Adam, AdamW
☐ Learning rate schedules
☐ Practice: LR experiment on tiny MNIST/CIFAR subset
---

### PyTorch + architectures
☐ Tensors, autograd, Dataset/DataLoader
☐ First training loop
☐ Practice: MLP on MNIST
☐ CNNs — convolutions, pooling, vision pipeline
☐ Practice: CNN image classifier
☐ RNN / LSTM / GRU — sequence modeling idea
☐ Practice: tiny text/sequence model
☐ Attention / self-attention
☐ Why transformers beat RNNs
☐ Encoder / decoder / encoder-decoder
☐ Positional encoding intuition
☐ Practice: Hugging Face “hello transformer”
☐ Autoencoders / VAEs — reconstruction idea
☐ GANs — generator vs discriminator intro
---

### Frameworks + milestone
☐ PyTorch daily workflow
☐ Optional Keras look
☐ Hugging Face Transformers basics
☐ Image classifier (scratch + pretrained)
☐ Text classifier (scratch or pretrained)
☐ Phase 2 complete ✅
---

## Phase 3 — Modern AI / Generative AI

### NLP & LLMs
☐ Tokens vs words
☐ Embedding vectors idea
☐ Practice: tokenize sample text
☐ Pretrain vs fine-tune — what each stage learns
☐ When to fine-tune
☐ Notes: base vs instruct models
☐ Clear instructions, examples, constraints
☐ System vs user prompts
☐ Practice: 10 prompts for one task, compare quality
☐ Instruction tuning + RLHF/DPO (conceptual)
☐ Why aligned models behave better
☐ Hallucination, groundedness
☐ Latency + cost
☐ Practice: score 10 model answers manually
☐ Call OpenAI / Anthropic / Gemini (or one provider)
☐ Streaming responses
☐ Practice: mini Q&A CLI app
---

### RAG + Agents
☐ Why RAG exists
☐ Index → retrieve → generate
☐ Practice: flowchart of your RAG design
☐ Chunk size / overlap tradeoffs
☐ Embedding model choice
☐ Practice: chunk a PDF/markdown set
☐ FAISS or Chroma first
☐ Intro: Pinecone / Weaviate / pgvector
☐ Practice: store + query embeddings
☐ Docs Q&A over your own files
☐ Cite sources in answers
☐ Practice: basic evaluation set (10 questions)
☐ Tools, planning, memory
☐ Practice: agent that can call 1–2 tools
☐ Log each tool call
☐ LangChain or LlamaIndex basics
☐ Also try raw SDK for control
☐ Practice: rewrite one flow both ways
---

### Multimodal + GenAI stack
☐ CLIP / LLaVA-style vision-language idea
☐ Practice: image → caption/Q&A demo
☐ ASR / TTS overview + Whisper-class ASR idea
☐ Image/video generation concepts (Diffusion)
☐ Llama / Mistral / Qwen / Gemma overview
☐ Quantization idea for local runs
☐ Practice: run one small local model if possible
☐ Polish tool-using agent (memory + tools + prompts)
☐ Failure cases (loops, bad tools) + improve logging
---

### Phase 3 milestone
☐ Production-like RAG chatbot ready
☐ Tool-using agent working
☐ README with architecture diagram
☐ Measure groundedness / latency / cost
☐ Phase 3 complete ✅
---

## Phase 4 — AI Engineering

### LLMOps / MLOps
☐ DVC concept (data versioning)
☐ MLflow or W&B experiment tracking
☐ Practice: log one experiment run
☐ FastAPI inference endpoint
☐ Intro: vLLM / TGI / TorchServe
☐ Practice: serve a small model or stub
☐ Test + lint + deploy pipeline idea
☐ Prompt/version management
☐ Practice: GitHub Actions skeleton
☐ Drift, latency, cost, quality monitoring
☐ Guardrails & safety filters
☐ Practice: add basic request logging
---

### Backend + cloud
☐ Async pipelines
☐ Caching, rate limits
☐ Queues (Redis / Celery idea)
☐ Auth + multi-tenant design basics
☐ Logs, traces, metrics
☐ Practice: protect one API route
☐ Dockerfile for your API
☐ Build + run locally
☐ Practice: docker-compose with API + vector DB
☐ Pods, services, deployments (concepts)
☐ When K8s is needed vs overkill
☐ AWS / GCP / Azure AI overview (pick one)
☐ GPU instances + batch inference idea
☐ Cost optimization checklist
---

### Phase 4 milestone
☐ Deploy GenAI API
☐ Add auth + monitoring hooks
☐ Add lightweight eval loop
☐ Load test basic latency
☐ Phase 4 complete ✅
---

## Phase 5 — AI Architecture

### Patterns + tradeoffs
☐ Batch vs online inference
☐ Streaming inference
☐ Edge vs cloud AI
☐ Hybrid search
☐ Rerankers
☐ Graph RAG intro
☐ Multi-agent systems
☐ Human-in-the-loop workflows
☐ Event-driven AI systems idea
☐ Accuracy vs latency vs cost
☐ Closed vs open weights
☐ Fine-tune vs RAG vs prompt-only
☐ Context window strategy
☐ Safety, privacy, compliance (PII, GDPR)
☐ Write tradeoff one-pager
---

### Enterprise + milestone
☐ Feature stores
☐ Data lakes / lakehouses
☐ Model registries + governance / audit trails
☐ AI platform teams / CoE patterns
☐ Design enterprise GenAI platform (docs Q&A + agents + eval + security)
☐ Document architecture decisions and tradeoffs
☐ Phase 5 complete ✅
---

## Phase 6 — Advanced specialization

### Choose tracks
☐ Pick Track A (required)
☐ Pick Track B (optional)
☐ Write specialization goals
---

### Track options (use only your chosen track/s)

**Track 1 — LLM Research / Advanced Modeling**
☐ Pretraining recipes + MoE + long-context
☐ Quantization (GPTQ/AWQ/GGUF) + LoRA/QLoRA/PEFT
☐ Distillation / speculative decoding / alignment notes

**Track 2 — Computer Vision**
☐ Detection, segmentation, tracking
☐ Vision transformers
☐ 3D/video + industrial CV notes

**Track 3 — Speech / Audio**
☐ Whisper-class ASR
☐ Voice agents
☐ Diarization + TTS pipeline

**Track 4 — Reinforcement Learning**
☐ MDP, Q-learning, PPO, Actor-Critic
☐ RL for games/agents/robotics
☐ RLHF internals notes

**Track 5 — Agents**
☐ Planning, memory, tool use
☐ Multi-agent orchestration + workflow automation
☐ Agent evaluation

**Track 6 — Security & Safety**
☐ Prompt injection + jailbreaks/red teaming
☐ Data poisoning + secure RAG
☐ Federated / DP privacy ML

**Track 7 — AI Infra / Platform**
☐ vLLM / TensorRT-LLM
☐ Distributed training + GPU scheduling
☐ High-throughput serving
---

### Specialization milestone
☐ Ship one mini-project in your chosen track
☐ Write learnings + limitations
☐ Phase 6 complete ✅
---

## Phase 7 — Career / portfolio

### Project ladder
☐ Portfolio audit — list all projects so far
☐ Mark what’s demo vs production-like
☐ Classic ML tabular project polished
☐ Strong README + metrics
☐ Deep learning CV or NLP project polished
☐ Include training notes + results
☐ Fine-tuned LLM or LoRA project
☐ Compare base vs fine-tuned + document cost
☐ Production RAG system polished
☐ Retrieval eval + citations
☐ AI agent with tools + memory
☐ Failure cases + eval checklist documented
☐ Full platform: API + frontend + monitoring + evals
☐ Architecture diagram + cost/latency notes
---

### Skills + roles
☐ Strong Python + system design
☐ RAG + agents + evaluation
☐ Cost/latency awareness + tradeoff communication
☐ Pick 1–2 target roles (ML Eng / AI Eng / Architect / LLMOps…)
☐ Map your projects to that role
☐ Draft resume bullets from projects
☐ Phase 7 complete ✅ — keep shipping
---

## Every session ritual
☐ Revise last session (10 min)
☐ Learn today’s topic (90–120 min)
☐ Practice / build (20–40 min)
☐ Tick this file + commit notes (5 min)
---

## Overall progress
☐ Phase 0 Foundations
☐ Phase 1 Classical ML
☐ Phase 2 Deep Learning
☐ Phase 3 Generative AI
☐ Phase 4 AI Engineering
☐ Phase 5 AI Architecture
☐ Phase 6 Specialization
☐ Phase 7 Portfolio / Career
