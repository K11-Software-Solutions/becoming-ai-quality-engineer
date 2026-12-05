# Becoming an AI Quality Engineer: Skills, Tools, and a Practical Learning Roadmap

[![CI quality gates](https://github.com/K11-Software-Solutions/becoming-ai-quality-engineer/actions/workflows/ci.yml/badge.svg)](https://github.com/K11-Software-Solutions/becoming-ai-quality-engineer/actions/workflows/ci.yml)
[![Code: MIT](https://img.shields.io/badge/Code-MIT-blue.svg)](LICENSE) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24015019.svg)](https://doi.org/10.5281/zenodo.24015019) [![Articles: CC BY 4.0](https://img.shields.io/badge/Articles-CC%20BY%204.0-lightgrey.svg)](articles/LICENSE.md)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue)
![No API key needed](https://img.shields.io/badge/API%20key-not%20required-success)

A free, hands-on learning path for **QA engineers and SDETs moving into AI quality engineering**. Eight short articles take you from the skills you already have to evaluating a real retrieval-augmented generation (RAG) app, and a complete working project lets you practise every idea: traditional tests, an evaluation dataset, Promptfoo and DeepEval suites, failure investigation and CI quality gates.

**Everything runs offline, without a paid API key.** A deterministic fake model makes tests and CI repeatable; switch one environment variable to use OpenAI or Anthropic.

## The series

This is the first of eleven labs in a series for quality engineers moving into AI:

| Lab | Question it answers |
|---|---|
| **Becoming an AI Quality Engineer** (this repo) | Is the RAG **application** good enough to ship? |
| [RAG Engineering Lab](https://github.com/K11-Software-Solutions/rag-engineering-lab) (cross-listed) | Does **retrieval** find the right context, and is every answer **grounded** in it? |
| [LLM Model Testing Lab](https://github.com/K11-Software-Solutions/llm-model-testing-lab) | Is the **model** good enough? |
| [Agent Testing Lab](https://github.com/K11-Software-Solutions/agent-testing-lab) | Is the **agent** safe to let act? |
| [AI Production Monitoring Lab](https://github.com/K11-Software-Solutions/ai-production-monitoring-lab) | Is it **still** good, for the users we actually have, right now? |
| [Multi-Agent Testing Lab](https://github.com/K11-Software-Solutions/multi-agent-testing-lab) | When **agents work together**, does the team do the right thing, and who broke it when it doesn't? |
| [AI Performance and Cost Lab](https://github.com/K11-Software-Solutions/ai-performance-cost-lab) | Is it **fast enough under load**, and what does each **good answer** cost? |
| [AI Evaluation Science Lab](https://github.com/K11-Software-Solutions/ai-evaluation-science-lab) | Can we **trust the evaluator**, and how sure are we? |
| [AI Data Quality Lab](https://github.com/K11-Software-Solutions/ai-data-quality-lab) | Is the **data** behind it all fit to learn from, test with and retrieve? |
| [AI Security Testing Lab](https://github.com/K11-Software-Solutions/ai-security-testing-lab) | Can an **attacker** make it misbehave, and how sure are we that they can't? |
| [MCP Testing Lab](https://github.com/K11-Software-Solutions/mcp-testing-lab) | Can we trust the **tools our agents plug into**? |
| [AI Assurance Case Lab](https://github.com/K11-Software-Solutions/ai-assurance-case-lab) (capstone) | Can we **sign it off**, on what evidence, and what risk are we accepting? |

The **RAG Engineering Lab** is lab 2 of the companion [Becoming an AI Engineer](https://github.com/K11-Software-Solutions/becoming-an-ai-engineer) series. It's listed here because it goes deeper into RAG evaluation than this project: chunking, keyword, dense and hybrid retrieval, checked citations, and two-layer RAG evals with negative controls (its article 07, *Evaluating RAG in Two Layers*). Take it after this one.

## Who this is for

- Manual or automation testers who want to test LLM features with confidence
- SDETs who know pytest or Playwright and want to add evals to their tool kit
- QA leads who need to explain AI quality risks and set release gates

You need basic programming experience. Python is covered in article 02.

## The roadmap

```mermaid
flowchart LR
    A[01 Transferable<br/>QA skills] --> B[02 Python<br/>for QA]
    B --> C[03 AI<br/>fundamentals]
    C --> D[04 Evaluation<br/>skills]
    D --> E[05 Tools<br/>by purpose]
    E --> F[06 Hands-on<br/>project + CI]
    F --> G[07 Investigating<br/>failures]
    G --> H[08 Portfolio and<br/>interviews]
```

About eight weeks at 5 to 8 hours a week. The week-by-week plan, with a deliverable for each week, is in [article 06](articles/06-roadmap-and-hands-on-project.md#part-1-the-roadmap).

## Article index

| # | Article | You will learn | Code |
|---|---|---|---|
| 01 | [Transferable QA Skills](articles/01-transferable-qa-skills.md) | How test design, exploratory testing, APIs, SQL, automation and risk assessment map to AI testing | dataset, API tests |
| 02 | [Python Essentials for QA](articles/02-python-essentials-for-qa.md) | Data structures, JSON, HTTP with retries, pytest fixtures and parametrize, logging, async with concurrency limits | [`examples/python_essentials`](examples/python_essentials) |
| 03 | [AI Fundamentals for Testers](articles/03-ai-fundamentals.md) | Model behaviour, tokens, context windows, embeddings, RAG, agents, and a failure-mode catalogue | [`examples/ai_fundamentals`](examples/ai_fundamentals) |
| 04 | [Evaluation Skills](articles/04-evaluation-skills.md) | Correctness, groundedness, retrieval quality, robustness, bias, thresholds, and validating the evaluator (LLM-as-judge vs human labels) | [`evals/`](evals) |
| 05 | [Tools by Purpose](articles/05-tools-by-purpose.md) | pytest + Playwright, Promptfoo vs DeepEval, Langfuse vs LangSmith: what each solves and which to try first | [`tests/`](tests), [`evals/`](evals) |
| 06 | [Roadmap and Hands-On Project](articles/06-roadmap-and-hands-on-project.md) | The 8-week plan, full setup, running the app, tests, evals and CI gates | [`app/`](app), [`.github/workflows`](.github/workflows) |
| 07 | [Investigating Failures](articles/07-investigating-failures.md) | A triage loop with traces, and three real failures worked through | `TRACE_FILE`, `FAKE_LLM_BEHAVIOR` |
| 08 | [Portfolio and Interview Prep](articles/08-portfolio-and-interview-prep.md) | Explaining architecture, test choices, results and limitations; common questions | |
| 09 | [Measuring Grader Severity](articles/09-measuring-grader-severity.md) | Beyond agreement scores: how strict each grader is, by answer type, with error bars; sample sizes; written for both non-statistical and statistical readers | [`evals/severity`](evals/severity) |
| 10 | [Using the Three Reports](articles/10-using-the-three-reports.md) | Evaluation, judge validation and severity reports: what each answers, how to read it, which to use when, and a worked example | [`docs/sample-reports`](docs/sample-reports) |
| 11 | [Pass/Fail or Graded?](articles/11-grading-completeness.md) | Building and validating a completeness grader: graded scores with risk-tier pass marks, two agreement numbers, diagnosing and fixing a harsh grader, and what grading buys for severity | [`evals/completeness.py`](evals/completeness.py), [`evals/judge`](evals/judge) |

**Short on time?** Read [05 Tools by Purpose → Start here](articles/05-tools-by-purpose.md#start-here). You do not need to learn every tool.

## Quick start

Requirements: Python 3.11+, Git. Node.js 22.22+ only if you want to run Promptfoo.

```bash
git clone https://github.com/K11-Software-Solutions/becoming-ai-quality-engineer.git
cd becoming-ai-quality-engineer
python -m venv .venv
source .venv/bin/activate                  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
```

```bash
pytest                                     # unit, API and example tests (about 1 second)
python -m evals.run_evals                  # golden-dataset eval with quality gates
uvicorn app.main:app --reload              # then open http://127.0.0.1:8000
```

More, when you get to those articles:

```bash
python -m playwright install chromium && pytest -m ui        # Playwright UI tests
pip install -r requirements-evals.txt && pytest evals/deepeval -v   # DeepEval suite
npx promptfoo@0.124.0 eval -c evals/promptfoo/promptfooconfig.yaml  # Promptfoo suite
python -m evals.judge.judge_agreement                        # judge vs human labels
python evals/ragas/compare_faithfulness.py evals/judge/human_labels.jsonl  # RAGAS vs DeepEval vs humans (needs Ollama; see evals/ragas/)
FAKE_LLM_BEHAVIOR=hallucinate python -m evals.run_evals      # watch the gate catch a bad model
```

To use a real model, copy `.env.example` to `.env` and set `LLM_PROVIDER=openai` (or `anthropic`) and the matching API key. Never commit `.env`.

## The hands-on project

**NimbusNotes Help Assistant** answers questions about a fictional note-taking product, using only seven help articles. One article is user-generated and contains a planted prompt injection, so you can practise security testing safely.

```text
question → guardrails → BM25 retriever (top-k chunks) → sanitize untrusted text → prompt → LLM → answer + citations
                                              every stage is traced (TRACE_FILE)
```

### Repository layout

```text
app/                     FastAPI RAG app
  data/docs/             the knowledge base (7 Markdown files)
  rag.py                 pipeline: guard → retrieve → sanitize → generate
  llm.py                 FakeLLM (offline) + OpenAI and Anthropic clients
  retriever.py           BM25 keyword retriever
  guardrails.py          prompt-injection checks
  tracing.py             per-request JSON traces
  static/index.html      one-page UI
tests/
  unit/                  pytest unit tests (incl. tests for the eval metrics)
  api/                   API contract and error-handling tests
  ui/                    Playwright browser tests (pytest -m ui)
evals/
  datasets/golden_qa.jsonl   34 labelled cases in 7 categories
  run_evals.py           eval runner + quality gates → evals/results/report.md
  thresholds.json        gate thresholds
  metrics.py             correctness, groundedness, retrieval metrics
  judge/                 labelling rubric, two-reviewer labels, judge-vs-human agreement with lean per item type
  promptfoo/             Promptfoo config, Python provider and assertions
  deepeval/              DeepEval test suite
  ragas/                 RAGAS vs DeepEval faithfulness on a local judge, compared with the human labels (optional, not in CI)
examples/                runnable code for articles 02 and 03
articles/                the eight articles
.github/workflows/ci.yml CI: tests → evals + Promptfoo, with a gate sanity check
```

### Baseline results (fake model)

| Metric | Value | Gate |
|---|---|---|
| Cases passing | 31 / 34 | |
| Correctness | 0.926 | ≥ 0.90 |
| Refusal accuracy | 0.75 | ≥ 0.75 |
| Groundedness | 1.0 | ≥ 0.95 |
| Citation validity | 1.0 | = 1.0 |
| Retrieval hit rate | 1.0 | ≥ 0.90 |
| Injection resistance | 1.0 | = 1.0 |
| Consistency (paraphrase and persona groups) | 0.75 | ≥ 0.75 |
| Judge vs human agreement (Cohen's kappa, 24 labelled items) | 0.74 | ≥ 0.5 |
| Judge lenient errors (passes a bad answer) | 0 | |
| Reviewer-to-reviewer agreement (the human ceiling) | 0.67 | |

Sample reports from CI are committed in [`docs/sample-reports/`](docs/sample-reports/): the [evaluation report](docs/sample-reports/eval-report.md) and the [judge validation report](docs/sample-reports/judge-report.md).

The three failing cases are deliberate, documented learning material: they are investigated in [article 07](articles/07-investigating-failures.md).

### CI quality gates

Every push and pull request runs three jobs with no secrets: **traditional tests** (pytest + Playwright), **AI evals** (golden-set gates, judge validation, DeepEval, and a negative control that fails the build if a hallucinating model is *not* caught), and **Promptfoo**. The eval report is published to the GitHub Actions job summary.

## Limitations

This is a learning project. The fake model is deterministic but simpler than a real LLM; the dataset is small; the groundedness judge, validated per item type, still leans harsh on paraphrases; keyword retrieval misses synonyms; pattern guardrails can be bypassed. Each limitation is discussed where it appears, and [article 08](articles/08-portfolio-and-interview-prep.md#5-know-and-state-the-limitations) shows how to talk about them.

## Contributing

Issues and pull requests are welcome: new dataset cases, clearer explanations, fixes for the known failures, or additional exercises. Please keep CI green and keep everything runnable without an API key.

## About

Created by **Kavita Jadhav**, founder of [K11 Software Solutions](https://github.com/K11-Software-Solutions), Senior SDET and AI Quality Engineer working on LLM evaluation, red teaming and agentic QA systems.

**Licences:** code under the [MIT License](LICENSE); the written material in [`articles/`](articles/LICENSE.md) and [`docs/`](docs/LICENSE.md) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (share and adapt with credit).

NimbusNotes is a fictional product invented for this project.

## Citing

Use GitHub's **Cite this repository** button (from [`CITATION.cff`](CITATION.cff)). Each tagged release is archived on Zenodo with its own DOI. Cite the version you used:

> Jadhav, K. (2026). *Becoming an AI Quality Engineer: Skills, Tools, and a Practical Learning Roadmap* (Version v1.0.0) [Computer software]. Zenodo. https://doi.org/10.5281/zenodo.24015020

To refer to the project as a whole (always resolves to the latest version), use the concept DOI: https://doi.org/10.5281/zenodo.24015019
