# Worked development finance examples

Independent fictional simulations, seed 42, baseline lender utilisation. These are illustrative schemes, not official institutional products, real borrower data, credit decisions or forecasts. [Full user guide](../docs/HOW_TO_USE.md).

## Product comparison

| Scheme | Capacity | Original lending | Outstanding EAD | Loans | Utilisation | Base loss proxy | Severe loss proxy |
|---|---:|---:|---:|---:|---:|---:|---:|
| SME Growth Loan Scheme | €100,000,000 | €67,000,000 | €50,567,091 | 670 | 67.0% | €1,920,450 | €5,306,856 |
| Green Investment Loan Scheme | €75,000,000 | €50,250,000 | €39,197,245 | 503 | 67.0% | €693,645 | €2,636,124 |
| SME Working Capital Scheme | €50,000,000 | €33,500,000 | €26,858,693 | 514 | 67.0% | €1,337,295 | €4,051,468 |
| Residential Development Finance | €120,000,000 | €80,400,000 | €64,877,781 | 53 | 67.0% | €1,486,581 | €6,431,570 |

## SME Growth Loan Scheme

Objective: Business expansion. Target: Irish SME. Loan size €25,000–€1,000,000, maximum 7 years. Coverage 80%; cap 15% of original lending.

Worked borrower: €250,000, 7 years. Commercial rate 7.00%, supported rate 5.00%. Monthly repayment €3,773.17 vs €3,533.48; lifetime interest saving €20,134.19 excluding fees.

| Scenario | Gross loss proxy | Guarantor | Lender | Cap | Cap binds |
|---|---:|---:|---:|---:|---|
| Base | €1,920,450 | €1,536,360 | €384,090 | €10,050,000 | False |
| Downside | €3,142,653 | €2,514,122 | €628,531 | €10,050,000 | False |
| Severe | €5,306,856 | €4,245,484 | €1,061,371 | €10,050,000 | False |

| On-lender | Allocated | Drawn | Available | Utilisation |
|---|---:|---:|---:|---:|
| On-lender A | €35,000,000 | €28,000,000 | €7,000,000 | 80.0% |
| On-lender B | €30,000,000 | €18,000,000 | €12,000,000 | 60.0% |
| On-lender C | €20,000,000 | €9,000,000 | €11,000,000 | 45.0% |
| On-lender D | €15,000,000 | €12,000,000 | €3,000,000 | 80.0% |

30+ DPD arrears 8.87%; 90+ DPD proxy 4.10%; projected lifetime interest savings €4,637,812. These are synthetic metrics, not observed outcomes.

Illustrative UAT: 9/9 checks passed.

## Green Investment Loan Scheme

Objective: Energy efficiency / renewable energy. Target: Irish SME. Loan size €10,000–€1,000,000, maximum 10 years. Coverage 80%; cap 15% of original lending.

Worked borrower: €250,000, 10 years. Commercial rate 6.50%, supported rate 4.50%. Monthly repayment €2,838.70 vs €2,590.96; lifetime interest saving €29,728.71 excluding fees.

| Scenario | Gross loss proxy | Guarantor | Lender | Cap | Cap binds |
|---|---:|---:|---:|---:|---|
| Base | €693,645 | €554,916 | €138,729 | €7,537,500 | False |
| Downside | €1,364,138 | €1,091,310 | €272,828 | €7,537,500 | False |
| Severe | €2,636,124 | €2,108,899 | €527,225 | €7,537,500 | False |

| On-lender | Allocated | Drawn | Available | Utilisation |
|---|---:|---:|---:|---:|
| On-lender A | €26,250,000 | €21,000,000 | €5,250,000 | 80.0% |
| On-lender B | €22,500,000 | €13,500,000 | €9,000,000 | 60.0% |
| On-lender C | €15,000,000 | €6,750,000 | €8,250,000 | 45.0% |
| On-lender D | €11,250,000 | €9,000,000 | €2,250,000 | 80.0% |

30+ DPD arrears 2.53%; 90+ DPD proxy 0.98%; projected lifetime interest savings €5,274,722. These are synthetic metrics, not observed outcomes.

Illustrative UAT: 10/10 checks passed.

## SME Working Capital Scheme

Objective: Working capital. Target: Irish SME. Loan size €10,000–€500,000, maximum 3 years. Coverage 70%; cap 12% of original lending.

Worked borrower: €250,000, 3 years. Commercial rate 7.50%, supported rate 5.50%. Monthly repayment €7,776.55 vs €7,548.98; lifetime interest saving €8,192.85 excluding fees.

| Scenario | Gross loss proxy | Guarantor | Lender | Cap | Cap binds |
|---|---:|---:|---:|---:|---|
| Base | €1,337,295 | €936,107 | €401,189 | €4,020,000 | False |
| Downside | €2,307,164 | €1,615,015 | €692,149 | €4,020,000 | False |
| Severe | €4,051,468 | €2,836,028 | €1,215,440 | €4,020,000 | False |

| On-lender | Allocated | Drawn | Available | Utilisation |
|---|---:|---:|---:|---:|
| On-lender A | €17,500,000 | €14,000,000 | €3,500,000 | 80.0% |
| On-lender B | €15,000,000 | €9,000,000 | €6,000,000 | 60.0% |
| On-lender C | €10,000,000 | €4,500,000 | €5,500,000 | 45.0% |
| On-lender D | €7,500,000 | €6,000,000 | €1,500,000 | 80.0% |

30+ DPD arrears 10.79%; 90+ DPD proxy 4.44%; projected lifetime interest savings €741,527. These are synthetic metrics, not observed outcomes.

Illustrative UAT: 9/9 checks passed.

## Residential Development Finance

Objective: Residential development. Target: Irish SME developer. Loan size €250,000–€5,000,000, maximum 3 years. Coverage 50%; cap 15% of original lending.

Worked borrower: €250,000, 3 years. Commercial rate 8.50%, supported rate 6.50%. Monthly repayment €7,891.88 vs €7,662.25; lifetime interest saving €8,266.81 excluding fees.

| Scenario | Gross loss proxy | Guarantor | Lender | Cap | Cap binds |
|---|---:|---:|---:|---:|---|
| Base | €1,486,581 | €743,291 | €743,291 | €12,060,000 | False |
| Downside | €3,176,633 | €1,588,317 | €1,588,317 | €12,060,000 | False |
| Severe | €6,431,570 | €3,215,785 | €3,215,785 | €12,060,000 | False |

| On-lender | Allocated | Drawn | Available | Utilisation |
|---|---:|---:|---:|---:|
| On-lender A | €42,000,000 | €33,600,000 | €8,400,000 | 80.0% |
| On-lender B | €36,000,000 | €21,600,000 | €14,400,000 | 60.0% |
| On-lender C | €24,000,000 | €10,800,000 | €13,200,000 | 45.0% |
| On-lender D | €18,000,000 | €14,400,000 | €3,600,000 | 80.0% |

30+ DPD arrears 2.60%; 90+ DPD proxy 0.00%; projected lifetime interest savings €1,804,041. These are synthetic metrics, not observed outcomes.

Illustrative UAT: 9/9 checks passed.

## Interpretation and limitations

Capacity and drawn principal are not guarantor funding. Scenario proxy combines performing PD×LGD×EAD with conditional losses on 90+ DPD balances. Cap is based on original enrolled principal; capped scenario losses are not actuarial expected claims. No regulatory NPL classification, IFRS 9 ECL, State aid assessment, realised additionality or actual claims. Housing uses simplified amortisation rather than construction drawdowns.

Run: python generate_examples.py
