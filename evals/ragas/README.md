# Faithfulness in two tools: RAGAS and DeepEval

The same evaluation, **faithfulness** (is every claim in the answer supported by the context?), run by two tools on the same local judge model, and both compared with the 24 human labels in [`../judge/human_labels.jsonl`](../judge/human_labels.jsonl).

Optional and **not run in CI**: it needs a local [Ollama](https://ollama.com) server and takes about 30 minutes on a laptop CPU. No API key is needed.

```bash
python -m venv .venv-ragas
source .venv-ragas/bin/activate          # Windows PowerShell: .venv-ragas\Scripts\Activate.ps1
pip install -r evals/ragas/requirements-ragas.txt
ollama pull llama3
python evals/ragas/compare_faithfulness.py evals/judge/human_labels.jsonl
python evals/ragas/compare_faithfulness.py evals/judge/human_labels.jsonl --penalize-ambiguous   # DeepEval only
```

## What we found

From [`sample_output.txt`](sample_output.txt) (llama3 through Ollama, temperature 0, one run):

| Tool and pass mark | Agreement with the human labels | Lenient | Harsh |
|---|---|---|---|
| RAGAS, score = 1.0 | **24 / 24** | 0 | 0 |
| RAGAS, score ≥ 0.5 | 20 / 24 | 4 | 0 |
| DeepEval, score = 1.0 | 19 / 24 | 3 | 2 |
| DeepEval, score ≥ 0.5 (its default) | 18 / 24 | 5 | 1 |

*Lenient* means the tool passed an answer the reviewers failed; *harsh* means the opposite.

- **The pass mark matters as much as the tool.** RAGAS scores are the fraction of supported statements, so "9 US dollars" for "8" scored 0.5. A gate needs a pass mark that matches the rubric (rule R7: one unsupported claim fails the answer).
- **The same name can mean a different metric.** DeepEval scored added claims, such as a "dedicated account manager" the source never mentions, as 1.00 *"because there are no contradictions"*. RAGAS asks whether each statement can be inferred from the context, which matches rubric rule R8.
- **`penalize_ambiguous_claims=True` changed none of DeepEval's 24 scores** with llama3 as the judge: the judge never marked the added claims as uncertain.
- **Validate any metric against your own labels before it gates a release.** Results depend on the tool, its settings, the judge model and the pass mark.

This was a single run on 24 answers: enough to show the differences, not to rank the tools in general.
