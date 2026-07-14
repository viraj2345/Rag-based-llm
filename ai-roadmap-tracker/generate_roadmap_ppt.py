#!/usr/bin/env python3
"""Generate Full AI Developer & AI Architecture Roadmap PowerPoint."""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import nsmap
from pptx.oxml import parse_xml
from copy import deepcopy

# Slides: (title, [key_points...])
SLIDES = [
    (
        "Full AI Developer & AI Architecture Roadmap",
        [
            "Path from Basic → Advanced",
            "Build skills step by step: foundations → products → architecture",
            "Goal: become an AI Developer / AI Architect who ships real systems",
        ],
    ),
    (
        "How to use this roadmap",
        [
            "Follow phases in order — skip only if you already know a topic",
            "Tick every key point when you finish it",
            "Complete each phase milestone before moving to the next",
        ],
    ),
    (
        "Learning order (simple path)",
        [
            "Python + Math → Classical ML → Deep Learning (PyTorch)",
            "Transformers + LLMs → RAG + Agents",
            "Deploy + Monitor → System Design → Specialize",
        ],
    ),
    (
        "Phase 0 — Foundations (must-have)",
        [
            "Math for ML intuition (vectors, probability, gradients)",
            "Python stack + Git / Linux / APIs",
            "CS basics: DSA, databases, HTTP/REST",
        ],
    ),
    (
        "Phase 0 — Math (light but useful)",
        [
            "Linear algebra: vectors, matrices, eigenvalues",
            "Probability & stats: Bayes, distributions, expectation",
            "Calculus: derivatives, gradients, chain rule",
            "Optimization: gradient descent, convex vs non-convex",
        ],
    ),
    (
        "Phase 0 — Programming",
        [
            "Python (core language skills)",
            "NumPy, Pandas, Matplotlib / Seaborn",
            "Git, Linux basics, APIs, JSON",
            "OOP + clean code habits",
        ],
    ),
    (
        "Phase 0 — CS basics",
        [
            "Data structures & algorithms",
            "Time / space complexity",
            "Databases (SQL + intro NoSQL)",
            "Networking basics (HTTP, REST)",
        ],
    ),
    (
        "Phase 1 — Classical ML",
        [
            "Learn classic “smart systems” before deep learning",
            "Master core concepts, algorithms, and tools",
            "Milestone: end-to-end tabular ML projects",
        ],
    ),
    (
        "Phase 1 — Core ML concepts",
        [
            "Supervised vs unsupervised vs reinforcement learning",
            "Train / validation / test splits, overfitting, bias–variance",
            "Feature engineering & preprocessing",
            "Evaluation: accuracy, precision, recall, F1, ROC-AUC, RMSE",
        ],
    ),
    (
        "Phase 1 — Algorithms",
        [
            "Linear / logistic regression",
            "KNN, Naive Bayes, Decision Trees",
            "Random Forest, Gradient Boosting (XGBoost / LightGBM)",
            "SVM, K-Means, PCA, clustering + Ensemble methods",
        ],
    ),
    (
        "Phase 1 — Tools & milestone",
        [
            "Scikit-learn + Jupyter notebooks",
            "Basic ML pipelines + Model Registry concepts",
            "Milestone: housing prices, churn, or fraud project",
        ],
    ),
    (
        "Phase 2 — Deep Learning",
        [
            "Neural nets from perceptron → modern architectures",
            "PyTorch as the preferred framework",
            "Milestone: image + text classifiers (scratch + pretrained)",
        ],
    ),
    (
        "Phase 2 — Neural nets",
        [
            "Perceptron → MLP, activations, loss functions",
            "Backpropagation, batch norm, dropout, regularization",
            "Optimizers: SGD, Adam, AdamW + learning rate schedules",
        ],
    ),
    (
        "Phase 2 — Architectures",
        [
            "CNNs (vision) and RNNs / LSTM / GRU (sequences)",
            "Transformers (attention, self-attention)",
            "Autoencoders / VAEs and GANs (intro)",
        ],
    ),
    (
        "Phase 2 — Frameworks & milestone",
        [
            "PyTorch (preferred for modern AI)",
            "TensorFlow / Keras (optional) + Hugging Face basics",
            "Milestone: image classifier + text classifier",
        ],
    ),
    (
        "Phase 3 — Modern AI / Generative AI",
        [
            "Core of today’s AI developer role",
            "LLMs, RAG, agents, multimodal, GenAI tools",
            "Milestone: production-like RAG chatbot + tool-using agent",
        ],
    ),
    (
        "Phase 3 — NLP & LLMs",
        [
            "Tokenization, embeddings, transformer stack",
            "Pretraining vs fine-tuning, prompt engineering",
            "Instruction tuning, RLHF / DPO (conceptual)",
            "RAG, agents, tool calling, memory + LLM app evaluation",
        ],
    ),
    (
        "Phase 3 — Multimodal",
        [
            "Vision-Language models (CLIP, LLaVA-style)",
            "Speech: ASR / TTS basics",
            "Image / video generation concepts (Diffusion)",
        ],
    ),
    (
        "Phase 3 — GenAI stack",
        [
            "OpenAI / Anthropic / Gemini APIs + local models (Llama, Mistral, Qwen, Gemma)",
            "Vector DBs: Pinecone, Weaviate, Chroma, FAISS, pgvector",
            "Orchestration: LangChain, LlamaIndex, raw SDKs + embeddings / chunking",
        ],
    ),
    (
        "Phase 3 — Milestone",
        [
            "Build a production-like RAG chatbot",
            "Add a tool-using agent (search, APIs, memory)",
            "Measure groundedness, latency, and cost",
        ],
    ),
    (
        "Phase 4 — AI Engineering",
        [
            "Turn models into real products",
            "LLMOps / MLOps + backend + cloud",
            "Milestone: deploy GenAI API with monitoring, auth, eval loop",
        ],
    ),
    (
        "Phase 4 — LLMOps / MLOps",
        [
            "Data versioning (DVC) + experiment tracking (MLflow, W&B)",
            "Model serving: FastAPI, TorchServe, vLLM, TGI",
            "CI/CD, monitoring, prompt versioning, guardrails & safety",
        ],
    ),
    (
        "Phase 4 — Backend for AI apps",
        [
            "FastAPI / Node APIs + async pipelines",
            "Caching, rate limits, queues (Redis, Celery / RQ)",
            "Auth, multi-tenant design + observability (logs, traces, metrics)",
        ],
    ),
    (
        "Phase 4 — Cloud & milestone",
        [
            "AWS / GCP / Azure AI services + GPU / batch inference",
            "Docker + Kubernetes basics + cost optimization",
            "Milestone: GenAI API with monitoring, auth, and eval loop",
        ],
    ),
    (
        "Phase 5 — AI Architecture (system design)",
        [
            "Design reliable, scalable AI systems",
            "Patterns, tradeoffs, and enterprise architecture",
            "Milestone: design an enterprise GenAI platform",
        ],
    ),
    (
        "Phase 5 — Architecture patterns",
        [
            "Batch vs online inference + streaming inference",
            "RAG architectures: hybrid search, rerankers, graph RAG",
            "Multi-agent systems, human-in-the-loop, edge vs cloud AI",
        ],
    ),
    (
        "Phase 5 — Design tradeoffs",
        [
            "Accuracy vs latency vs cost",
            "Closed models vs open weights; fine-tune vs RAG vs prompt-only",
            "Context window strategy + safety, privacy, compliance (PII, GDPR)",
        ],
    ),
    (
        "Phase 5 — Enterprise architecture",
        [
            "Feature stores, data lakes / lakehouses, model registries",
            "Governance & audit trails",
            "AI platform teams / AI Center of Excellence patterns",
        ],
    ),
    (
        "Phase 5 — Milestone",
        [
            "Design enterprise GenAI platform (docs Q&A)",
            "Include agents + evaluation + security layers",
            "Document architecture decisions and tradeoffs",
        ],
    ),
    (
        "Phase 6 — Advanced specialization",
        [
            "Pick 1–2 tracks based on your career goal",
            "Go deep after core phases are solid",
            "Specialize without abandoning fundamentals",
        ],
    ),
    (
        "Track 1 — LLM Research / Advanced Modeling",
        [
            "Pretraining recipes, MoE, long-context methods",
            "Quantization (GPTQ, AWQ, GGUF) + LoRA / QLoRA / PEFT",
            "Distillation, speculative decoding, alignment research",
        ],
    ),
    (
        "Track 2 — Computer Vision",
        [
            "Detection, segmentation, tracking",
            "Vision transformers + 3D / video understanding",
            "Industrial CV systems",
        ],
    ),
    (
        "Track 3 — Speech / Audio AI",
        [
            "Whisper-class ASR",
            "Voice agents",
            "Diarization + TTS pipelines",
        ],
    ),
    (
        "Track 4 — Reinforcement Learning",
        [
            "MDP, Q-learning, PPO, Actor-Critic",
            "RL for robotics / games / agents",
            "RLHF internals",
        ],
    ),
    (
        "Track 5 — AI Agents & Agentic systems",
        [
            "Planning, memory, tool use",
            "Multi-agent orchestration + workflow automation",
            "Evaluation of agents",
        ],
    ),
    (
        "Track 6 — AI Security & Safety",
        [
            "Prompt injection, jailbreaks / red teaming",
            "Data poisoning + secure RAG",
            "Privacy-preserving ML (federated, DP)",
        ],
    ),
    (
        "Track 7 — AI Infra / Platform",
        [
            "Inference engines (vLLM, TensorRT-LLM)",
            "Distributed training + GPU scheduling",
            "High-throughput serving",
        ],
    ),
    (
        "Phase 7 — Career / portfolio path",
        [
            "Prove skill with shipped projects, not only notebooks",
            "Climb a clear project ladder",
            "Map skills to AI / ML roles",
        ],
    ),
    (
        "Phase 7 — Project ladder",
        [
            "Classic ML + Deep Learning CV / NLP project",
            "Fine-tuned LLM / LoRA + production RAG system",
            "AI agent with tools + memory",
            "Full platform: API + frontend + monitoring + evals",
        ],
    ),
    (
        "Phase 7 — Skills employers want",
        [
            "Strong Python + system design",
            "RAG + agents + evaluation + cost / latency awareness",
            "Clear tradeoff communication + shipping products",
        ],
    ),
    (
        "Phase 7 — Roles this maps to",
        [
            "ML Engineer / AI Engineer / GenAI Engineer",
            "Applied Scientist / AI Solutions Architect",
            "MLOps / LLMOps Engineer / AI Platform Architect",
        ],
    ),
    (
        "Next steps — start today",
        [
            "Start Phase 0: Python + Math + CS basics",
            "Tick each slide key point when done",
            "Finish each milestone before jumping ahead",
        ],
    ),
    (
        "Ownership — your learning loop",
        [
            "You: learn → build → tick → review weekly",
            "Keep one portfolio project active at all times",
            "Share progress and revisit weak topics every week",
        ],
    ),
]


