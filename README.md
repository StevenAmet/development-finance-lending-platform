# Development Finance & Lending Product Platform

**Author: Steven Amet**

Independent educational product-development and portfolio simulation, inspired by development finance and on-lender delivery models. No affiliation with any financial institution is claimed; no official schemes, proprietary policies, real borrower data or credit approvals. Designed to demonstrate lending product design, risk-sharing, financial modelling, systems implementation, governance and management information.

## Live dashboard

Suggested Streamlit subdomain: `development-finance-lending-platform-sa` (not yet verified). Deploy from this repository, main branch, app.py, Python 3.12. Leave secrets blank.

## Contextual financial explanations (V1.2)

Native Streamlit help tooltips on metrics and configuration inputs, plus table column-header explanations, covering EAD, expected losses, guarantee cap, DSCR, NACE, weighted PD/LGD, borrower pricing and risk appetite. The expanded glossary is also included in the Excel report.

## How to use me

The application includes a dedicated compact report-style guide, worked SME example, financial definitions and methodology. [Read the full guide](docs/HOW_TO_USE.md).

[Calculated worked examples for all four products](examples/RESULTS.md) — reproducible using the same engine as the platform.

## One-click product examples

| Scheme | Illustrative capacity | Max loan | Max term | Coverage | Portfolio cap |
|---|---:|---:|---:|---:|---:|
| SME Growth | €100m | €1m | 7 years | 80% | 15% |
| Green Investment | €75m | €1m | 10 years | 80% | 15% |
| Working Capital | €50m | €500k | 3 years | 70% | 12% |
| Residential Development | €120m | €5m | 3 years | 50% | 15% |

All parameters fictional and editable. Housing is a simplified amortising exposure, not a construction drawdown model.

## Features

- Product configuration: capacity, borrower eligibility, loan amount, maturity, commercial/supported rates, guarantee coverage and cap.
- Scheme eligibility checks with explanations; passing does not constitute a lender credit decision.
- Loan amortisation, payment comparison, lifetime interest savings and DSCR.
- Seeded synthetic portfolio; on-lender allocation, utilisation, remaining non-revolving capacity, outstanding EAD, NACE Rev. 2.1 section and selected two-digit division reporting, sector-level PD/LGD, arrears, NPL proxy, gross losses and regional concentrations.
- Risk-sharing and stress: performing PD×LGD×EAD plus conditional loss on 90+ DPD balances; payout capped at a share of original enrolled principal.
- Risk appetite monitoring, explicit illustrative limits, lifecycle checklist, executable UAT criteria.
- Excel research pack containing assumptions, calculations, simulated loan ledger, scenario comparisons, governance and metric explanations.
- Compact institutional dark theme and browser print stylesheet shared with other portfolio dashboards.

## NACE classification

29 selected two-digit divisions, abbreviated display labels and lettered sections from [NACE Rev. 2.1](https://eur-lex.europa.eu/eli/reg_del/2023/137/oj). Division and section tables reconcile to portfolio EAD and gross loss; filters keep the whole-book denominator. Synthetic assignments are not official borrower classifications. Housing assumes own-account property development (68), not construction contracting (41). The division concentration tolerance is illustrative (20%, or 100% for targeted housing).

## Methodology and limitations

Original lending is cumulative principal advanced. Outstanding EAD is scheduled amortised principal. Synthetic arrears statuses are not derived from actual missed payments; 90+ DPD is an illustrative NPL proxy. Guarantee coverage applies to modelled losses; the aggregate cap is a percentage of original enrolled principal. Applying a cap to an aggregate expected-loss proxy is not the true expected value of a capped claim. No actuarial simulation, IFRS 9 ECL, actual claim timing, regulatory capital relief, guarantee fees, macro calibration or real credit policy. Supported borrower rates are assumptions, not priced from funding costs. Projected savings assume full contractual repayment. No causal additionality or actual economic impact asserted. Real products require legal, State aid, credit, compliance, funding, risk and operational review.

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Generate report and test

```bash
python generate_examples.py
pip install pytest
python -m pytest -q
```

GitHub Actions runs tests and generates the synthetic worked examples. No paid services or API credentials.

## Project structure

```text
app.py                    Streamlit product development workbench
engine.py                 Pricing, eligibility, portfolio, guarantees, risk
governance.py             Product lifecycle and executable UAT checks
docs/HOW_TO_USE.md         Shared learning guide
generate_examples.py      Reproducible worked product reports
examples/RESULTS.md        Generated examples
.streamlit/                Compact institutional style
tests/                     Calculation and app smoke tests
.github/workflows/         Automated validation and reports
```
