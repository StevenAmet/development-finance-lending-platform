"""Reproduce the four fictional product examples using the application engine."""
from pathlib import Path
from engine import PRESETS,portfolio,overview,stress,pricing,lender_summary,kris
from governance import uat
from nace import summary as nace_summary
def build():
    lines=['# Worked development finance examples','',
           'Independent fictional simulations, seed 42, baseline lender utilisation. These are illustrative schemes, not official institutional products, real borrower data, credit decisions or forecasts. [Full user guide](../docs/HOW_TO_USE.md).','',
           '## Product comparison','','| Scheme | Capacity | Original lending | Outstanding EAD | Loans | Utilisation | Base loss proxy | Severe loss proxy |','|---|---:|---:|---:|---:|---:|---:|---:|']
    packs=[]
    for key,p in PRESETS.items():
        book=portfolio(p);m=overview(p,book);s=stress(p,book);packs.append((key,p,book,m,s))
        lines.append(f'| {p.name} | €{p.capacity:,.0f} | €{m["Original lending"]:,.0f} | €{m["Outstanding EAD"]:,.0f} | {m["Loans"]} | {m["Utilisation"]:.1%} | €{s.iloc[0]["Gross loss proxy"]:,.0f} | €{s.iloc[-1]["Gross loss proxy"]:,.0f} |')
    for key,p,book,m,s in packs:
        loan=min(max(250000,p.minimum),p.maximum);pr,_,_=pricing(loan,p.term,p,60000)
        lines+=['',f'## {p.name}','',f'Objective: {p.purpose}. Target: {p.target}. Loan size €{p.minimum:,.0f}–€{p.maximum:,.0f}, maximum {p.term} years. Coverage {p.coverage:.0%}; cap {p.cap:.0%} of original lending.','',
                f'Worked borrower: €{loan:,.0f}, {p.term} years. Commercial rate {p.commercial:.2%}, supported rate {p.supported:.2%}. Monthly repayment €{pr["Commercial monthly repayment"]:,.2f} vs €{pr["Supported monthly repayment"]:,.2f}; lifetime interest saving €{pr["Lifetime interest saving"]:,.2f} excluding fees.','',
                '| Scenario | Gross loss proxy | Guarantor | Lender | Cap | Cap binds |','|---|---:|---:|---:|---:|---|']
        for _,r in s.iterrows():lines.append(f'| {r.Scenario} | €{r["Gross loss proxy"]:,.0f} | €{r["Guarantor loss proxy"]:,.0f} | €{r["Lender retained loss"]:,.0f} | €{r["Guarantee cap"]:,.0f} | {r["Cap binds"]} |')
        lines+=['','| On-lender | Allocated | Drawn | Available | Utilisation |','|---|---:|---:|---:|---:|']
        for _,r in lender_summary(p,book).iterrows():lines.append(f'| {r["On-lender"]} | €{r.Allocated:,.0f} | €{r.Drawn:,.0f} | €{r.Available:,.0f} | {r.Utilisation:.1%} |')
        lines+=['','### NACE Rev. 2.1 division exposure (selected synthetic divisions)','','| Code | Division | EAD | Share | NPL proxy | Base gross loss |','|---|---|---:|---:|---:|---:|']
        for _,r in nace_summary(book).iterrows():lines.append(f'| {r["NACE code"]} | {r["NACE division"]} | €{r.EAD:,.0f} | {r["Share of EAD"]:.2%} | {r["NPL proxy"]:.2%} | €{r["Gross loss proxy"]:,.0f} |')
        lines+=['',f'30+ DPD arrears {m["Arrears ratio"]:.2%}; 90+ DPD proxy {m["NPL proxy"]:.2%}; projected lifetime interest savings €{m["Projected lifetime borrower savings"]:,.0f}. These are synthetic metrics, not observed outcomes.','', 'Illustrative UAT: '+str((uat(p,book).Result=='Pass').sum())+'/'+str(len(uat(p,book)))+' checks passed.']
    lines+=['','## Interpretation and limitations','','Capacity and drawn principal are not guarantor funding. Scenario proxy combines performing PD×LGD×EAD with conditional losses on 90+ DPD balances. Cap is based on original enrolled principal; capped scenario losses are not actuarial expected claims. No regulatory NPL classification, IFRS 9 ECL, State aid assessment, realised additionality or actual claims. Housing uses simplified amortisation rather than construction drawdowns.','',
            'Run: python generate_examples.py']
    return '\n'.join(lines)+'\n'
if __name__=='__main__':
    out=Path('examples/RESULTS.md');out.parent.mkdir(exist_ok=True);out.write_text(build(),encoding='utf-8')
