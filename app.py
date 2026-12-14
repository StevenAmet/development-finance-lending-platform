"""Development finance product-design and monitoring workbench."""
from pathlib import Path
from dataclasses import asdict,replace
import io
import numpy as np
import pandas as pd
import streamlit as st
from engine import PRESETS,Product,METRICS,validate,pricing,eligibility,portfolio,stress,lender_summary,overview,kris
from governance import STAGES,uat
from nace import DIVISIONS, catalog, summary as nace_summary
from explanations import HELP, explain
st.set_page_config(page_title='Development Finance & Lending Product Platform',layout='wide')
ROOT=Path(__file__).resolve().parent
st.markdown('<style>'+ (ROOT/'.streamlit'/'report.css').read_text(encoding='utf-8')+'</style>',unsafe_allow_html=True)
st.markdown('''<style>.hero{border:1px solid #263549;border-left:4px solid #4bd8ca;background:#10151e;border-radius:8px}.kicker{color:#4bd8ca;letter-spacing:2px}.stApp [data-testid="stMetric"]{background:#101923;border:1px solid #263549}</style><div class="hero"><div class="kicker">DEVELOPMENT FINANCE / LENDING PRODUCTS / V1.2</div><h1>Development Finance &amp; Lending Product Platform</h1><p>SME finance · Guarantees · Product governance · Steven Amet</p></div>''',unsafe_allow_html=True)
st.caption('Independent educational simulation · entirely fictional schemes, lenders and borrower data · no paid APIs')
st.caption('Learning mode: hover over the ? beside a metric or input, or over a table column heading, for its meaning, calculation and interpretation. On touchscreens, tap the help icon.')
def set_product(name):
    st.session_state['product']=PRESETS[name]
    st.session_state['preset']=name
    st.session_state['show_guide']=False
    st.session_state['settings_version']=st.session_state.get('settings_version',0)+1
    st.session_state['util']=1.
    st.session_state['seed']=42
    st.session_state['governance_version']=st.session_state.get('governance_version',0)+1
def open_guide():st.session_state['show_guide']=True
def close_guide():st.session_state['show_guide']=False
if 'product' not in st.session_state:set_product('Growth')
if st.session_state.get('show_guide'):
    a,b=st.columns(2)
    a.button('Return to platform',on_click=close_guide,use_container_width=True)
    b.button('Run SME Growth example',on_click=set_product,args=('Growth',),use_container_width=True)
    st.markdown('<span class="report-guide-marker" aria-hidden="true"></span>',unsafe_allow_html=True)
    st.markdown((ROOT/'docs'/'HOW_TO_USE.md').read_text(encoding='utf-8'))
    st.stop()
st.button('How to use me',key='open_guide',on_click=open_guide,use_container_width=True)
for col,(key,title) in zip(st.columns(4),[('Growth','01 | SME Growth'),('Green','02 | Green Investment'),('Working capital','03 | Working Capital'),('Housing','04 | Residential Development')]):
    col.button(title,key='preset_'+key,on_click=set_product,args=(key,),use_container_width=True)
p=st.session_state['product']; v=st.session_state['settings_version']
with st.sidebar:
    st.header('Product configuration')
    st.caption('Changes take effect only when Apply product settings is pressed.')
    with st.form('product_form_'+str(v)):
        cap=st.number_input('Lending capacity (€m)',1.,1000.,float(p.capacity/1e6),1.,help=explain("Lending capacity (€m)"))
        lo=st.number_input('Minimum loan (€)',1000.,10000000.,float(p.minimum),1000.,help=explain("Minimum loan (€)"))
        hi=st.number_input('Maximum loan (€)',1000.,50000000.,float(p.maximum),10000.,help=explain("Maximum loan (€)"))
        avg=st.number_input('Target average loan (€)',1000.,50000000.,float(p.avg_loan),10000.,help=explain("Target average loan (€)"))
        term=st.number_input('Maximum term (years)',1,25,int(p.term),help=explain("Maximum term (years)"))
        cr=st.number_input('Commercial rate (%)',0.,30.,float(p.commercial*100),.25,help=explain("Commercial rate (%)"))
        sr=st.number_input('Supported rate (%)',0.,30.,float(p.supported*100),.25,help=explain("Supported rate (%)"))
        cov=st.slider('Proportional guarantee coverage (%)',0,100,int(round(p.coverage*100)),5,help=explain("Proportional guarantee coverage (%)"))
        gc=st.slider('Portfolio cap (% original principal)',0,100,int(round(p.cap*100)),help=explain("Portfolio cap (% original principal)"))
        pd_i=st.number_input('Base PD (%)',0.,100.,float(p.pd*100),.25,help=explain("Base PD (%)"))
        lgd=st.number_input('Base LGD (%)',0.,100.,float(p.lgd*100),1.,help=explain("Base LGD (%)"))
        util=st.slider('Utilisation multiplier (%)',0,125,int(round(st.session_state['util']*100)),5,help=explain("Utilisation multiplier (%)"))
        seed=st.number_input('Simulation seed',0,1000000,int(st.session_state['seed']),help=explain("Simulation seed"))
        apply=st.form_submit_button('Apply product settings',type='primary',use_container_width=True)
    if apply:
        try:
            new=replace(p,capacity=cap*1e6,minimum=lo,maximum=hi,avg_loan=avg,term=term,commercial=cr/100,supported=sr/100,coverage=cov/100,cap=gc/100,pd=pd_i/100,lgd=lgd/100)
            validate(new);st.session_state.update(product=new,util=util/100,seed=seed,settings_version=v+1,governance_version=st.session_state['governance_version']+1);st.rerun()
        except ValueError as e:st.error(str(e))
    st.caption('Fixed non-revolving allocation model. All settings are illustrative, not official product rules.')
