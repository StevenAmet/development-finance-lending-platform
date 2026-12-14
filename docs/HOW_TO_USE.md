# How to use me — Development Finance & Lending Product Platform

This is an independent, fictional product-development simulation for a development finance institution working with on-lenders. It is inspired by the general concept of supported lending and guarantee schemes, **not an official institutional product, policy, credit decision system or production model**. All loans, lender names, tolerances and scheme parameters are synthetic. No external API or personal borrower information is required.

## Learning mode — contextual help

Hover over the question mark beside each key metric or input (tap on touchscreens), or hover over a table column heading. Tooltips explain what a figure means, its calculation, illustrative examples and limitations where relevant. For example, outstanding EAD explains exposure at default, gross loss proxy explains the distinction between performing and 90+ DPD exposures, and guarantee cap explains the aggregate ceiling. The risk appetite table also has a dedicated indicator explanation panel. The full glossary is included in the Excel pack under Metric guide.

## 1. Start with a worked example

Choose **SME Growth** at the top. The sidebar loads a €100m non-revolving scheme, €25k–€1m loans, maximum seven-year term, 7% commercial and 5% supported nominal annual rates, 80% proportional loss coverage and a 15% portfolio payout cap. The average loan target is €100k; the base 12-month PD is 4% and LGD 45%. Click **Apply product settings** after editing. The application builds a reproducible synthetic portfolio using seed 42. The displayed loan count is derived from lender utilisation and average loan size, not guaranteed to be 1,000.

| Example | Product objective | Research focus |
|---|---|---|
| SME Growth | Expansion and investment | Access to finance, lender funding allocation, risk-sharing |
| Green Investment | Energy efficiency / renewables | Eligibility evidence, longer terms and borrower savings |
| Working Capital | Liquidity | Shorter term, higher repayment burden and credit deterioration |
| Residential Development | Housing supply | Higher loan sizes, construction concentration and financing risks |

The housing example is a simplified fully drawn amortising loan, **not** a construction drawdown/interest-roll-up, LTC/LTV or development feasibility model. A real development scheme requires staged funding, sales, cost-to-complete and exit risk analysis.

## 2. Product design — define the requirements

The sidebar defines capacity, loan limits, maturity, rates, risk parameters and guarantee terms. Capacity is the maximum total original lending supported, not a balance-sheet funding commitment. Guaranteed lending and funding are different concepts: a guarantee does not itself advance principal. In the example, four fictional on-lenders receive 35%, 30%, 20% and 15% of lending capacity. Their initial utilisation assumptions are 80%, 60%, 45% and 80% respectively. The utilisation multiplier changes simulated deployment, without exceeding each allocation. Loans are constrained to minimum and maximum size.

Before a real launch, verify demand, eligible borrower definitions, legal terms, State aid requirements, funding sources, lender agreements and risk appetite. These are not evaluated by the simulator.

## 3. Eligibility — scheme rules, not credit approval

Enter an amount, term, permitted purpose and declarations for Irish trading, SME/developer status, viability and green evidence where required. The table explains each pass/fail condition. For the growth example, €250,000 over seven years for business expansion passes the illustrative financial and purpose limits when all relevant declarations are true. €1.2m fails the amount condition.

A scheme eligibility pass does not imply a borrower has sufficient repayment capacity, collateral, AML/KYC checks or lender approval. Official SME definitions can involve group ownership and linked enterprises; this model uses self-declarations only. A participating lender would make an independent credit decision.

## 4. Pricing and borrower benefit — what the numbers mean

For a €250,000 seven-year loan, compare 7% commercial and 5% supported fixed nominal annual rates. The model calculates monthly annuity repayments, total interest and savings with an identical principal and term, excluding fees. The amortisation table separates principal and interest and reaches zero at maturity.

The monthly payment formula is P × r / (1 − (1+r)^−n), where r is annual nominal rate / 12 and n is months. At zero interest, repayment is P/n. DSCR is annual available cash for debt service divided by twelve monthly payments. A DSCR of 1.25 means €1.25 available for every €1 of modelled debt service; 0.9 means a shortfall. No other borrower debt is included. Supported pricing is an assumption, not calculated from guarantee coverage, lender cost of funds or actual APR.

## 5. Guarantee modelling — risk sharing and cap

For a single €250,000 exposure with PD 4% and LGD 45%, simple expected loss is €4,500. An 80% proportional guarantee would allocate €3,600 to a guarantor and €900 to the lender before any portfolio cap, eligibility exclusions, fees or settlement delays. The guarantee covers losses, not a promise to pay 80% of original principal.

