"""Independent illustrative development-finance models. EUR, annual rates in decimals."""
from dataclasses import dataclass,asdict
import math
import numpy as np
import pandas as pd
from nace import DIVISIONS,SECTIONS

@dataclass(frozen=True)
class Product:
    name:str='SME Growth Loan Scheme'
    capacity:float=100e6
    minimum:float=25000
    maximum:float=1000000
    term:int=7
    commercial:float=.07
    supported:float=.05
    coverage:float=.80
    cap:float=.15
    avg_loan:float=100000
    pd:float=.04
    lgd:float=.45
    purpose:str='Business expansion'
    target:str='Irish SME'
    green:bool=False

PRESETS={
 'Growth':Product(),
 'Green':Product(name='Green Investment Loan Scheme',capacity=75e6,minimum=10000,maximum=1000000,term=10,commercial=.065,supported=.045,coverage=.80,cap=.15,avg_loan=100000,pd=.035,lgd=.40,purpose='Energy efficiency / renewable energy',green=True),
 'Working capital':Product(name='SME Working Capital Scheme',capacity=50e6,minimum=10000,maximum=500000,term=3,commercial=.075,supported=.055,coverage=.70,cap=.12,avg_loan=65000,pd=.06,lgd=.50,purpose='Working capital'),
 'Housing':Product(name='Residential Development Finance',capacity=120e6,minimum=250000,maximum=5000000,term=3,commercial=.085,supported=.065,coverage=.50,cap=.15,avg_loan=1500000,pd=.05,lgd=.45,purpose='Residential development',target='Irish SME developer')
}
ALLOCATIONS={'On-lender A':.35,'On-lender B':.30,'On-lender C':.20,'On-lender D':.15}
UTILISATION={'On-lender A':.80,'On-lender B':.60,'On-lender C':.45,'On-lender D':.80}
SECTORS=SECTIONS
SCENARIOS={'Base':(1.,0.),'Downside':(1.75,.10),'Severe':(3.,.20)}
METRICS={
 'Original lending':'Total original principal advanced by participating lenders. It is not current exposure or necessarily the guarantor’s funding requirement.',
 'Outstanding EAD':'Remaining modelled principal at the reporting date; no undrawn commitments or accrued interest included.',
 'Utilisation':'Original principal drawn divided by allocated lending capacity. Repayments do not replenish this illustrative non-revolving scheme.',
 'Arrears ratio':'Outstanding balance of loans 30+ days past due / total outstanding balance. Includes 90+ days past due.',
 'NPL proxy':'Outstanding balance of loans 90+ days past due / total outstanding. Not a regulatory NPE classification.',
 'PD':'Illustrative 12-month probability of default on performing exposure. Default-proxy balances use a conditional loss estimate instead.',
 'LGD':'Loss given default after modelled recoveries as a fraction of exposure. No separate recoveries are subtracted again.',
 'Gross loss proxy':'Performing EAD × scenario PD × scenario LGD, plus 90+ DPD stock × scenario LGD. A simplified mix of forward and existing default exposure, not IFRS 9 ECL.',
 'Guarantee cap':'Aggregate payout ceiling: selected cap percentage × original enrolled principal. A scheme-specific convention assumed for this simulation.',
 'Guarantor loss proxy':'Lesser of coverage × gross loss proxy and aggregate cap. Capping an expected-loss proxy does not produce the actuarial expected capped claim.',
 'Lender retained loss':'Gross loss proxy minus allocated guarantee payout proxy; no guarantee fee or capital relief included.',
 'Guaranteed principal':'Coverage × outstanding principal, before portfolio cap; not an actual claim or commitment to pay this entire amount.',
 'DSCR':'Annual cash available for debt service divided by annual contractual repayments. Above 1 means modelled cash covers repayments; not an approval.',
 'Borrower savings':'Difference in total interest for equal principal and term at two fixed nominal rates, excluding fees and early repayments.',
 'Additionality':'Incremental finance or investment attributable to the scheme relative to a counterfactual. This platform reports illustrative outputs, not proven causal impact.'
}
def validate(p):
    if not (p.capacity>0 and 0<p.minimum<=p.avg_loan<=p.maximum<=p.capacity and 1<=p.term<=25):
        raise ValueError('Require positive capacity, minimum ≤ average ≤ maximum ≤ capacity, and term 1–25 years.')
    if not all(math.isfinite(x) and 0<=x<=1 for x in (p.commercial,p.supported,p.coverage,p.cap,p.pd,p.lgd)):
        raise ValueError('Rates, coverage and loss parameters must be between 0 and 100%.')
    if p.capacity/p.avg_loan>5000: raise ValueError('Limit simulated portfolio to approximately 5,000 loans by increasing average loan size.')
    return p

