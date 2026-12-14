"""Product lifecycle and illustrative system UAT; no assertion of real approvals."""
import pandas as pd
from engine import eligibility,pricing,portfolio,stress,lender_summary,validate

STAGES=[
 ('Market assessment','Identify financing gaps, borrower segment and evidence of unmet need','Product / economics'),
 ('Product design','Define loan amount, term, pricing, eligible purposes and guarantee mechanism','Product / risk'),
 ('Financial feasibility','Review scenario losses, funding allocation, borrower benefit and guarantee capacity','Finance / risk'),
 ('Governance approval','Document legal, State aid, compliance, data protection, credit and operational review','Governance / legal'),
 ('Implementation & UAT','Map requirements to system validations, reporting, data controls and acceptance tests','Product / technology'),
 ('Launch readiness','Confirm agreements, lender training, operational processes and reporting','Operations / lenders'),
 ('Post-launch review','Monitor utilisation, credit performance, claims, borrower benefits and additionality','Product / portfolio')]
def uat(p,book):
    s=stress(p,book); ls=lender_summary(p,book)
    checks=[
      ('UAT-01','Minimum boundary accepted',bool(eligibility(p,p.minimum,1,True,True,p.purpose,True,True).Pass.all())),
      ('UAT-02','Below minimum rejected',not bool(eligibility(p,p.minimum-1,1,True,True,p.purpose,True,True).Pass.all())),
      ('UAT-03','Maximum boundary accepted',bool(eligibility(p,p.maximum,p.term,True,True,p.purpose,True,True).Pass.all())),
      ('UAT-04','Excess term rejected',not bool(eligibility(p,p.minimum,p.term+1,True,True,p.purpose,True,True).Pass.all())),
      ('UAT-05','Purpose mismatch rejected',not bool(eligibility(p,p.minimum,1,True,True,'Other',True,True).Pass.all())),
      ('UAT-06','Lender allocations not exceeded',bool((ls.Drawn<=ls.Allocated+1e-5).all())),
      ('UAT-07','Guarantee never exceeds cap',bool((s['Guarantor loss proxy']<=s['Guarantee cap']+1e-5).all())),
      ('UAT-08','Loss allocation reconciles',bool(((s['Guarantor loss proxy']+s['Lender retained loss']-s['Gross loss proxy']).abs()<1e-5).all())),
      ('UAT-09','Amortisation closes at zero',abs(pricing(p.minimum,p.term,p)[2].iloc[-1]['Closing balance'])<.01)]
    if p.green: checks.append(('UAT-10','Green evidence required',not bool(eligibility(p,p.minimum,1,True,True,p.purpose,False,True).Pass.all())))
    return pd.DataFrame([(i,t,'Pass' if ok else 'Fail') for i,t,ok in checks],columns=['Test ID','Acceptance criterion','Result'])