Portfolio convention: cap = 15% × original enrolled principal. If original lending is €67m, the aggregate payout ceiling is €10.05m. In each scenario, gross loss proxy = performing EAD × stressed PD × stressed LGD plus 90+ DPD EAD × stressed LGD (conditional loss proxy). Guarantor loss proxy = min(coverage × gross loss proxy, cap); lender retained loss = gross loss proxy − guarantor proxy. It reconciles exactly.

This is a capped scenario-level loss illustration, not an actuarial expected capped guarantee claim, IFRS 9 ECL, accounting provision or regulatory capital relief model. A proper model would use claim timing, correlated defaults, recoveries, fee streams, waterfall, coverage exclusions and the actual legal cap definition. No paid claims are simulated.

## 6. Portfolio monitoring — lending partner and sector MI

Original lending shows cumulative advanced principal; outstanding EAD reflects scheduled principal amortisation (not actual collections). 30+ days past due and 90+ days past due balances are randomly generated fictional statuses; NPL is only a 90+ DPD proxy, not a regulatory definition. Loan IDs are fictional. NACE Rev. 2.1 is the statistical classification of economic activities. The platform assigns a selected set of two-digit divisions (e.g. 10 food manufacturing, 41 construction of buildings, 47 retail trade, 62 computer programming and consultancy, 68 real estate) and groups them into lettered sections. Housing assumes own-account development for sale or rental (68, section M), rather than building contracting (41, section F). The selection is not the complete classification; borrowers and sector allocations are fictional. Use the Section / Division switch and section filter to examine loan count, drawn principal, EAD, whole-portfolio exposure share, exposure-weighted PD/LGD, arrears, NPL proxy and base gross loss proxy. A sector's 20% share means €20 out of every €100 of total outstanding EAD. If a sector has €5m EAD and €250k 90+ DPD EAD, its NPL proxy is 5%. The portfolio cap is not allocated to individual sectors. The applicant NACE field records activity for reporting, not eligibility. See the [classification source](https://eur-lex.europa.eu/eli/reg_del/2023/137/oj). Sector and region breakdowns show exposure concentration. Weighted PD/LGD assumptions are not estimated from observed defaults.

Risk appetite indicators compare synthetic observed values against illustrative tolerances: arrears 10%, NPL proxy 5%, largest section 30% and largest division 20% (both 100% for targeted housing), DSCR below 1.2 on 25% of exposure and base cap utilisation 75%. These are example limits, not approved policies. A breach prompts investigation; it is not an automatic instruction to stop lending.

## 7. Stress testing

The base uses loan-level PD and LGD. Downside multiplies performing PD by 1.75 and adds 10 percentage points to LGD. Severe multiplies PD by 3 and adds 20 points to LGD. Both are bounded to 100%; 90+ DPD exposures use conditional LGD. Compare the gross loss, guarantee allocation, lender loss and cap usage. A binding cap means the lender retains losses above the capped payout. The scenario assumptions are illustrative, not forecasts or calibrated macroeconomic scenarios.

## 8. Product governance, implementation and UAT

The lifecycle checklist covers market assessment, product design, financial feasibility, governance approval, implementation, launch and monitoring. Marking a stage is a session-only planning aid, not actual approval. The UAT table executes software checks for loan boundaries, permitted purpose, term, guarantee cap, reconciliation and amortisation. It is not production certification. A product manager would also document requirements, acceptance criteria, risk/control owners, data lineage, legal review and operational readiness.

## 9. Economic impact and export

Projected lifetime borrower interest savings across the synthetic loan book are an output measure assuming supported rates and no early repayment/default. They are not actual realised savings. Number of loans is not necessarily number of unique SMEs. Additionality, jobs supported, emissions savings and housing completions require a counterfactual or verified borrower information; none is invented.

Download the Excel pack with product assumptions, loan pricing, scheme eligibility, portfolio ledger, lender/sector breakdowns, stress scenarios, KRI limits, lifecycle checklist and UAT. This is a reproducible product concept and management-information pack, not a credit application or production dataset.

## 10. Reproduce the examples

The GitHub repository contains an automatically calculated report for all four schemes. The same Python engine is used by the dashboard and report generator. Changing inputs changes results; fixed seed 42 makes a repeated configuration reproducible. All values are illustrative euros. No financial or investment advice.
