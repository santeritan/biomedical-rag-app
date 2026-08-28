# Biomedical RAG Agent — Project Plan

*A full AI-engineering pipeline project, built to target roles like the Solita AI Engineer position.*

---

## The one-line vision

A biomedical literature **RAG agent**, deployed on Azure through a complete
production pipeline, whose answers are **automatically scored by your own
evaluation framework** — with the scores surfaced on the website.

You ask a clinical question → the agent retrieves relevant literature and
answers with citations → behind each answer, your framework evaluates it and
shows the scores.

---

## Why this project

It collapses almost the entire Solita requirements list into **one artifact**:

| Solita requirement | Where this project delivers it |
|---|---|
| Cloud platforms (Azure) | Layers 0–1: registry, Container Apps, public deploy |
| CI/CD | Layer 1: GitHub Actions auto-deploy on push |
| Infrastructure-as-Code | Layer 2: Bicep/Terraform |
| RAG pipelines | Layer 3: retrieval over PubMed abstracts |
| Agentic architectures | Layer 3: multi-step agent with tools |
| Evaluation & guardrail tools | Layer 4: your adapted eval framework |
| MLOps / LLMOps | Layer 5: tracking, monitoring, re-indexing |

Most people building RAG demos skip evaluation entirely. A real eval harness is
a genuine differentiator, and a far more distinctive interview story than
"I built a chatbot."

---

## The key conceptual correction

You do **not** "train" the agent with your framework. The pieces relate like
this:

- **The agent** — an LLM (called via API, *not* trained/fine-tuned) that does a
  task: answers a clinical question using retrieved literature. It's "agentic"
  when it does more than a one-shot reply — retrieves context, uses tools,
  reasons in steps.
- **Your eval framework** — the *judge* that scores how good the agent's answers
  are, using your rubrics and dimensions. It **measures** the agent; it doesn't
  build it.

That pairing — "make the LLM answer" **plus** "prove the answer is good,
systematically" — is what senior AI engineering actually looks like.

---

## How your eval framework plugs in

Your framework today is an **LLM-as-judge evaluation architecture**:
two-tier rubrics, an intent/archetype taxonomy, dual modulation via anchor text
and weight profiles, a deterministic cross-check layer, and a meta-evaluation
harness (4 archetypes, 7 dimensions, 18 sub-criteria, 5 cross-check rules).

It was built for a **story evaluator**, so the *dimensions* are tuned for
creative writing. The work here is **domain transfer**: reuse the two-tier /
cross-check *structure*, but swap the rubrics for biomedical answer quality —
e.g.

- factual grounding (is every claim supported by a retrieved source?)
- citation accuracy (do the cited papers actually say this?)
- clinical caution (does it hedge appropriately, avoid over-claiming?)
- hallucination detection (cross-check layer flags unsupported statements)

Adapting the framework proves you understand it deeply, and domain-transfer is
itself an impressive thing to show in an interview.

---

## The layer-by-layer plan

The method throughout: **project-first, fill gaps just-in-time.** Get a trivial
version fully working, then add sophistication in layers. After Layer 0 you
always have a working system — every layer is an addition, not a rewrite.

### Layer 0 — Walking skeleton ✅ DONE
FastAPI app → Docker container → running locally.
*Skills: FastAPI basics, Dockerfile, image/container model, reachability
(`--host 0.0.0.0` + port mapping).*

### Layer 1 — Cloud deploy + CI/CD  ◀ IN PROGRESS
- ✅ Push image to Azure Container Registry, deploy to Container Apps, public
  https URL.
- ⏳ **Remaining:** GitHub Actions pipeline so a `git push` rebuilds and
  redeploys automatically.
*Skills: Azure CLI, registry, Container Apps, ingress; then CI/CD.*

### Layer 2 — Infrastructure-as-Code
Rewrite the infrastructure you created by hand into Bicep (Azure-native) or
Terraform (cloud-agnostic), so the whole environment is reproducible from code.
*Skills: IaC, reproducible provisioning.*

### Layer 3 — The RAG agent
Build the actual AI. Corpus: a few hundred **PubMed** abstracts (open, free
API). Vector database, chunking, retrieval, then wrap the LLM in agent logic
(multi-step, tool use, citations). The skeleton already deploys it.
*Skills: RAG, vector DBs, agent orchestration (LangChain / Semantic Kernel),
Pydantic request/response models.*

### Layer 4 — Your evaluation framework  ★ your idea
Adapt and wire in your eval framework as the automatic judge of the agent's
answers. Surface the scores on the website. This is the evaluation-and-guardrails
layer, made personal and ambitious.
*Skills: LLM-as-judge, rubric design, guardrails, domain transfer.*

### Layer 5 — MLOps / LLMOps
Experiment tracking (MLflow), monitoring, and a re-indexing/retraining path.
Ties the whole lifecycle together.
*Skills: MLflow, monitoring, model/registry lifecycle.*

---

## Cost discipline (don't skip)

Everything lives in one resource group (`rag-rg`). When done for a session:

```
az group delete --name rag-rg --yes
```

One command tears down everything — your guaranteed cleanup and cost
kill-switch. Your source files (`main.py`, `Dockerfile`, `requirements.txt`)
stay on your laptop; only the cloud resources are removed. By Layer 2 the
rebuild is automated anyway.

---

## Open decisions

- **"Train" vs orchestrate:** confirm the agent is API-called and orchestrated
  (the plan above), not weight-fine-tuned. Fine-tuning is a heavier, separate
  path — a deliberate choice if you want it, not a default.
- **Corpus scope:** a few hundred PubMed abstracts, not millions of papers.
  Small enough to iterate, real enough to be credible.
- **Thesis link (optional):** the biomedical framing pairs naturally with your
  grief/iCBT thesis background, which strengthens the personal story — but the
  RAG corpus can stay general biomedical to keep scope manageable.
