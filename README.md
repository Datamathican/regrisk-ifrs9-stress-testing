# RegRisk | IFRS 9 & Credit Risk Stress Testing

[![CI](https://github.com/Datamathican/regrisk-ifrs9-stress-testing/actions/workflows/ci.yml/badge.svg)](https://github.com/Datamathican/regrisk-ifrs9-stress-testing/actions/workflows/ci.yml)

AI-assisted educational Python and SQLite ECL engine using fictional lending accounts. No employer data or live deployment. Not an IFRS 9 compliant model.

```mermaid
flowchart LR
 A[Synthetic accounts] --> B[Staging] --> C[Scenario PD LGD EAD] --> D[Discounted ECL] --> E[Weighted ECL] --> F[SQL controls and reports]
```

## Reproduce
Python 3.11+; from repository root:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
python regrisk.py --output outputs
```

## Scenarios
| Scenario | Weight | PD multiplier | LGD multiplier |
|---|---:|---:|---:|
| Upside | 20% | 0.75 | 0.90 |
| Baseline | 50% | 1.00 | 1.00 |
| Downside | 30% | 1.60 | 1.20 |

These are illustrative macroeconomic proxies, not forecast GDP or unemployment models. See [methodology](docs/methodology.md), [data dictionary](docs/data_dictionary.md), [interview guide](INTERVIEW_GUIDE.md) and [actual metrics](reports/metrics.json). Ten local tests passed. CI configured but remote execution unverified.

## Reproduced results

5,000 accounts; exposure £625,042,578.93; weighted ECL £38,773,446.26. Four SQL controls returned zero failures.

- upside: £24,785,230.44
- baseline: £33,789,181.41
- downside: £56,406,031.55