@st.cache_data(show_spinner=False,max_entries=12)
def build(settings,seed,util,classification_version='NACE Rev. 2.1 v1'):
    p=Product(**settings);b=portfolio(p,seed,util);s=stress(p,b)
    return b,s,lender_summary(p,b),overview(p,b),kris(p,b,s),uat(p,b)
with st.spinner('Calculating illustrative portfolio and management information...'):
    book,sc,ls,m,ki,tests=build(asdict(p),st.session_state['seed'],st.session_state['util'])
def money(x):return f'€{x:,.0f}' if np.isfinite(x) else 'N/A'
def pct(x):return f'{x:.2%}' if np.isfinite(x) else 'N/A'
def metric(k,val):st.metric(k,val,help=explain(k))
def show(df,money_cols=(),pct_cols=()):
    formats={k:'€{:,.0f}' for k in money_cols if k in df.columns};formats.update({k:'{:.2%}' for k in pct_cols if k in df.columns})
    config={k:st.column_config.Column(help=HELP[k]) for k in df.columns if k in HELP}
    st.dataframe(df.style.format(formats,na_rep='N/A'),column_config=config,hide_index=True,use_container_width=True)
st.subheader(p.name)
st.caption(f'Target: {p.target} · Purpose: {p.purpose} · Seed {st.session_state["seed"]} · Active product settings')
for c,(k,val) in zip(st.columns(4),[('Original lending',money(m['Original lending'])),('Outstanding EAD',money(m['Outstanding EAD'])),('Utilisation',pct(m['Utilisation'])),('Loans',f'{m["Loans"]:,}')]):
    with c:metric(k,val)
tabs=st.tabs(['Product design','Eligibility & pricing','Guarantee & stress','Portfolio monitoring','Governance & UAT','Impact & export'])
amount_default=float(np.clip(250000,p.minimum,p.maximum))
with tabs[0]:
    st.markdown('### Product definition & financial feasibility')
    st.write('Design a lending scheme through the sidebar, then review the active settings. Capacity is lending supported through on-lenders, not necessarily funds advanced by the guarantor.')
    show(pd.DataFrame([('Target borrower',p.target),('Permitted purpose',p.purpose),('Capacity',money(p.capacity)),('Minimum / maximum',money(p.minimum)+' / '+money(p.maximum)),('Maximum term',str(p.term)+' years'),('Commercial / supported rate',pct(p.commercial)+' / '+pct(p.supported)),('Guarantee coverage',pct(p.coverage)),('Portfolio payout cap',pct(p.cap)),('PD / LGD',pct(p.pd)+' / '+pct(p.lgd))],columns=['Requirement','Active specification']))
    st.markdown('### On-lender allocation and utilisation')
    show(ls,['Allocated','Drawn','Available','Outstanding EAD','90+ DPD EAD'],['Utilisation'])
    st.bar_chart(ls.set_index('On-lender')[['Drawn','Available']])
    st.caption('Capacity is non-revolving; repayments do not restore origination capacity. Lender names are fictional.')
