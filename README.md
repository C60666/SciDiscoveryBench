<h1 align="center">SciDiscoveryBench</h1>

<p align="center"><strong>Benchmark for AI Scientific Discovery Process</strong></p>

<p align="center">
  <a href="https://c60666.github.io/SciDiscoveryBench/">🌐 Project site</a> &nbsp;·&nbsp;
  <a href="https://c60666.github.io/SciDiscoveryBench/#results">📊 Interactive results</a> &nbsp;·&nbsp;
  <a href="data/papers.jsonl">📚 Papers</a> &nbsp;·&nbsp;
  <a href="prompts/README.md">📝 Prompts</a> &nbsp;·&nbsp;
  <a href="examples/README.md">🛠️ Scoring guide</a>
</p>

**Can AI discover scientific questions worth investigating?** SciDiscoveryBench evaluates how research systems turn a paper into a new question, a hypothesis or conjecture, and a plan that could refute it.

| Source papers | Disciplines | Research harnesses | Generators | Scoring criteria |
| :---: | :---: | :---: | :---: | :---: |
| **100** | **4** | **20** | **5** | **16** |

<details>
<summary><strong>Read the full abstract</strong></summary>

Can AI discover scientific questions worth investigating? Despite recent advances in AI-driven scientific discovery, systematically evaluating the quality of AI-generated research questions remains challenging, particularly across disciplines with different scientific objectives and validation methodologies.

We introduce **SciDiscoveryBench**, a cross-disciplinary benchmark for evaluating the ability of AI research systems to formulate meaningful and testable scientific questions. SciDiscoveryBench comprises 100 scientific papers evenly distributed across computer science, mathematics, physics, and chemistry, and evaluates 20 research harnesses and five generation models. Each system is tasked with identifying a research question that extends existing work and developing a corresponding validation plan. To enable systematic comparison, we establish a unified evaluation rubric consisting of 16 criteria across four dimensions: novelty, feasibility, scientific value, and research risk. We further assess the alignment of automated evaluation with peer-review evidence using an independent collection of 300 OpenReview submissions and 774 high-confidence reviews.

Our experiments reveal distinct trade-offs among research systems. No single generation model leads across all evaluation dimensions, while different harnesses operating with the same generation model can achieve comparable overall scores at substantially different generation costs. In the peer-review alignment analysis, direct scores with literature retrieval and review-derived scores differ by at most one point on a ten-point scale for 96.2% of submissions with complete paired totals. Agreement is higher for feasibility and scientific value than for novelty.

These findings highlight the limitations of evaluating scientific discovery systems through a single aggregate score. SciDiscoveryBench provides a unified, multidimensional evaluation framework for characterizing the scientific question discovery capabilities, cost-effectiveness, and evaluation reliability of AI research systems.

</details>

## Benchmark results

The benchmark contains **2,000 planned paper–harness pairs**. The comparison uses the **1,999 pairs** with complete scores across all five generators. GPT-6.2 Sol judges the proposals without generator names, harness labels, or internal ratings.

| Generation model | Overall ↑ | Novelty ↑ | Feasibility ↑ | Scientific value ↑ | Research risk ↓ |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT-6.2 Sol | **6.937** | 6.573 | **7.572** | 7.190 | **4.633** |
| Gemini 4 Neon | 6.658 | **7.030** | 6.436 | **7.295** | 5.710 |
| Claude Sonnet 5.5 | 6.272 | 6.748 | 5.791 | 7.223 | 6.565 |
| DeepSeek V4.1 Flash | 6.247 | 6.544 | 6.005 | 7.084 | 6.426 |
| Qwen3.6-27B | 5.637 | 5.844 | 5.360 | 6.535 | 6.851 |

Higher is better except for raw research risk. Qwen3.6-27B proposals come from an earlier generation protocol and use the same scoring rubric.

- **Quality.** GPT-6.2 Sol leads in feasibility and has the lowest risk. Gemini 4 Neon leads in novelty and scientific value.
- **Cost.** With GPT-6.2 Sol, IRIS and SciAgents differ by just 0.009 points in mean score. Their recorded charges per 100 proposals are USD 0.56 and USD 7.86, respectively.

