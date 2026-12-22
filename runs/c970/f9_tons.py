"""Chain 970: how many tons of CO2 the misfiled gas adds in EIA's California figures, by calendar year. EIA's own factor, 0.4051 tCO2 per MWh of gas. No request."""
import pandas as pd, sys
sys.path.insert(0,"runs/c970"); sys.path.insert(0,"warehouse/connectors")
J=pd.read_pickle("runs/c970/f9.pkl").apply(pd.to_numeric,errors="coerce"); d=(J.e_gas-J.natural_gas_mw).dropna()
a,b=pd.Timestamp("2023-12-12T00:00Z"),pd.Timestamp("2025-12-16T08:00Z")
for n,(s,e) in {"2023 from 12 Dec":(a,"2024-01-01"),"2024":("2024-01-01","2025-01-01"),"2025 to the break":("2025-01-01",b)}.items():
    x=d[(d.index>=pd.Timestamp(s,tz=None if hasattr(s,'tzinfo') else "UTC"))&(d.index<pd.Timestamp(e,tz=None if hasattr(e,'tzinfo') else "UTC"))]; g=J.natural_gas_mw.reindex(x.index)
    print(n,"hours",len(x),"| extra gas",round(x.sum()/1e6,2),"TWh |",round(x.sum()*0.4051/1e6,2),"Mt CO2 | CAISO's gas",round(g.sum()/1e6,2),"TWh,",round(g.sum()*0.4051/1e6,2),"Mt | share over",round(100*x.sum()/g.sum(),1),"%")
