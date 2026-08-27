# GenAd Studio: Agentic Short-Video Advertising Lab

> Project Case 05 / Generative Media

An agentic short-video advertising research lab for audience insight, script planning, storyboard generation, VLM review, and A/B learning.

This repository is a standalone public portfolio project. All data and results are synthetic or public-safe demonstration artifacts. It contains no private datasets, credentials, proprietary reports, user records, or sensitive operational information.

## Research Question

How can generative media improve creative throughput while preserving brand safety, quality gates, and human creative control?

## Method Stack

Multimodal LLM · Text-to-Video · VLM Judge · Brand Safety

## Key Results

| Metric | Result | Interpretation |
| --- | ---: | --- |
| Brand safety pass rate | 93% | Synthetic campaign variants after review gate |
| Storyboard readiness | 0.88 | Human-reviewable structure and visual consistency score |
| Creative iteration speed | +2.7x | Variant production throughput versus manual-only baseline |

## Research Figures

![Agentic creative workflow](docs/figures/creative_workflow.svg)

**Figure:** Agentic creative workflow.
![Creative quality radar](docs/figures/quality_radar.svg)

**Figure:** Creative quality radar.
![A/B learning result panel](docs/figures/ab_learning_results.svg)

**Figure:** A/B learning result panel.

## Repository Structure

```text
.
├── README.md
├── data/
│   └── public_safe_results.csv
├── docs/
│   ├── index.html
│   └── figures/
├── results/
│   └── key_findings.md
└── scripts/
    └── reproduce_results.py
```

## Reproduce

The reproduction script uses only Python standard library functions and deterministic data bundled in this repository.

```bash
python3 scripts/reproduce_results.py
```

## Research Design Principles

- Evidence first: every conclusion should be connected to an inspectable signal.
- Human review: model outputs support judgement, not blind automation.
- Explicit uncertainty: scenario branches, risk gates, or review flags are visible.
- Public-safe release: results are designed for portfolio demonstration, not disclosure of private material.

## License

Released under the MIT License.