with tabs[1]:
    st.markdown('### Illustrative scheme eligibility')
    c1,c2,c3=st.columns(3)
    amount=c1.number_input('Requested loan (€)',1.,float(max(2*p.maximum,1000000.)),float(amount_default),1000.,key=f'amount_{v}',help=explain("Requested loan (€)"))
    years=c2.number_input('Requested term (years)',1,25,int(p.term),key=f'term_{v}',help=explain("Requested term (years)"))
    purpose=c3.selectbox('Purpose',[p.purpose,'Other / not listed'],key=f'purpose_{v}',help=explain("Purpose"))
    c1,c2,c3,c4=st.columns(4)
    irish=c1.checkbox('Irish trading activity',True,key=f'irish_{v}',help=explain("Irish trading activity"))
    sme=c2.checkbox('SME / developer declaration',True,key=f'sme_{v}',help=explain("SME / developer declaration"))
    viable=c3.checkbox('Viability declaration',True,key=f'viable_{v}',help=explain("Viability declaration"))
    green=c4.checkbox('Green evidence available',True,key=f'green_{v}',help=explain("Green evidence available"))
    code_options=list(DIVISIONS)
    applicant_code=st.selectbox('Borrower NACE division (Rev. 2.1)',code_options,index=code_options.index('68' if p.target=='Irish SME developer' else '62'),format_func=lambda x:f'{x} — {DIVISIONS[x][1]}',key=f'nace_{v}',help=explain("Borrower NACE division (Rev. 2.1)"))
    st.caption('Activity classification for reporting only; not an additional scheme exclusion or credit approval rule.')
    elig=eligibility(p,amount,years,irish,sme,purpose,green,viable)
    if elig.Pass.all():st.success('Passes illustrative scheme conditions — NOT a credit approval.')
    else:st.warning('Does not meet all illustrative scheme conditions.')
    show(elig)
    st.markdown('### Borrower benefit & repayment capacity')
    annual=st.number_input('Annual cash available for this debt service (€)',0.,1e9,60000.,1000.,key=f'cash_{v}',help=explain("Annual cash available for this debt service (€)"))
    pr,a,b=pricing(amount,years,p,annual)
    for col,k in zip(st.columns(4),['Commercial monthly repayment','Supported monthly repayment','Monthly saving','Lifetime interest saving']):
        col.metric(k,money(pr[k]),help=explain(k))
    st.metric('Supported DSCR',f'{pr["Supported DSCR"]:.2f}x',help=explain('Supported DSCR'))
    st.caption('Fixed nominal annual rates, equal principal and maturity; excludes fees, other debt, prepayments and default. Pricing can be explored even when eligibility fails.')
    st.line_chart(pd.DataFrame({'Commercial':a.set_index('Month')['Closing balance'],'Supported':b.set_index('Month')['Closing balance']}))
    with st.expander('Full amortisation schedule'):
        show(b,['Payment','Principal','Interest','Closing balance'])
with tabs[2]:
    st.markdown('### Single exposure: expected loss illustration')
    loss=amount*p.pd*p.lgd
    for col,k,val in zip(st.columns(4),['Gross expected loss','Guarantor share before cap','Lender share before cap','Guaranteed principal before cap'],[loss,loss*p.coverage,loss*(1-p.coverage),amount*p.coverage]):
        col.metric(k,money(val),help=explain(k))
    st.caption('Illustrative performing loan, EAD = requested amount, simple PD × LGD × EAD. Actual claim depends on contractual eligibility and aggregate cap.')
    st.markdown('### Portfolio stress scenarios')
    show(sc,['Outstanding EAD','Gross loss proxy','Uncapped guarantee proxy','Guarantee cap','Guarantor loss proxy','Lender retained loss'],['Cap utilisation'])
    st.bar_chart(sc.set_index('Scenario')[['Guarantor loss proxy','Lender retained loss']])
    st.write('Downside: PD × 1.75; LGD +10 percentage points. Severe: PD × 3; LGD +20 points. 90+ DPD exposures receive conditional loss at stressed LGD. All probabilities bounded at 100%.')
    for k in ['Gross loss proxy','Guarantee cap','Guarantor loss proxy','Lender retained loss','Guaranteed principal']:
        with st.expander(k):st.write(explain(k))
