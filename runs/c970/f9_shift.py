"""Chain 970: is EIA's California series an hour off CAISO's, and what is left of the gas gap once it is moved. Reads f9.pkl; no request."""
import pandas as pd, numpy as np
J=pd.read_pickle("runs/c970/f9.pkl").apply(pd.to_numeric,errors="coerce")
full=J.reindex(pd.date_range(J.index.min(),J.index.max(),freq="h"))
spans={"before (2023-07 to 11)":("2023-07-01","2023-12-01"),"between 2024":("2024-01-01","2025-01-01"),"between 2025":("2025-01-01","2025-12-10"),"after (2026H1)":("2026-01-01","2026-07-01")}
for n,(a,b) in spans.items():
    X=full[a:b]; print(n)
    for e,c in (("e_solar","solar_mw"),("e_gas","natural_gas_mw"),("e_wind","wind_mw"),("e_hydro","large_hydro_mw")):
        print("  ",e,{s:round(X[e].shift(s).corr(X[c]),4) for s in (-2,-1,0,1,2)}, "mean gap at 0:",round((X[e]-X[c]).mean()),"at -1:",round((X[e].shift(-1)-X[c]).mean()),"mean abs gap 0/-1:",round((X[e]-X[c]).abs().mean()),round((X[e].shift(-1)-X[c]).abs().mean()))
X=full["2025-01-01":"2025-12-10"].copy()
for k in ("e_gas","e_solar","e_other","e_batt","e_wind","e_hydro"): X[k]=X[k].shift(-1)
X["d"]=X.e_gas-X.natural_gas_mw; X["charge"]=(-X.batteries_mw).clip(lower=0); X["dis"]=X.batteries_mw.clip(lower=0); X["export"]=(-X.imports_mw).clip(lower=0)
def fit(y,cols):
    D=X[[y]+cols].dropna(); A=np.column_stack([D[c] for c in cols]+[np.ones(len(D))]); b,*_=np.linalg.lstsq(A,D[y],rcond=None); r=D[y]-A@b
    print(y,"~",dict(zip(cols+["const"],[float(round(v,3)) for v in b])),"R2",round(1-r.var()/D[y].var(),3),"mean abs left",round(r.abs().mean()))
print("2025, EIA moved one hour earlier")
fit("d",["charge"]); fit("d",["solar_mw"]); fit("d",["charge","solar_mw"]); fit("d",["charge","dis","solar_mw","imports_mw","export"])
fit("e_other",["batteries_mw"]); fit("e_other",["batteries_mw","geothermal_mw"])
print(X.groupby(X.index.hour)[["d","charge","dis","solar_mw","e_solar","e_other","imports_mw","geothermal_mw"]].mean().round(0).to_string())
d=(J.e_gas-J.natural_gas_mw)
print("daily gap, start:",{str(k)[:10]:v for k,v in d["2023-11-25":"2023-12-18"].resample("D").mean().round(0).items()})
print("hourly gap, 16 Dec 2025 from 00 UTC:",d["2025-12-16"].round(0).to_list())