def payment(principal,rate,years):
    if principal<=0 or rate<0 or years<=0:raise ValueError('Positive loan and term, non-negative rate required.')
    n=int(years*12); r=rate/12
    return principal/n if r==0 else principal*r/(-math.expm1(-n*math.log1p(r)))

def schedule(principal,rate,years):
    pay=payment(principal,rate,years); balance=float(principal); rows=[]
    for m in range(1,int(years*12)+1):
        interest=balance*rate/12; principal_paid=min(balance,pay-interest)
        if m==int(years*12):principal_paid=balance
        balance=max(0.,balance-principal_paid)
        rows.append((m,principal_paid+interest,principal_paid,interest,balance))
    return pd.DataFrame(rows,columns=['Month','Payment','Principal','Interest','Closing balance'])

def pricing(principal,years,p,annual_cash=0.):
    a=schedule(principal,p.commercial,years); b=schedule(principal,p.supported,years)
    ap=payment(principal,p.commercial,years); bp=payment(principal,p.supported,years)
    return {'Commercial monthly repayment':ap,'Supported monthly repayment':bp,
            'Monthly saving':ap-bp,'Lifetime interest saving':float(a.Interest.sum()-b.Interest.sum()),
            'Commercial interest':float(a.Interest.sum()),'Supported interest':float(b.Interest.sum()),
            'Supported DSCR':annual_cash/(12*bp)},a,b

def eligibility(p,amount,term,irish,sme,purpose,green_evidence,viable):
    """Illustrative scheme conditions only. Viability is a self-declared preliminary flag."""
    rows=[('Irish trading activity',bool(irish),'Applicant has Irish trading activity.'),
          ('Target borrower',bool(sme),'Self-declared SME/developer classification; official SME/group rules not tested.'),
          ('Loan amount',p.minimum<=amount<=p.maximum,f'€{p.minimum:,.0f}–€{p.maximum:,.0f} inclusive.'),
          ('Term',1<=term<=p.term,f'1–{p.term} years inclusive.'),
          ('Permitted purpose',purpose==p.purpose,p.purpose),
          ('Green project evidence',(not p.green) or bool(green_evidence),'Illustrative green investment evidence required only for green preset.'),
          ('Viability declaration',bool(viable),'Self-declared ongoing viability; not a credit assessment.')]
    return pd.DataFrame(rows,columns=['Condition','Pass','Explanation'])

def allocate_amounts(total,lo,hi,avg,rng):
    # Find feasible loan count, then sample bounded loans whose total matches target.
    if total<lo:return []
    n_min=math.ceil(total/hi-1e-10); n_max=math.floor(total/lo+1e-10)
    if n_min>n_max:return []
    n=max(n_min,min(n_max,round(total/avg)))
    if n>5000:raise ValueError('Too many loans for simulation.')
    remaining=total; out=[]
    for k in range(n,0,-1):
        lower=max(lo,remaining-(k-1)*hi); upper=min(hi,remaining-(k-1)*lo)
        v=remaining if k==1 else rng.uniform(lower,max(lower,upper))
        out.append(v);remaining-=v
    return out

