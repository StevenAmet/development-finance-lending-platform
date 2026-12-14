"""Selected NACE Rev. 2.1 two-digit divisions; abbreviated display labels.
Source: Commission Delegated Regulation (EU) 2023/137, Annex.
https://eur-lex.europa.eu/eli/reg_del/2023/137/oj
Synthetic sector assignment is not official borrower classification.
"""
import numpy as np
import pandas as pd
SECTIONS={'A':'Agriculture, forestry & fishing','C':'Manufacturing','F':'Construction','G':'Wholesale & retail','H':'Transport & storage','I':'Accommodation & food','K':'Telecoms, IT & information services','M':'Real estate','N':'Professional, scientific & technical','O':'Administrative & support services','Q':'Education','R':'Health & social work','S':'Arts, sports & recreation','T':'Other services'}
DIVISIONS={
 '01':('A','Crop and animal production'),
 '10':('C','Food manufacturing'),'16':('C','Wood products'),'25':('C','Fabricated metal products'),'28':('C','Machinery and equipment'),
 '41':('F','Construction of buildings'),'42':('F','Civil engineering'),'43':('F','Specialised construction'),
 '46':('G','Wholesale trade'),'47':('G','Retail trade'),
 '49':('H','Land transport'),'52':('H','Warehousing and transport support'),
 '55':('I','Accommodation'),'56':('I','Food and beverage services'),
 '61':('K','Telecommunications'),'62':('K','Computer programming and consultancy'),'63':('K','Computing infrastructure and information services'),
 '68':('M','Real estate activities'),
 '69':('N','Legal and accounting'),'70':('N','Head offices and management consultancy'),'71':('N','Architecture and engineering'),'74':('N','Other professional and technical activities'),
 '78':('O','Employment activities'),'81':('O','Building and landscape services'),'82':('O','Office and business support'),
 '85':('Q','Education'),'86':('R','Human health activities'),'93':('S','Sports and recreation'),'96':('T','Personal services')}
def catalog():
    return pd.DataFrame([(code,s,SECTIONS[s],name) for code,(s,name) in DIVISIONS.items()],columns=['NACE code','NACE section','Sector','NACE division'])
def summary(book,level='Division'):
    keys=['NACE section','Sector'] if level=='Section' else ['NACE section','Sector','NACE code','NACE division']
    b=book.copy()
    b['PD weighted']=b.EAD*b.PD
    b['LGD weighted']=b.EAD*b.LGD
    b['Arrears EAD']=b.EAD.where(b['Days past due']>=30,0.)
    b['NPL EAD']=b.EAD.where(b['Days past due']>=90,0.)
    b['Gross loss proxy']=b.EAD*b.LGD*b.PD.where(b['Days past due']<90,1.)
    out=b.groupby(keys,as_index=False).agg(Loans=('Loan ID','count'),Drawn=('Original principal','sum'),EAD=('EAD','sum'),**{'PD weighted':('PD weighted','sum'),'LGD weighted':('LGD weighted','sum'),'Arrears EAD':('Arrears EAD','sum'),'NPL EAD':('NPL EAD','sum'),'Gross loss proxy':('Gross loss proxy','sum')})
    denom=out.EAD.replace(0,np.nan);total=float(book.EAD.sum())
    out['Share of EAD']=out.EAD/total if total else np.nan
    for new,col in [('Weighted PD','PD weighted'),('Weighted LGD','LGD weighted'),('Arrears ratio','Arrears EAD'),('NPL proxy','NPL EAD')]:out[new]=out[col]/denom
    return out.drop(columns=['PD weighted','LGD weighted']).sort_values('EAD',ascending=False).reset_index(drop=True)
