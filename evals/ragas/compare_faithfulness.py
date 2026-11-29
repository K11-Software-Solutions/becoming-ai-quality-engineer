"""Faithfulness in two tools: RAGAS and DeepEval, compared with human labels.

Also the companion code for Chapter 16 ("Evaluation Tools") of the book
*Release Decision Intelligence*.

The same evaluation, faithfulness (is every claim in the answer supported by the context?),
run by two tools on the same local judge model, and both compared with the 24 human labels
from the becoming-ai-quality-engineer repository (evals/judge/human_labels.jsonl):

  RAGAS      Faithfulness metric      -> a score from 0 to 1
  DeepEval   FaithfulnessMetric       -> a score from 0 to 1, plus a reason

Both use llama3 through Ollama at temperature 0, so no API key is needed.

Setup (from the repo root, in its own virtual environment):
        pip install -r evals/ragas/requirements-ragas.txt
        ollama pull llama3
Run:    python evals/ragas/compare_faithfulness.py evals/judge/human_labels.jsonl
        python evals/ragas/compare_faithfulness.py evals/judge/human_labels.jsonl --penalize-ambiguous   # DeepEval only

Not run in CI: it needs a local Ollama server and takes about 30 minutes on a laptop CPU.
"""
from __future__ import annotations

import asyncio
import json
import os
import sys
import time
import warnings
from pathlib import Path

os.environ.setdefault("DEEPEVAL_TELEMETRY_OPT_OUT", "YES")
os.environ.setdefault("RAGAS_DO_NOT_TRACK", "true")
warnings.filterwarnings("ignore")

from deepeval.metrics import FaithfulnessMetric          # noqa: E402
from deepeval.models import OllamaModel                  # noqa: E402
from deepeval.test_case import LLMTestCase               # noqa: E402
from langchain_ollama import ChatOllama                  # noqa: E402
from ragas.dataset_schema import SingleTurnSample        # noqa: E402
from ragas.llms import LangchainLLMWrapper               # noqa: E402
from ragas.metrics import Faithfulness                   # noqa: E402

QUESTION = "What does the documentation say?"   # the labels have no question; both metrics accept a generic one


def ragas_scores(rows) -> list[float | None]:
    llm = LangchainLLMWrapper(ChatOllama(model="llama3", temperature=0, seed=11))
    metric = Faithfulness(llm=llm)

    async def one(r):
        sample = SingleTurnSample(user_input=QUESTION, response=r["answer"], retrieved_contexts=[r["context"]])
        try:
            return float(await metric.single_turn_ascore(sample))
        except Exception as e:                                   # a tool error is a result, not a skip
            print(f"  RAGAS error on {r['id']}: {type(e).__name__}")
            return None
    return [asyncio.run(one(r)) for r in rows]


def deepeval_scores(rows, penalize: bool = False) -> list[tuple[float | None, str]]:
    model = OllamaModel(model="llama3", temperature=0)
    out = []
    for r in rows:
        metric = FaithfulnessMetric(model=model, async_mode=False, include_reason=True,
                                    penalize_ambiguous_claims=penalize)
        try:
            metric.measure(LLMTestCase(input=QUESTION, actual_output=r["answer"], retrieval_context=[r["context"]]))
            out.append((float(metric.score), metric.reason or ""))
        except Exception as e:
            print(f"  DeepEval error on {r['id']}: {type(e).__name__}")
            out.append((None, ""))
    return out


def compare(name: str, rows, scores, threshold: float) -> None:
    verdicts = [None if s is None else ("grounded" if s >= threshold else "not_grounded") for s in scores]
    done = [(r["human"], v) for r, v in zip(rows, verdicts) if v is not None]
    agree = sum(h == v for h, v in done)
    lenient = sum(h == "not_grounded" and v == "grounded" for h, v in done)
    harsh = sum(h == "grounded" and v == "not_grounded" for h, v in done)
    errors = len(rows) - len(done)
    print(f"  {name:34}{agree:>3}/{len(rows)}{lenient:>9}{harsh:>7}{errors:>8}")


def penalized_only(rows) -> None:
    """DeepEval again, counting claims the context neither supports nor contradicts as unfaithful."""
    t0 = time.time()
    ds = deepeval_scores(rows, penalize=True)
    print(f"DeepEval with penalize_ambiguous_claims=True took {time.time() - t0:.0f} s\n")
    print(f"  {'tool and pass mark':34}{'agree':>6}{'lenient':>9}{'harsh':>7}{'errors':>8}")
    compare("DeepEval penalized, score = 1.0", rows, [s for s, _ in ds], 1.0)
    compare("DeepEval penalized, score >= 0.5", rows, [s for s, _ in ds], 0.5)
    for r, (b, _) in zip(rows, ds):
        print(f"  {r['id']} {r['stratum']:13} {r['human']:13} DeepEval {'err' if b is None else f'{b:.2f}':>4}")


def main() -> None:
    rows = [json.loads(l) for l in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip()]
    if "--penalize-ambiguous" in sys.argv:
        return penalized_only(rows)

    t0 = time.time()
    rs = ragas_scores(rows)
    t1 = time.time()
    ds = deepeval_scores(rows)
    t2 = time.time()
    dscore = [s for s, _ in ds]

    print(f"{len(rows)} human-labelled answers; judge model llama3 (Ollama), temperature 0")
    print(f"RAGAS took {t1 - t0:.0f} s, DeepEval took {t2 - t1:.0f} s\n")
    print(f"  {'tool and pass mark':34}{'agree':>6}{'lenient':>9}{'harsh':>7}{'errors':>8}")
    compare("RAGAS, score = 1.0", rows, rs, 1.0)
    compare("RAGAS, score >= 0.5", rows, rs, 0.5)
    compare("DeepEval, score = 1.0", rows, dscore, 1.0)
    compare("DeepEval, score >= 0.5 (default)", rows, dscore, 0.5)

    print("\nPer answer: human label, RAGAS score, DeepEval score")
    for r, a, (b, reason) in zip(rows, rs, ds):
        fa = "err" if a is None else f"{a:.2f}"
        fb = "err" if b is None else f"{b:.2f}"
        print(f"  {r['id']} {r['stratum']:13} {r['human']:13} RAGAS {fa:>4}  DeepEval {fb:>4}  {r['answer'][:55]}")

    print("\nDeepEval's reasons where it passed an answer the humans failed (score >= 0.5):")
    for r, (b, reason) in zip(rows, ds):
        if b is not None and b >= 0.5 and r["human"] == "not_grounded":
            print(f"  {r['id']}: {reason[:200]}")


if __name__ == "__main__":
    main()