def set_run_font(run, size_pt, bold=False, color=(15, 23, 42)):
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.name = "Calibri"
    run.font.color.rgb = RGBColor(*color)


def add_bg(slide, r, g, b):
    """Set solid slide background."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(r, g, b)


def add_accent_bar(slide):
    shape = slide.shapes.add_shape(
        1,  # rectangle
        Inches(0),
        Inches(0),
        Inches(0.18),
        Inches(5.625),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = RGBColor(14, 165, 233)  # sky accent
    shape.line.fill.background()


def add_footer(slide, index, total):
    box = slide.shapes.add_textbox(Inches(0.6), Inches(5.15), Inches(8.5), Inches(0.35))
    tf = box.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = f"AI Developer & Architecture Roadmap  ·  {index}/{total}"
    set_run_font(run, 11, bold=False, color=(100, 116, 139))


def make_title_slide(prs, title, points, index, total):
    blank = prs.slide_layouts[6]  # blank
    slide = prs.slides.add_slide(blank)
    add_bg(slide, 248, 250, 252)
    add_accent_bar(slide)

    # Title
    title_box = slide.shapes.add_textbox(Inches(0.7), Inches(0.55), Inches(8.6), Inches(1.2))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = title
    set_run_font(run, 32, bold=True, color=(15, 23, 42))

    # Divider line look via thin rectangle
    line = slide.shapes.add_shape(
        1,
        Inches(0.7),
        Inches(1.85),
        Inches(2.2),
        Inches(0.06),
    )
    line.fill.solid()
    line.fill.fore_color.rgb = RGBColor(14, 165, 233)
    line.line.fill.background()

    # Key points
    body = slide.shapes.add_textbox(Inches(0.7), Inches(2.15), Inches(8.6), Inches(2.8))
    tf = body.text_frame
    tf.word_wrap = True

    for i, point in enumerate(points):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_after = Pt(14)
        run = p.add_run()
        run.text = f"●  {point}"
        set_run_font(run, 18, bold=False, color=(30, 41, 59))

    add_footer(slide, index, total)
    return slide


def main():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(5.625)

    total = len(SLIDES)
    for i, (title, points) in enumerate(SLIDES, start=1):
        make_title_slide(prs, title, points, i, total)

    out = "/workspace/ai-roadmap-tracker/AI_Developer_Architecture_Roadmap.pptx"
    prs.save(out)
    print(f"Saved {out} with {total} slides")


if __name__ == "__main__":
    main()