with tabs[3]:
    for col,k in zip(st.columns(4),['Arrears ratio','NPL proxy','Guaranteed principal','Remaining lending capacity']):
        col.metric(k,pct(m[k]) if 'ratio' in k or k=='NPL proxy' else money(m[k]),help=explain(k))
    st.markdown('### Risk appetite monitoring')
    show(ki,(),['Observed','Illustrative tolerance'])
    st.caption('Breach is strictly above an illustrative tolerance, not an automatic lending decision. 90+ DPD is a simplified NPL proxy.')
    with st.expander('Risk appetite indicator explanations'):
        for name in ki.Indicator:
            st.markdown(f'**{name}** — {explain(name)}')
    sectors=nace_summary(book,'Section')
    divisions=nace_summary(book,'Division')
    region=book.groupby('Region',as_index=False).EAD.sum()
    st.markdown('### NACE sector and division exposure')
    st.caption('NACE Rev. 2.1: selected two-digit divisions, grouped into lettered sections. Classification and sector allocations are synthetic, not a market distribution.')
    level=st.radio('Classification level',['Section','Division'],horizontal=True,key='nace_level',help=explain("Classification level"))
    groups=sectors if level=='Section' else divisions
    chosen=st.multiselect('Filter NACE sections',sorted(groups['NACE section'].unique()),format_func=lambda x:x+' — '+str(groups.loc[groups['NACE section']==x,'Sector'].iloc[0]),key=f'nace_filter_{v}',help=explain("Filter NACE sections"))
    visible=groups[groups['NACE section'].isin(chosen)] if chosen else groups
    show(visible,['Drawn','EAD','Arrears EAD','NPL EAD','Gross loss proxy'],['Share of EAD','Weighted PD','Weighted LGD','Arrears ratio','NPL proxy'])
    st.caption('Exposure shares use the whole portfolio as denominator even when filtered. Weighted PD/LGD use outstanding principal. Gross loss proxy reconciles to the base scenario before any guarantee; no sector-level cap allocation is implied.')
    if not visible.empty:
        chart=visible.copy()
        chart['Activity']=chart['NACE section']+' — '+chart.Sector if level=='Section' else chart['NACE code']+' — '+chart['NACE division']
        st.bar_chart(chart.set_index('Activity').EAD)
    with st.expander('NACE code reference — selected divisions'):
        show(catalog())
        st.markdown('[Classification methodology](https://eur-lex.europa.eu/eli/reg_del/2023/137/oj)')
    st.markdown('#### Regional exposure');show(region,['EAD'])
    if not region.empty:st.bar_chart(region.set_index('Region').EAD)
    with st.expander('Synthetic loan ledger'):
        filtered=book[book['NACE section'].isin(chosen)] if chosen else book
        show(filtered,['Original principal','EAD','Projected lifetime saving'],['PD','LGD'])
with tabs[4]:
    st.markdown('### Product lifecycle and system acceptance')
    gv=st.session_state['governance_version'];grows=[]
    for i,(stage,deliverable,owner) in enumerate(STAGES):
        a1,a2=st.columns([1,4]);done=a1.checkbox(stage,key=f'gov_{gv}_{i}');a2.write(f'**{owner}:** {deliverable}');grows.append((stage,deliverable,owner,'Marked for review' if done else 'Open'))
    governance=pd.DataFrame(grows,columns=['Stage','Deliverable','Illustrative owner','Planning status'])
    st.caption('Session-only planning checklist. No real governance approval or legal compliance certification is recorded.')
    st.markdown('### Automated user acceptance tests')
    show(tests)
    st.caption('Tests execute against active assumptions and synthetic data; production systems require independent testing and sign-off.')
with tabs[5]:
    st.markdown('### Illustrative borrower impact')
    st.metric('Projected lifetime interest savings',money(m['Projected lifetime borrower savings']),help=explain('Projected lifetime interest savings'))
    st.write('Projected savings assume every simulated loan follows its contractual schedule with no early repayment/default. Loan count is not unique SMEs; additionality, jobs, emissions and housing delivery are not measured.')
    for k,explanation in HELP.items():
        with st.expander(k):st.write(explanation)
    buf=io.BytesIO()
    with pd.ExcelWriter(buf,engine='xlsxwriter',engine_kwargs={'options':{'strings_to_formulas':False,'strings_to_urls':False}}) as w:
        sheets={'Product assumptions':pd.DataFrame([*asdict(p).items(),('Seed',st.session_state['seed']),('Utilisation multiplier',st.session_state['util']),('Disclaimer','Fictional educational simulation, not official scheme or credit approval')],columns=['Input','Value']),
                'Executive MI':pd.DataFrame(m.items(),columns=['Metric','Value']),'Eligibility':elig,'Applicant activity':pd.DataFrame([{'NACE code':applicant_code,'NACE division':DIVISIONS[applicant_code][1],'NACE section':DIVISIONS[applicant_code][0],'Version':'Rev. 2.1'}]),'Pricing':pd.DataFrame(pr.items(),columns=['Metric','Value']),
                'Supported amortisation':b,'Commercial amortisation':a,'On lenders':ls,'Scenarios':sc,'Risk appetite':ki,'Sector exposure':sectors,'NACE divisions':divisions,'NACE reference':catalog(),'Region exposure':region,'Synthetic loans':book,'Governance':governance,'UAT':tests,'Metric guide':pd.DataFrame(HELP.items(),columns=['Metric','Explanation'])}
        for name,df in sheets.items():
            df.to_excel(w,sheet_name=name,index=False);ws=w.sheets[name];ws.freeze_panes(1,0);ws.set_column(0,max(0,len(df.columns)-1),23)
            if name in ('Metric guide','Product assumptions'):ws.set_column(1,1,85,w.book.add_format({'text_wrap':True,'valign':'top'}))
    st.download_button('Download lending product research pack',buf.getvalue(),'lending_product_research.xlsx','application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