def portfolio(p,seed=42,utilisation=1.):
    validate(p)
    if not 0<=utilisation<=1.25:raise ValueError('Utilisation multiplier must be 0–1.25.')
    rng=np.random.default_rng(seed); sector_rng=np.random.default_rng(seed+1000001); rows=[]; n=0
    for lender,share in ALLOCATIONS.items():
        limit=p.capacity*share; target=limit*min(1.,UTILISATION[lender]*utilisation)
        amounts=allocate_amounts(target,p.minimum,p.maximum,p.avg_loan,rng)
        for amount in amounts:
            n+=1; years=int(rng.integers(max(1,p.term-2),p.term+1)); age=int(rng.integers(0,max(1,years*12//2)))
            # Consume the original broad-sector draw to preserve existing financial simulations.
            old_sector='F' if p.target=='Irish SME developer' else rng.choice(['C','F','G','I','J','M','N'],p=[.15,.15,.25,.10,.10,.15,.10])
            # Independent classification RNG keeps pricing/exposure/risk draws stable.
            if p.target=='Irish SME developer':
                code='68'  # Own-account development for sale/rental, Rev. 2.1; not a building contractor.
            else:
                code=str(sector_rng.choice(list(DIVISIONS)))
            sector,division=DIVISIONS[code]
            risk=float(rng.choice([.65,1.,1.5],p=[.3,.5,.2])); pd_i=min(1.,p.pd*risk); lgd_i=min(1.,max(0.,p.lgd+rng.uniform(-.10,.10)))
            # DPD is a fictional reporting status, independent of actual payment history.
            dpd=int(rng.choice([0,15,45,95,120],p=[.86,.06,.04,.025,.015]))
            sched=schedule(amount,p.supported,years); ead=amount if age==0 else float(sched.iloc[age-1]['Closing balance'])
            annual=12*payment(amount,p.supported,years); cash=annual*float(rng.uniform(.85,2.4))
            savings=pricing(amount,years,p,cash)[0]['Lifetime interest saving']
            rows.append((f'SIM-{n:05d}',lender,str(sector),SECTORS[str(sector)],code,division,str(rng.choice(['Dublin','Leinster ex Dublin','Munster','Connacht','Ulster (ROI)'])),amount,ead,years,age,pd_i,lgd_i,dpd,cash/annual,savings))
    return pd.DataFrame(rows,columns=['Loan ID','On-lender','NACE section','Sector','NACE code','NACE division','Region','Original principal','EAD','Term years','Age months','PD','LGD','Days past due','DSCR','Projected lifetime saving']).astype({k:float for k in ['Original principal','EAD','PD','LGD','DSCR','Projected lifetime saving']})

def stress(p,book):
    rows=[]; original=float(book['Original principal'].sum()); ead=float(book.EAD.sum()); cap=original*p.cap
    for name,(mult,add) in SCENARIOS.items():
        pd_st=(book.PD*mult).clip(0,1).where(book['Days past due']<90,1.)
        lgd=(book.LGD+add).clip(0,1)
        gross=float((book.EAD*pd_st*lgd).sum()); uncapped=gross*p.coverage; claim=min(cap,uncapped)
        rows.append({'Scenario':name,'Outstanding EAD':ead,'Gross loss proxy':gross,'Uncapped guarantee proxy':uncapped,
                     'Guarantee cap':cap,'Guarantor loss proxy':claim,'Lender retained loss':gross-claim,
                     'Cap utilisation':claim/cap if cap>0 else np.nan,'Cap binds':uncapped>cap+1e-8})
    return pd.DataFrame(rows)

def lender_summary(p,book):
    out=[]
    for name,w in ALLOCATIONS.items():
        b=book[book['On-lender']==name]; orig=float(b['Original principal'].sum()); limit=p.capacity*w; ead=float(b.EAD.sum())
        out.append({'On-lender':name,'Allocated':limit,'Drawn':orig,'Available':limit-orig,'Utilisation':orig/limit,
                    'Outstanding EAD':ead,'Borrowers (loans)':len(b),'90+ DPD EAD':float(b.loc[b['Days past due']>=90,'EAD'].sum())})
    return pd.DataFrame(out)

def overview(p,book):
    ead=float(book.EAD.sum()); original=float(book['Original principal'].sum())
    return {'Original lending':original,'Outstanding EAD':ead,'Utilisation':original/p.capacity,'Loans':len(book),
            'Remaining lending capacity':p.capacity-original,'Guaranteed principal':ead*p.coverage,
            'Guarantee cap':original*p.cap,'Arrears ratio':float(book.loc[book['Days past due']>=30,'EAD'].sum())/ead if ead else np.nan,
            'NPL proxy':float(book.loc[book['Days past due']>=90,'EAD'].sum())/ead if ead else np.nan,
            'Projected lifetime borrower savings':float(book['Projected lifetime saving'].sum())}
def kris(p,book,scenarios):
    m=overview(p,book); ead=m['Outstanding EAD']
    top=float(book.groupby('Sector').EAD.sum().max())/ead if ead else np.nan
    division=float(book.groupby('NACE code').EAD.sum().max())/ead if ead else np.nan
    dscr=float(book.loc[book.DSCR<1.2,'EAD'].sum())/ead if ead else np.nan
    rows=[('Arrears 30+ DPD',m['Arrears ratio'],.10),('NPL proxy 90+ DPD',m['NPL proxy'],.05),
          ('Largest sector EAD',top,1. if p.target=='Irish SME developer' else .30),
          ('Largest NACE division EAD',division,1. if p.target=='Irish SME developer' else .20),
          ('DSCR below 1.2',dscr,.25),('Base guarantee cap utilisation',scenarios.iloc[0]['Cap utilisation'],.75)]
    return pd.DataFrame([{'Indicator':k,'Observed':v,'Illustrative tolerance':lim,'Status':'N/A' if not np.isfinite(v) else 'Breach' if v>lim else 'Within'} for k,v,lim in rows])