[Compare harnesses](https://c60666.github.io/SciDiscoveryBench/#results) · [Explore costs and scores](https://c60666.github.io/SciDiscoveryBench/#efficiency)

## How it works

![Generation and evaluation of research questions across four disciplines](docs/site-assets/benchmark-workflow-detailed.webp)

1. **Start from the same evidence.** Each workflow receives a structured summary of one paper. The corpus contains 25 papers each from computer science, mathematics, physics, and chemistry.
2. **Propose one extension.** The [generation task](prompts/research_task.txt) asks for a question, its motivation, a hypothesis or conjecture, and a validation plan with explicit falsification criteria.
3. **Score the proposal.** The [rubric](prompts/review_prompt.txt) assigns four criteria to each dimension. Each dimension is the mean of its four scores on a 0–10 scale. For the benchmark results, we recompute proposal totals from their recorded dimension scores and round after averaging across proposals.

```text
Overall = 0.30 × Novelty + 0.30 × Feasibility + 0.30 × Value + 0.10 × (10 − Risk)
```

## Peer-review alignment

With literature retrieval, **50 of 52 submissions (96.2%)** with complete paired totals are within one point on the 0–10 scale. The Spearman rank correlation for these totals is 0.524.

| Outcome | Paired papers | Within one point |
| --- | ---: | ---: |
| Novelty | 170 | 74.7% |
| Feasibility | 144 | 86.8% |
| Scientific value | 116 | 83.6% |
| Research risk | 188 | 85.1% |
| Overall | 52 | 96.2% |

The OpenReview sample includes 300 submissions from ICLR, ICML, and NeurIPS 2026 and 774 reviews with confidence of at least 4. GPT-6.2 Sol [maps review passages to the rubric](prompts/reviewer_comment_mapping.txt) to construct reference scores. A separate scoring route uses the same central question, the paper title and abstract, and results from model-directed Crossref queries. Each row includes submissions for which both scores are available. Reviewer comments are the evidence for the mapped scores.

[View agreement by dimension](https://c60666.github.io/SciDiscoveryBench/#peer-review)

## Quick start

**Try the scorer offline with Python 3.10 or newer.** The command-line tools use only the Python standard library. You can validate a sample and inspect the paper index without an API key, a GPU, or any package installation.

### 1. Get the repository

```bash
git clone https://github.com/C60666/SciDiscoveryBench.git
cd SciDiscoveryBench
```

You can also [download the ZIP](https://github.com/C60666/SciDiscoveryBench/archive/refs/heads/main.zip), extract it, and open a terminal in `SciDiscoveryBench-main`. Run the commands below from the folder containing `scidiscoverybench/`, `examples/`, and `scripts/`. If needed, replace `python` with `python3` on macOS or Linux, or `py -3` on Windows.

### 2. Check the example and paper index

```bash
python --version
python -m scidiscoverybench.score --input examples/submissions.jsonl --output runs/example_prepared.jsonl --prepare-only
python scripts/download_pdfs.py --dry-run
```

- The first check validates [one synthetic proposal](examples/submissions.jsonl) and creates `runs/example_prepared.jsonl` with `status` set to `prepared`. Use a new output filename to repeat this check.
- The dry run reads the [paper index](data/papers.jsonl). Expect `"files": 100` and `"network_requests": 0`. It leaves the PDFs on arXiv.

### 3. Get scores

Follow the **[scoring guide](examples/README.md#2-configure-an-evaluator)** to connect a Chat Completions endpoint, score the original submission, and export a CSV. You can also [submit your own proposals](examples/README.md#4-score-your-own-proposals).

## Research harness sources

<details>
<summary><strong>View all 20 systems, papers, repositories, and affiliations</strong></summary>

The two similarly named AI-Researcher systems are distinguished as **HKUDS** and **Stanford**. CycleResearcher's official code is hosted in the **Researcher** repository.

| System | Paper | Code | Main affiliations |
| --- | --- | --- | --- |
| AI Scientist · Sakana | [The AI Scientist: Towards Fully Automated Open-Ended Scientific Discovery](https://arxiv.org/abs/2408.06292) | [Code](https://github.com/SakanaAI/AI-Scientist) | Sakana AI, University of Oxford, University of British Columbia, Vector Institute |
| ResearchAgent | [ResearchAgent: Iterative Research Idea Generation over Scientific Literature with Large Language Models](https://arxiv.org/abs/2404.07738) | [Code](https://github.com/JinheonBaek/ResearchAgent) | KAIST, Microsoft Research, DeepAuto.ai |
| IdeaScientist | [IdeaScientist: Orchestrating Agents for Grounded Scientific Ideation](https://arxiv.org/abs/2610.04074) | [Code](https://github.com/jiarui-liu/IdeaScientist) | Meta Reality Labs / FAIR, Carnegie Mellon University and collaborators |
| SciAgents | [SciAgents: Automating scientific discovery through multi-agent intelligent graph reasoning](https://arxiv.org/abs/2409.05556) | [Code](https://github.com/lamm-mit/SciAgentsDiscovery) | Massachusetts Institute of Technology, LAMM / Markus Buehler group |
| SciMON | [SciMON: Scientific Inspiration Machines Optimized for Novelty](https://arxiv.org/abs/2305.14259) | [Code](https://github.com/EagleW/Scientific-Inspiration-Machines-Optimized-for-Novelty) | University of Illinois Urbana-Champaign, Allen Institute for AI, Hebrew University of Jerusalem |
| InfAL | [InfAL: Inference Time Adversarial Learning for Improving Research Ideation](https://aclanthology.org/2025.findings-emnlp.667/) | [Code](https://github.com/amir-hassan25/InfAL) | University of Virginia, Department of Computer Science |
| IDEAgent | [IDEAgent: Agentic Quality-Diversity Search for Research Idea Generation](https://arxiv.org/abs/2607.22375) | [Code](https://github.com/declare-lab/IDEAgent) | Nanyang Technological University, DeCLaRe Lab |
| IRIS | [IRIS: Interactive Research Ideation System for Accelerating Scientific Discovery](https://arxiv.org/abs/2504.16728) | [Code](https://github.com/Anikethh/IRIS-Interactive-Research-Ideation-System) | TCS Research, Yale University |
| AI-Researcher · Stanford | [Can LLMs Generate Novel Research Ideas? A Large-Scale Human Study with 100+ NLP Researchers](https://arxiv.org/abs/2409.04109) | [Code](https://github.com/NoviScl/AI-Researcher) | Stanford University |
| EvoScientist | [EvoScientist: Towards Multi-Agent Evolving AI Scientists for End-to-End Scientific Discovery](https://arxiv.org/abs/2603.08127) | [Code](https://github.com/EvoScientist/EvoScientist) | Huawei, Vrije Universiteit Amsterdam, Leiden University |
| CoI-Agent | [Chain of Ideas: Revolutionizing Research Via Novel Idea Development with LLM Agents](https://arxiv.org/abs/2410.13185) | [Code](https://github.com/DAMO-NLP-SG/CoI-Agent) | Alibaba DAMO Academy, Zhejiang University, University of Science and Technology of China |
| DeepScientist | [DeepScientist: Advancing Frontier-Pushing Scientific Findings Progressively](https://arxiv.org/abs/2509.26603) | [Code](https://github.com/ResearAI/DeepScientist) | Westlake University, Yue Zhang and collaborators |
| CycleResearcher | [CycleResearcher: Improving Automated Research via Automated Review](https://arxiv.org/abs/2411.00816) | [Code](https://github.com/zhu-minjun/Researcher) | Westlake University, Zhejiang University, William & Mary |
| MOOSE | [Large Language Models for Automated Open-domain Scientific Hypotheses Discovery](https://arxiv.org/abs/2309.02726) | [Code](https://github.com/ZonglinY/MOOSE) | Nanyang Technological University, University of Texas at Dallas, Huazhong University of Science and Technology, Singapore University of Technology and Design |
| AutoResearchClaw | [AutoResearchClaw: Self-Reinforcing Autonomous Research with Human-AI Collaboration](https://arxiv.org/abs/2605.20025) | [Code](https://github.com/aiming-lab/AutoResearchClaw) | University of North Carolina at Chapel Hill, AIMING Lab and collaborators |
| DiscoveryRSI | [DiscoveryRSI: Recursively Learning to Discover Valuable Hypotheses](https://arxiv.org/abs/2610.23839) | [Code](https://github.com/Gen-Verse/DiscoveryRSI) | PhAI Labs, Chinese University of Hong Kong, University of Michigan, National University of Singapore and collaborators |
| Dr-Claw | [Dr. Claw: An AI Scientist Workspace for Vibe Research](https://arxiv.org/abs/2609.00365) | [Code](https://github.com/OpenLAIR/dr-claw) | Lehigh University, University of Illinois Chicago, University of Pennsylvania, University of Maryland, University of Notre Dame, University of British Columbia, OpenLAIR |
| NOVA | [Nova: An Iterative Planning and Search Approach to Enhance Novelty and Diversity of LLM Generated Ideas](https://arxiv.org/abs/2410.14255) | [Code](https://github.com/hflyzju/Nova) | Westlake University, Zhejiang University, University of Electronic Science and Technology of China, China Life R&D Center, Carnegie Mellon University, Southeast University, University of Oxford |
| AI-Researcher · HKUDS | [AI-Researcher: Autonomous Scientific Innovation](https://arxiv.org/abs/2505.18705) | [Code](https://github.com/HKUDS/AI-Researcher) | University of Hong Kong, HKUDS / Chao Huang group |
| SciPIP | [SciPIP: An LLM-based Scientific Paper Idea Proposer](https://arxiv.org/abs/2410.23166) | [Code](https://github.com/cheerss/SciPIP) | Zhejiang University, Alibaba Cloud, Zhejiang University of Technology |

Affiliations describe the original authorship and do not imply participation in or endorsement of this benchmark.

</details>

## License

Project-authored code and materials are available under the [MIT License](LICENSE). See [third-party notices](docs/legal/third-party-notices.md) for paper metadata, PDF access, and upstream research systems.
