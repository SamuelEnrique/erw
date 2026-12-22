"""Chain 970: what EIA's extra California gas is made of, and whether EIA's demand and gas CO2 are an hour late too. No request."""
import pandas as pd, numpy as np, sys
sys.path.insert(0,"warehouse/connectors"); import eia930_region_hourly as R
J=pd.read_pickle("runs/c970/f9.pkl").apply(pd.to_numeric,errors="coerce"); J=J.reindex(pd.date_range(J.index.min(),J.index.max(),freq="h"))
def dem(n):
    p=R.saved_copy(n)[0]; d=pd.read_csv(p,usecols=["Balancing Authority","UTC Time at End of Hour","Demand (MW)"],dtype=str); d=d[d["Balancing Authority"]=="CISO"]
    return pd.Series(pd.to_numeric(d["Demand (MW)"].str.replace(",",""),errors="coerce").values,index=pd.to_datetime(d["UTC Time at End of Hour"],format="%m/%d/%Y %I:%M:%S %p",utc=True)-pd.Timedelta(hours=1))
J["e_dem"]=pd.concat([dem(n) for n in ("EIA930_BALANCE_2023_Jul_Dec.csv","EIA930_BALANCE_2025_Jan_Jun.csv","EIA930_BALANCE_2026_Jan_Jun.csv")])
src=[c for c in J if c.endswith("_mw")]; J["c_dem"]=J[[c for c in src]].sum(axis=1,min_count=8)
for n,(a,b) in {"2023-07 to 11":("2023-07-01","2023-12-01"),"2025H1":("2025-01-01","2025-07-01"),"2026H1":("2026-01-01","2026-07-01")}.items():
    X=J[a:b]; print(n,"EIA demand against CAISO's supply added up, correlation with EIA moved by hours:",{s:float(round(X.e_dem.shift(s).corr(X.c_dem),4)) for s in (-2,-1,0,1)})
X=J["2024-01-01":"2025-12-10"].copy()
for k in ("e_gas","e_other"): X[k]=X[k].shift(-1)
X["charge"]=(-X.batteries_mw).clip(lower=0); X["steady"]=X[["geothermal_mw","biomass_mw","biogas_mw"]].sum(axis=1); X["d"]=X.e_gas-X.natural_gas_mw
for n,(a,b) in {"2024":("2024-01-01","2025-01-01"),"2025":("2025-01-01","2025-12-10")}.items():
    D=X[a:b][["d","charge","steady","solar_mw","small_hydro_mw","batteries_mw"]].dropna()
    print(n,"mean gap",round(D.d.mean()),"| geothermal, biomass, biogas",round(D.steady.mean()),"| charging",round(D.charge.mean()),"| small hydro",round(D.small_hydro_mw.mean()))
    for m,p in {"charge":D.charge,"charge+steady":D.charge+D.steady,"charge+steady+solar gap 7%":D.charge+D.steady+0.07*D.solar_mw.clip(lower=0)}.items():
        r=D.d-p; print("   gap less",m,": mean",round(r.mean()),"mean abs",round(r.abs().mean()),"correlation",round(float(D.d.corr(p)),3))
    q=D[D.charge==0]; print("   hours with no charging:",len(q),"gap",round(q.d.mean()),"steady",round(q.steady.mean()))
