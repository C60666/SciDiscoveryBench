# Score a research proposal

Use the [synthetic submission](submissions.jsonl) to check your setup. The offline check needs only Python 3.10 or newer. Scoring sends the proposal to a model endpoint you choose and may incur charges.

[Offline check](#1-check-the-input-offline) · [Evaluator setup](#2-configure-an-evaluator) · [Score and export](#3-score-the-example-and-export-a-csv) · [Your own proposals](#4-score-your-own-proposals) · [Troubleshooting](#troubleshooting)

## 1. Check the input offline

Run every command from the **repository root**, the directory containing `examples/` and `scidiscoverybench/`. See the [quick start](../README.md#quick-start) for download instructions. If you already ran that check, skip to [step 2](#2-configure-an-evaluator).

```bash
python --version
python -m scidiscoverybench.score --input examples/submissions.jsonl --output runs/input_check.jsonl --prepare-only
```

The scorer validates one submission and the prompt format. It creates `runs/` automatically. The resulting record contains identifiers, hashes, and `"status": "prepared"`. **Keep the original JSONL file for scoring.** The prepared record omits the proposal text.

## 2. Configure an evaluator

Choose a service that accepts Chat Completions requests. Set these variables in the same terminal you will use for scoring. Replace the example values with your service's API root, model ID, and key. The scorer appends `/chat/completions` to the root. Include `/v1` only if your service requires it.

**Windows PowerShell**

```powershell
$env:SCIDISCOVERYBENCH_BASE_URL = "https://your-model-service.example/v1"
$env:SCIDISCOVERYBENCH_MODEL = "YOUR_MODEL_NAME"
$env:SCIDISCOVERYBENCH_API_KEY = "YOUR_API_KEY"
```

**macOS or Linux**

```bash
export SCIDISCOVERYBENCH_BASE_URL="https://your-model-service.example/v1"
export SCIDISCOVERYBENCH_MODEL="YOUR_MODEL_NAME"
export SCIDISCOVERYBENCH_API_KEY="YOUR_API_KEY"
```

- For a local service without authentication, leave both `SCIDISCOVERYBENCH_API_KEY` and `ASD_API_KEY` unset. Keep real keys out of Git and issue reports.
- [`.env.example`](../.env.example) is a reference. The CLI reads environment variables directly and does not load `.env`. The `SCIDISCOVERYBENCH_*` names take precedence over legacy `ASD_*` names.
- Set the model explicitly. The paper used GPT-6.2 Sol as the judge. The CLI defaults to `Qwen3.6-27B` if no model is configured. Record the model and prompt when comparing results.

## 3. Score the example and export a CSV

Start with one submission and one worker. The default request uses a strict JSON schema, temperature 0, a 2,048-token output budget, and `chat_template_kwargs.enable_thinking=false`.

```bash
python -m scidiscoverybench.score --input examples/submissions.jsonl --output runs/example_scores.jsonl --workers 1
```

Look for `Finished 1/1: completed`. Inspect the first result and export it to a new CSV file.

```bash
python -c "import json; r = json.loads(open('runs/example_scores.jsonl', encoding='utf-8').readline()); print(r['status'], r['review_model'], r.get('Total'))"
python scripts/export_scores.py --input runs/example_scores.jsonl --output runs/example_scores.csv
```

The CSV contains the identifiers, 16 criterion scores, four dimensions, total, status, model, and hashes. It omits proposal text. Missing scores stay blank.

### If your endpoint rejects the default request

Try JSON mode without the extra thinking parameter. Use a separate output path for each configuration.

```bash
python -m scidiscoverybench.score --input examples/submissions.jsonl --output runs/compatible_scores.jsonl --workers 1 --response-format json_object --omit-thinking-flag
```

If the endpoint does not accept `response_format`, change `json_object` to `none`. The response must still satisfy the [scoring prompt](../prompts/review_prompt.txt). For inspection and export, use the filename from the successful run.

## 4. Score your own proposals

Save UTF-8 JSON Lines as `runs/my_submissions.jsonl`, with one JSON object per line. For example, this fictional proposal uses a synthetic paper ID.

```json
{"id":"demo-01","system":"MyHarness","paper_id":"synthetic/demo01","material":{"proposal":"Does drift explain the difference between two sensors? Calibrate one sensor against a reference and leave the other unchanged. Reject the drift hypothesis if calibration fails to reduce the discrepancy."}}
```

| Field | What to supply |
| --- | --- |
| `id` | A unique submission ID. |
| `system` | The generating system. Submit one proposal per system and paper. |
| `paper_id` | For benchmark work, copy the exact `paper_id` from [the index](../data/papers.jsonl), such as `chemistry/2510.18860`. The CLI checks the format and allows synthetic IDs. Verify index membership separately. |
| `material` | The scientific question, motivation, hypothesis or conjecture, and validation plan. Include any paper context the evaluator needs. |

Only `material` accompanies the rubric in the model request. The scorer does not fetch a PDF or look up a paper by ID. Keep system names, internal scores, and prior reviews out of the material.

Use `proposal` for plain text, `Title` / `Motivation` / `Experiment` as in the bundled example, or `claim` / `plan` / `alternatives` / `evidence`. The last two fields can hold lists of strings. Field names are case-sensitive.

**Using the [generation prompt](../prompts/research_task.txt)?** Put its complete seven-field JSON response inside `material.proposal` as a JSON string. In Python, use `{"proposal": json.dumps(response_object, ensure_ascii=False)}` as the value of `material`. This preserves nested fields and optional nulls. Keys such as `research_question` and `validation_plan` are invalid directly under `material`.

```bash
python -m scidiscoverybench.score --input runs/my_submissions.jsonl --output runs/my_prepared.jsonl --prepare-only
python -m scidiscoverybench.score --input runs/my_submissions.jsonl --output runs/my_scores.jsonl --workers 1
```

## Interpret results and resume

| Status | Meaning |
| --- | --- |
| `prepared` | The input passed offline checks. No scores were requested. |
| `completed` | The response passed validation. Check for `null` scores before computing means. |
| `failed` | No valid response arrived within the attempt limit. Exclude the row from score averages. |

The scorer recomputes each dimension from four criteria. It uses unrounded dimensions for `Total = 0.30 × Novelty + 0.30 × Feasibility + 0.30 × Value + 0.10 × (10 − Risk)`, then rounds to one decimal place. A missing criterion makes its dimension and the total missing. `aggregate_corrected` indicates whether the scorer corrected a model-supplied aggregate.

Rerun the same **scoring** command to reuse completed records and retry unfinished ones. A fully cached example reports `cached=1, pending=0`. Use a fresh output path after changing the material, model, endpoint, prompt, token budget, or response settings. Use one process per output file. Increase `--workers` only within your provider's rate limits. The default `--attempts 3` allows three attempts per submission, including the first request.

## Aggregate benchmark results

For comparisons across generators, use the [matched aggregation workflow](../RESULTS.md#aggregate-local-runs). Run it on the original scored JSONL files. It recomputes each score from the 16 subscores, keeps full precision and rounds only final group means. Averaging the one-decimal display fields can change the results.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| `No module named scidiscoverybench` | Return to the repository root and use `python -m scidiscoverybench.score`. |
| Output already exists | Offline checks and CSV exports require a new destination filename. |
| Invalid base URL or failed review | Check the API root, model ID, credentials, and service logs. The CLI suppresses raw provider errors. Try the compatibility settings above if needed. |
| Invalid material | Pass the original submission, check field names, and remove empty content or duplicate IDs and system/paper pairs. |
| Input or output too long | The default input limit is 250,000 UTF-8 bytes. Check your provider's context limit separately. Adjust `--max-input-bytes` or `--max-tokens` as needed. |

Run `python -m scidiscoverybench.score --help` for all options. Scorer exit codes are `0` for success, `1` for failed submissions, `2` for invalid input or settings, and `130` for interruption.
