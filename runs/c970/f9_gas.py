"""Chain 970: EIA's hourly gas generation for California (the saved six-month files) beside CAISO's own, and what the difference moves with. No request."""
import sys, re, numpy as np, pandas as pd
sys.path.insert(0,"warehouse/connectors"); import eia930_region_hourly as R
def ciso(n):
    p=R.saved_copy(n)[0]; c=list(pd.read_csv(p,nrows=0).columns)
    use=[x for x in c if x.startswith("Net Generation (MW)") and "Imputed" not in x and "Adjusted" not in x]
    d=pd.read_csv(p,usecols=["Balancing Authority","UTC Time at End of Hour"]+use,dtype=str); d=d[d["Balancing Authority"]=="CISO"].copy()
    d["ts"]=pd.to_datetime(d["UTC Time at End of Hour"],format="%m/%d/%Y %I:%M:%S %p",utc=True)-pd.Timedelta(hours=1)
    o=pd.DataFrame({"ts":d.ts}); f=lambda k:sum(pd.to_numeric(d[x].str.replace(",",""),errors="coerce").fillna(0) for x in use if k in x)
    for k,v in dict(e_gas="Natural Gas",e_solar="Solar",e_other="from Other Fuel",e_batt="Battery Storage",e_hydro="Hydropower",e_wind="Wind").items():
        if k=="e_batt": o[k]=sum((pd.to_numeric(d[x].str.replace(",",""),errors="coerce").fillna(0) for x in use if x.endswith("from Battery Storage")),0)
        else: o[k]=f(v)
    return o.set_index("ts")
E=pd.concat([ciso(n) for n in sys.argv[1:]]); E=E[~E.index.duplicated()]
def sk(p): return next(i for i,l in enumerate(open(p,encoding="utf-8")) if not l.startswith("#"))
C=[]
for t in ("caiso_fuel_supply","caiso_fuel_supply_history"):
    p=f"warehouse/output/{t}.csv"
    for ch in pd.read_csv(p,skiprows=sk(p),usecols=["entity","variable","ts_utc","value"],chunksize=1000000):
        C.append(ch[(ch.entity=="caiso:ISO")&(ch.ts_utc>=str(E.index.min())[:10])&(ch.ts_utc<=str(E.index.max())[:10])])
C=pd.concat(C); C["ts"]=pd.to_datetime(C.ts_utc,utc=True).dt.floor("h"); C=C.pivot_table(index="ts",columns="variable",values="value",aggfunc="mean"); print(list(C.columns))
J=E.join(C,how="inner"); J["d_gas"]=J.e_gas-J.natural_gas_mw; J["d_solar"]=J.e_solar-J.solar_mw; J["m"]=J.index.strftime("%Y-%m")
J.to_pickle("runs/c970/f9.pkl")
b=next((c for c in J if "batter" in c),None); im=next((c for c in J if "import" in c),None)
g=J.groupby("m").apply(lambda x: pd.Series(dict(hours=len(x),e_gas=x.e_gas.mean(),c_gas=x.natural_gas_mw.mean(),d_gas=x.d_gas.mean(),d_solar=x.d_solar.mean(),e_other=x.e_other.mean(),
  corr_batt=x.d_gas.corr(x[b]) if b else np.nan, corr_solar=x.d_gas.corr(x.solar_mw), corr_imp=x.d_gas.corr(x[im]) if im else np.nan)),include_groups=False)
print(g.round(2).to_string())
