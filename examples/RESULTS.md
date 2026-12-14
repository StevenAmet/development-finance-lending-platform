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

### NACE Rev. 2.1 division exposure (selected synthetic divisions)

| Code | Division | EAD | Share | NPL proxy | Base gross loss |
|---|---|---:|---:|---:|---:|
| 46 | Wholesale trade | €3,862,690 | 7.64% | 0.00% | €73,327 |
| 41 | Construction of buildings | €3,463,517 | 6.85% | 0.00% | €56,568 |
| 49 | Land transport | €3,240,796 | 6.41% | 0.68% | €65,694 |
| 42 | Civil engineering | €2,981,154 | 5.90% | 0.60% | €58,901 |
| 81 | Building and landscape services | €2,638,753 | 5.22% | 0.76% | €54,758 |
| 74 | Other professional and technical activities | €2,516,204 | 4.98% | 0.82% | €62,612 |
| 71 | Architecture and engineering | €2,459,902 | 4.86% | 1.77% | €70,470 |
| 70 | Head offices and management consultancy | €2,439,934 | 4.83% | 35.80% | €464,988 |
| 25 | Fabricated metal products | €2,341,618 | 4.63% | 0.91% | €49,312 |
| 62 | Computer programming and consultancy | €2,119,436 | 4.19% | 1.02% | €42,334 |
| 63 | Computing infrastructure and information services | €2,059,495 | 4.07% | 0.00% | €47,465 |
| 10 | Food manufacturing | €1,745,633 | 3.45% | 0.99% | €42,980 |
| 01 | Crop and animal production | €1,602,334 | 3.17% | 1.03% | €35,977 |
| 52 | Warehousing and transport support | €1,547,714 | 3.06% | 2.63% | €41,511 |
| 82 | Office and business support | €1,503,385 | 2.97% | 0.00% | €28,657 |
| 61 | Telecommunications | €1,409,581 | 2.79% | 0.00% | €25,885 |
| 85 | Education | €1,397,688 | 2.76% | 0.00% | €21,712 |
| 43 | Specialised construction | €1,281,244 | 2.53% | 10.55% | €91,701 |
| 28 | Machinery and equipment | €1,275,164 | 2.52% | 39.12% | €277,540 |
| 69 | Legal and accounting | €1,235,638 | 2.44% | 3.05% | €42,163 |
| 78 | Employment activities | €1,174,037 | 2.32% | 0.00% | €19,667 |
| 55 | Accommodation | €1,083,859 | 2.14% | 1.65% | €29,771 |
| 93 | Sports and recreation | €1,079,578 | 2.13% | 8.41% | €66,224 |
| 86 | Human health activities | €862,951 | 1.71% | 5.58% | €36,334 |
| 47 | Retail trade | €829,979 | 1.64% | 2.61% | €28,050 |
| 16 | Wood products | €825,940 | 1.63% | 2.88% | €24,613 |
| 56 | Food and beverage services | €698,319 | 1.38% | 2.08% | €16,798 |
| 68 | Real estate activities | €452,133 | 0.89% | 15.68% | €35,756 |
| 96 | Personal services | €438,414 | 0.87% | 0.00% | €8,682 |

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

### NACE Rev. 2.1 division exposure (selected synthetic divisions)

| Code | Division | EAD | Share | NPL proxy | Base gross loss |
|---|---|---:|---:|---:|---:|
| 71 | Architecture and engineering | €3,104,250 | 7.92% | 2.55% | €89,485 |
| 61 | Telecommunications | €2,744,751 | 7.00% | 0.00% | €40,292 |
| 41 | Construction of buildings | €2,576,549 | 6.57% | 0.63% | €43,928 |
| 42 | Civil engineering | €2,362,805 | 6.03% | 0.00% | €22,416 |
| 28 | Machinery and equipment | €2,094,820 | 5.34% | 0.00% | €34,791 |
| 46 | Wholesale trade | €1,969,008 | 5.02% | 0.00% | €22,564 |
| 62 | Computer programming and consultancy | €1,907,655 | 4.87% | 0.00% | €26,120 |
| 49 | Land transport | €1,853,432 | 4.73% | 0.49% | €30,522 |
| 10 | Food manufacturing | €1,751,461 | 4.47% | 0.00% | €25,071 |
| 81 | Building and landscape services | €1,618,963 | 4.13% | 0.00% | €26,682 |
| 86 | Human health activities | €1,443,816 | 3.68% | 0.00% | €11,882 |
| 69 | Legal and accounting | €1,403,489 | 3.58% | 1.15% | €22,450 |
| 96 | Personal services | €1,369,508 | 3.49% | 0.44% | €18,602 |
| 70 | Head offices and management consultancy | €1,339,784 | 3.42% | 0.00% | €16,778 |
| 43 | Specialised construction | €1,327,600 | 3.39% | 0.00% | €14,586 |
| 56 | Food and beverage services | €994,342 | 2.54% | 0.81% | €16,483 |
| 47 | Retail trade | €923,573 | 2.36% | 7.86% | €47,843 |
| 55 | Accommodation | €911,042 | 2.32% | 1.82% | €17,620 |
| 01 | Crop and animal production | €901,599 | 2.30% | 1.84% | €18,994 |
| 93 | Sports and recreation | €863,390 | 2.20% | 0.95% | €13,397 |
| 52 | Warehousing and transport support | €858,553 | 2.19% | 0.94% | €16,218 |
| 74 | Other professional and technical activities | €848,349 | 2.16% | 1.93% | €16,975 |
| 68 | Real estate activities | €769,002 | 1.96% | 9.39% | €37,643 |
| 78 | Employment activities | €759,962 | 1.94% | 0.00% | €9,813 |
| 63 | Computing infrastructure and information services | €757,642 | 1.93% | 1.03% | €15,550 |
| 25 | Fabricated metal products | €713,650 | 1.82% | 1.00% | €14,482 |
| 85 | Education | €513,702 | 1.31% | 1.88% | €10,370 |
| 82 | Office and business support | €290,726 | 0.74% | 0.00% | €3,428 |
| 16 | Wood products | €223,823 | 0.57% | 7.06% | €8,663 |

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

