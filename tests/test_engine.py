from dataclasses import replace
import numpy as np
import pandas as pd
from engine import PRESETS,Product,payment,schedule,pricing,portfolio,stress,lender_summary,eligibility,overview
from governance import uat

def test_payment_and_schedule():
    p=Product();a=schedule(250000,.05,7)
    assert abs(a.Principal.sum()-250000)<1e-6 and a.iloc[-1]['Closing balance']==0
    assert abs(payment(12000,0,1)-1000)<1e-9
    assert pricing(250000,7,p)[0]['Lifetime interest saving']>0

def test_all_presets():
    for p in PRESETS.values():
        b=portfolio(p);s=stress(p,b);l=lender_summary(p,b)
        assert not b.empty and b['Original principal'].between(p.minimum-1e-6,p.maximum+1e-6).all()
        assert (b.EAD<=b['Original principal']+1e-6).all()
        assert (l.Drawn<=l.Allocated+1e-5).all() and np.isclose(l.Drawn.sum(),b['Original principal'].sum())
        assert np.allclose(s['Guarantor loss proxy']+s['Lender retained loss'],s['Gross loss proxy'])
        assert (s['Guarantor loss proxy']<=s['Guarantee cap']+1e-5).all()
        assert s['Gross loss proxy'].is_monotonic_increasing
        assert (uat(p,b).Result=='Pass').all()

def test_cap_binding_and_zero():
    p=replace(Product(),cap=.001,coverage=.8)
    b=portfolio(p);s=stress(p,b)
    assert s['Cap binds'].all() and np.allclose(s['Guarantor loss proxy'],s['Guarantee cap'])
    zero=stress(replace(p,coverage=0),b);assert (zero['Guarantor loss proxy']==0).all()
    empty=portfolio(p,utilisation=0);assert empty.empty and overview(p,empty)['Original lending']==0
    assert (stress(p,empty)['Gross loss proxy']==0).all()

def test_seed_and_eligibility():
    p=PRESETS['Green'];pd.testing.assert_frame_equal(portfolio(p),portfolio(p))
    assert eligibility(p,p.minimum,p.term,True,True,p.purpose,True,True).Pass.all()
    assert not eligibility(p,p.minimum,p.term,True,True,p.purpose,False,True).Pass.all()
    assert not eligibility(p,p.maximum+1,p.term,True,True,p.purpose,True,True).Pass.all()

def test_nace_reconciliation():
    from nace import DIVISIONS,summary
    for p in PRESETS.values():
        b=portfolio(p)
        assert b['NACE code'].str.fullmatch(r'\d{2}').all()
        assert all(DIVISIONS[c][0]==s for c,s in zip(b['NACE code'],b['NACE section']))
        for level in ['Section','Division']:
            x=summary(b,level)
            assert np.isclose(x.EAD.sum(),b.EAD.sum())
            assert np.isclose(x['Share of EAD'].sum(),1)
            assert np.isclose(x['Gross loss proxy'].sum(),stress(p,b).iloc[0]['Gross loss proxy'])
    assert set(portfolio(PRESETS['Housing'])['NACE code'])=={'68'}
    assert summary(portfolio(Product(),utilisation=0)).empty
