# SciDiscoveryBench v0.8 · Main benchmark

[Generator means](README.md#benchmark-results) · [Figures](https://c60666.github.io/SciDiscoveryBench/#results) · [Aggregation code](scripts/aggregate_results.py)

All five generators share 1,999 paper–harness pairs. One Claude proposal from AI-Researcher (Stanford) in computer science could not be scored. We excluded this pair for every generator. The sample includes 9,995 scored proposals.

We average the four original ratings in each dimension, calculate each proposal's weighted score and average across matched pairs. The weights are 30% each for novelty, feasibility and scientific value, plus 10% for 10 minus raw risk. Only the final reported means and contrasts are rounded to three decimal places, with ties rounded half up. Earlier summaries used rounded inputs.

## Mean overall scores by discipline

Each discipline contributes 25 papers. Computer science includes 499 matched pairs and each other discipline includes 500.

| Generator | Computer science | Mathematics | Physics | Chemistry |
| --- | ---: | ---: | ---: | ---: |
| GPT-6.2 Sol | 6.922 | 6.971 | 6.941 | 6.889 |
| Gemini 4 Neon | 6.635 | 6.632 | 6.665 | 6.627 |
| Claude Sonnet 5.5 | 6.424 | 6.007 | 6.222 | 6.393 |
| DeepSeek V4.1 Flash | 6.355 | 6.105 | 6.210 | 6.288 |
| Qwen3.6-27B | 5.772 | 5.366 | 5.612 | 5.761 |

## Mean overall scores by harness

Rows follow the unrounded GPT-6.2 Sol means. Bold marks the highest score within each row. The Qwen cohort used an earlier generation protocol.

| Harness | Matched papers | GPT-6.2 Sol | Gemini 4 Neon | Claude Sonnet 5.5 | DeepSeek V4.1 Flash | Qwen3.6-27B |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| IRIS | 100 | **7.096** | 6.718 | 6.362 | 6.273 | 5.648 |
| AI-Researcher (Stanford) | 99 | **7.092** | 6.491 | 5.918 | 6.151 | 5.613 |
| SciAgents | 100 | **7.087** | 6.572 | 6.059 | 5.784 | 5.858 |
| IDEAgent | 100 | **7.086** | 6.714 | 6.086 | 5.839 | 5.514 |
| SciPIP | 100 | **7.080** | 6.485 | 6.149 | 6.204 | 5.176 |
| EvoScientist | 100 | **7.065** | 6.727 | 6.387 | 6.374 | 5.799 |
| NOVA | 100 | **7.008** | 6.660 | 6.172 | 6.326 | 5.541 |
| ResearchAgent | 100 | **7.008** | 6.700 | 6.352 | 6.428 | 5.589 |
| SciMON | 100 | **7.006** | 6.672 | 6.306 | 6.402 | 5.761 |
| CycleResearcher | 100 | **6.931** | 6.658 | 6.339 | 6.294 | 5.994 |
| AI Scientist (Sakana) | 100 | **6.899** | 6.682 | 6.425 | 6.304 | 5.766 |
| CoI-Agent | 100 | **6.893** | 6.595 | 6.296 | 6.306 | 5.546 |
| AI-Researcher (HKUDS) | 100 | **6.882** | 6.632 | 6.342 | 6.344 | 5.274 |
| MOOSE | 100 | **6.882** | 6.632 | 6.273 | 6.213 | 5.632 |
| DiscoveryRSI | 100 | **6.844** | 6.692 | 6.285 | 6.279 | 5.622 |
| DeepScientist | 100 | **6.840** | 6.711 | 6.298 | 6.354 | 5.851 |
| Dr-Claw | 100 | **6.812** | 6.607 | 6.334 | 6.285 | 5.793 |
| AutoResearchClaw | 100 | **6.789** | 6.642 | 6.344 | 6.264 | 5.577 |
| IdeaScientist | 100 | **6.696** | 6.543 | 6.156 | 6.039 | 5.326 |
| InfAL | 100 | 6.620 | **6.661** | 6.341 | 6.326 | 5.676 |

## GPT-6.2 Sol generation costs and uncertainty

The intervals use 10,000 percentile bootstrap replicates. We sort source paper IDs, resample 25 papers with replacement within each discipline in alphabetical order and keep each draw paired across harnesses. Each mean uses the eligible observations in that replicate. We used NumPy's default_rng with seed 322649 and the 2.5th and 97.5th percentiles. Charges cover all 100 generation tasks per harness, including internal calls and excluding evaluation.

| Harness | Mean | Lower 95% | Upper 95% | USD per 100 proposals |
| --- | ---: | ---: | ---: | ---: |
| IRIS | 7.096 | 7.039 | 7.152 | 0.5624 |
| AI-Researcher (Stanford) | 7.092 | 7.013 | 7.168 | 0.8936 |
| SciAgents | 7.087 | 7.019 | 7.155 | 7.8603 |
| IDEAgent | 7.086 | 7.010 | 7.163 | 1.2175 |
| SciPIP | 7.080 | 7.020 | 7.142 | 0.5012 |
| EvoScientist | 7.065 | 7.007 | 7.125 | 0.6413 |
| NOVA | 7.008 | 6.934 | 7.081 | 0.6758 |
| ResearchAgent | 7.008 | 6.952 | 7.060 | 1.2865 |
| SciMON | 7.006 | 6.928 | 7.080 | 0.2703 |
| CycleResearcher | 6.931 | 6.867 | 6.995 | 0.5408 |
| AI Scientist (Sakana) | 6.899 | 6.812 | 6.984 | 0.3587 |
| CoI-Agent | 6.893 | 6.832 | 6.953 | 0.4692 |
| AI-Researcher (HKUDS) | 6.882 | 6.819 | 6.942 | 0.4411 |
| MOOSE | 6.882 | 6.787 | 6.967 | 0.4371 |
| DiscoveryRSI | 6.844 | 6.763 | 6.924 | 0.3875 |
| DeepScientist | 6.840 | 6.769 | 6.909 | 0.3705 |
| Dr-Claw | 6.812 | 6.729 | 6.888 | 1.7297 |
| AutoResearchClaw | 6.789 | 6.710 | 6.865 | 0.3714 |
| IdeaScientist | 6.696 | 6.622 | 6.768 | 3.7255 |
| InfAL | 6.620 | 6.557 | 6.686 | 0.5520 |

IRIS scored 0.196 points above AI Scientist (Sakana) across 100 paired inputs (95% paired interval 0.104 to 0.288). IRIS scored 0.008 points above SciAgents. Subtracting independently rounded means can give a different last digit.

## Aggregate local runs

Use one scored JSONL file per generator, with the same harness names in the `system` field and the same `paper_id` convention across files. Each pair must be unique within a file. See the [scoring guide](examples/README.md) for the input format. For example, to compare two local runs, use a fresh output path.

```bash
python scripts/aggregate_results.py --run model-A runs/a.jsonl --run model-B runs/b.jsonl --output runs/means.csv
```

The script uses only completed records with all 16 subscores in every run. It reports generator, harness and discipline means with sample counts. The separate one-decimal display fields are ignored. The repository includes aggregate results. Individual scoring records are excluded.