### NACE Rev. 2.1 division exposure (selected synthetic divisions)

| Code | Division | EAD | Share | NPL proxy | Base gross loss |
|---|---|---:|---:|---:|---:|
| 42 | Civil engineering | €1,998,013 | 7.44% | 0.00% | €56,451 |
| 71 | Architecture and engineering | €1,797,763 | 6.69% | 16.91% | €177,528 |
| 81 | Building and landscape services | €1,690,924 | 6.30% | 0.40% | €54,150 |
| 43 | Specialised construction | €1,565,791 | 5.83% | 12.00% | €156,358 |
| 74 | Other professional and technical activities | €1,347,845 | 5.02% | 1.24% | €52,510 |
| 28 | Machinery and equipment | €1,254,738 | 4.67% | 0.00% | €37,796 |
| 55 | Accommodation | €1,207,965 | 4.50% | 0.49% | €35,127 |
| 10 | Food manufacturing | €1,176,898 | 4.38% | 0.00% | €41,651 |
| 41 | Construction of buildings | €1,162,939 | 4.33% | 0.65% | €41,364 |
| 61 | Telecommunications | €1,139,933 | 4.24% | 0.00% | €26,001 |
| 70 | Head offices and management consultancy | €1,139,565 | 4.24% | 0.00% | €38,822 |
| 93 | Sports and recreation | €1,093,756 | 4.07% | 35.77% | €180,471 |
| 46 | Wholesale trade | €1,083,553 | 4.03% | 0.00% | €30,486 |
| 68 | Real estate activities | €1,067,569 | 3.97% | 0.00% | €40,754 |
| 01 | Crop and animal production | €1,022,656 | 3.81% | 0.00% | €24,140 |
| 62 | Computer programming and consultancy | €1,008,495 | 3.75% | 0.00% | €27,322 |
| 56 | Food and beverage services | €795,061 | 2.96% | 1.16% | €30,437 |
| 86 | Human health activities | €702,082 | 2.61% | 9.85% | €54,681 |
| 96 | Personal services | €685,290 | 2.55% | 0.00% | €21,825 |
| 69 | Legal and accounting | €610,550 | 2.27% | 25.11% | €87,886 |
| 49 | Land transport | €461,888 | 1.72% | 1.99% | €17,153 |
| 78 | Employment activities | €453,355 | 1.69% | 1.80% | €15,419 |
| 25 | Fabricated metal products | €413,780 | 1.54% | 2.02% | €18,163 |
| 52 | Warehousing and transport support | €406,092 | 1.51% | 2.14% | €15,711 |
| 63 | Computing infrastructure and information services | €373,534 | 1.39% | 0.00% | €15,613 |
| 85 | Education | €363,893 | 1.35% | 0.00% | €9,025 |
| 47 | Retail trade | €312,780 | 1.16% | 2.15% | €16,679 |
| 82 | Office and business support | €288,433 | 1.07% | 0.00% | €6,439 |
| 16 | Wood products | €233,554 | 0.87% | 0.00% | €7,334 |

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

### NACE Rev. 2.1 division exposure (selected synthetic divisions)

| Code | Division | EAD | Share | NPL proxy | Base gross loss |
|---|---|---:|---:|---:|---:|
| 68 | Real estate activities | €64,877,781 | 100.00% | 0.00% | €1,486,581 |

30+ DPD arrears 2.60%; 90+ DPD proxy 0.00%; projected lifetime interest savings €1,804,041. These are synthetic metrics, not observed outcomes.

Illustrative UAT: 9/9 checks passed.

## Interpretation and limitations

Capacity and drawn principal are not guarantor funding. Scenario proxy combines performing PD×LGD×EAD with conditional losses on 90+ DPD balances. Cap is based on original enrolled principal; capped scenario losses are not actuarial expected claims. No regulatory NPL classification, IFRS 9 ECL, State aid assessment, realised additionality or actual claims. Housing uses simplified amortisation rather than construction drawdowns.

Run: python generate_examples.py
