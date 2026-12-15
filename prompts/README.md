# SciDiscoveryBench prompts

These templates correspond to the benchmark and evaluator validation experiments described in the paper.

| Template | Input | Use |
| --- | --- | --- |
| [Shared generation task](research_task.txt) | Structured source-paper summary | Replace `{{structured_summary}}` with the summary. Return one proposal under the final JSON structure in the template. Harnesses use their own intermediate steps. |
| [Direct scoring and 16-criterion rubric](review_prompt.txt) | Proposal or central question with context | Replace `{{RESEARCH_QUESTION}}` with the scientific material, or pass it separately to the [scoring CLI](../examples/README.md). Omit harness and generator labels and internal scores. |
| [Reviewer-comment mapping](reviewer_comment_mapping.txt) | Paper ID, title, abstract, and numbered review passages | Identify the central question, cite eligible passages, and map them to criterion-level reference scores. Keep unsupported criteria as `null`. |

## Direct scoring and reference mapping

The 16 criteria are divided into novelty (N1–N4), feasibility (F1–F4), scientific value (V1–V4), and research risk (R1–R4). Each dimension is an equal-weight mean of its four criteria. The total uses the unrounded dimension scores as `0.30 N + 0.30 F + 0.30 V + 0.10 (10 − R)`. All reported scores are on a 0–10 scale. A missing item leaves its dimension and the total missing.

In the OpenReview experiment, GPT-6.2 Sol reads the title, abstract, and numbered review passages in the mapping call. Reference scores require review evidence linked to the central question or its investigative route. A separate direct call receives the central question verbatim and the title and abstract. It uses the direct-scoring template without the material placeholder and has no access to the reviews or reference scores. A comparison includes a paper only when both scores exist for that outcome.
