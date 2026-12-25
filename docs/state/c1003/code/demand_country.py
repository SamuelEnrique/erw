"""Chain 1003, first helper, /demand?view=consumption and ?view=country: an own recount from the warehouse's tables, not from the site's code.
Usage: python docs/state/c1003/code/demand_country.py sales | swap | country | forecast | coldest
sales:   every figure of the consumption view against eia_retail_sales_monthly and eia_sector_energy_consumption_monthly
the others: see each function (run from the worktree root)
"""
import re, sys, json
import polars as pl
O = "C:/Users/Shared/Documents/erw/warehouse/output/"
P = "C:/Users/Shared/Documents/erw-c1003/runs/c1003/pages/"
num = lambda s: float(s.replace(",", "").replace("+", "").replace("%", "").strip())


def rows(table, cols):
    return pl.scan_csv(O + table + ".csv", comment_prefix="#", infer_schema_length=0).select(cols)


def months(end, n):
    y, m = map(int, end.split("-")); out = []
    for _ in range(n):
        out.append(f"{y:04d}-{m:02d}"); m -= 1
        if m == 0: y, m = y - 1, 12
    return out


def sales():
    t = (rows("eia_retail_sales_monthly", ["entity", "variable", "ts_utc", "value", "unit"]).filter(pl.col("variable") == "retail_sales").collect())
    print("units", t["unit"].unique().to_list(), "newest", t["ts_utc"].max())
    d = {(e.split(":")[2], e.split(":")[3], ts[:7]): float(v) for e, ts, v in zip(t["entity"], t["ts_utc"], t["value"])}
    print("areas", sorted({k[0] for k in d}), "sectors", sorted({k[1] for k in d}))
    cur, prev = months("2026-10", 12), months("2025-10", 12)
    def s(a, sec, w):
        v = [d.get((a, sec, m)) for m in w]
        return None if None in v else sum(v)
    def g(a, sec):
        x, y = s(a, sec, cur), s(a, sec, prev)
        return x, y, (None if x is None or y in (None, 0) else 100 * (x / y - 1))
    S = ["RES", "COM", "IND", "TRA"]
    # are ALL and its parts exclusive, and does US equal the states?
    states = sorted({k[0] for k in d if len(k[0]) == 2 and k[0] != "US"})
    print("n states", len(states))
    for sec in ["ALL"] + S:
        x, y, c = g("US", sec); st = [s(a, sec, cur) for a in states]
        print("US", sec, x, y, None if c is None else round(c, 3), "share", round(100 * x / s("US", "ALL", cur), 3), "sum of states", round(sum(v for v in st if v is not None)), "missing", [a for a, v in zip(states, st) if v is None])
    for w, n in ((cur, "cur"), (prev, "prev")):
        print(n, "sum of sectors less ALL, US", sum(s("US", q, w) for q in S) - s("US", "ALL", w))
        bad = [(a, round(sum(s(a, q, w) or 0 for q in S) - (s(a, "ALL", w) or 0))) for a in states]
        print(n, "states whose sectors do not sum to ALL (over 5 MWh)", [b for b in bad if abs(b[1]) > 5])
    for sec in ("IND", "COM"):
        r = sorted(((g(a, sec)[2], a, g(a, sec)) for a in states if (g(a, sec)[1] or 0) >= 1e6 and g(a, sec)[2] is not None), reverse=True)[:11]
        for c, a, (x, y, _) in r: print(sec, a, round(x), f"{c:+.1f}", round(x - y))
        print("  no total:", [a for a in states if g(a, sec)[2] is None])
    # the page's states table
    txt = [l.strip() for l in open(P + "demand_view_consumption.txt", encoding="utf-8")]
    i = txt.index("Sector shares and growth, by state"); j = txt.index("How to read the table", i)
    from_name = {}
    import csv
    names = dict(zip("AL AK AZ AR CA CO CT DE DC FL GA HI ID IL IN IA KS KY LA ME MD MA MI MN MS MO MT NE NV NH NJ NM NY NC ND OH OK OR PA RI SC SD TN TX UT VT VA WA WV WI WY".split(),
        "Alabama,Alaska,Arizona,Arkansas,California,Colorado,Connecticut,Delaware,District of Columbia,Florida,Georgia,Hawaii,Idaho,Illinois,Indiana,Iowa,Kansas,Kentucky,Louisiana,Maine,Maryland,Massachusetts,Michigan,Minnesota,Mississippi,Missouri,Montana,Nebraska,Nevada,New Hampshire,New Jersey,New Mexico,New York,North Carolina,North Dakota,Ohio,Oklahoma,Oregon,Pennsylvania,Rhode Island,South Carolina,South Dakota,Tennessee,Texas,Utah,Vermont,Virginia,Washington,West Virginia,Wisconsin,Wyoming".split(",")))
    from_name = {v: k for k, v in names.items()}
    body = txt[i:j]; n = bad = cells = 0; k = 0
    while k < len(body):
        a = from_name.get(body[k])
        if not a: k += 1; continue
        c = body[k + 1:k + 7]; k += 7; n += 1
        x, y, gr = g(a, "ALL")
        want = [f"{x:,.0f}", ("0.0" if abs(gr) < .05 else f"{gr:+.1f}") + "%"]
        for q in S:
            xx, yy, gg = g(a, q)
            if xx is None: want.append("no data"); continue
            sh = 100 * xx / x
            want.append((f"{sh:.1f}%" if abs(sh) >= .05 else "0.0%") + ("" if gg is None else f" ({'0.0' if abs(gg) < .05 else f'{gg:+.1f}'}%)"))
        for q, h, w in zip(["ALL", "chg"] + S, c, want):
            cells += 1
            if h != w: bad += 1; print("  differs", a, q, "page", repr(h), "mine", repr(w))
    print("states table:", n, "states", cells, "cells", bad, "differ")
    # who has gaps
    for a in states + ["US"]:
        for q in ["ALL"] + S:
            miss = [m for m in prev + cur if (a, q, m) not in d]
            if miss: print("  gap", a, q, miss)
    m = rows("eia_sector_energy_consumption_monthly", ["entity", "variable", "ts_utc", "value"]).collect()
    e = {(x.split(":")[1], ts[:7]): float(v) for x, ts, v in zip(m["entity"], m["ts_utc"], m["value"])}
    print("MER newest", m["ts_utc"].max(), sorted({k[0] for k in e}))
    A, B = months("2026-09", 12), months("2025-09", 12)
    for q in sorted({k[0] for k in e}):
        try: x, y = sum(e[q, z] for z in A), sum(e[q, z] for z in B); print(q, round(x, 2), f"{100 * (x / y - 1):+.1f}")
        except KeyError as er: print(q, "gap", er)
    # electricity bought, TBtu, against the retail sales of the same months (3,412.14 Btu a kWh)
    for q, sec in (("ESICBUS", "IND"), ("ESCCBUS", "COM")):
        print(q, "against retail sales in TBtu", round(sum(e[q, z] for z in A), 2), round(sum(d["US", sec, z] for z in A) * 3.41214e-6, 2))


def hours():
    """The six authorities' hours, read once from the billion-byte table and kept in the scratch folder."""
    import os
    p = "runs/c1003/tmp/demand_country/r.parquet"
    if not os.path.exists(p):
        rows("eia930_ba_demand_hourly", ["entity", "variable", "ts_utc", "value"]).filter(pl.col("entity").is_in(["eia930:" + x for x in "TVA CPLE CPLW DUK SC SCEG".split()])).collect().write_parquet(p)
    return pl.read_parquet(p)


def swap():
    """The ranked rows beside the state's other class and two years back; Oregon by month and by seller."""
    import polars as pl
    O="C:/Users/Shared/Documents/erw/warehouse/output/"
    t=pl.scan_csv(O+"eia_retail_sales_monthly.csv",comment_prefix="#",infer_schema_length=0).filter((pl.col("variable")=="retail_sales")&(pl.col("ts_utc")>="2023")).select("entity","ts_utc","value").collect()
    d={(e.split(":")[2],e.split(":")[3],ts[:7]):float(v) for e,ts,v in t.iter_rows()}
    def w(end,n=12):
        y,m=map(int,end.split("-"));o=[]
        for _ in range(n):
            o.append(f"{y}-{m:02d}");m-=1
            if m==0:y,m=y-1,12
        return o
    s=lambda a,q,e:sum(d[a,q,m] for m in w(e))/1e6
    for q,L in (("IND","OR NM IA MS AR SD AK WI TN AZ"),("COM","NE OH IN AZ TX WY NV GA UT SC")):
        for a in L.split():
            c,p,pp=[(s(a,"COM",e),s(a,"IND",e)) for e in ("2026-10","2025-10","2024-10")]
            i=0 if q=="COM" else 1
            print(q,a,"rank class TWh 24/25/26: %.2f %.2f %.2f"%(pp[i],p[i],c[i]),"yoy %+.1f"%(100*(c[i]/p[i]-1)),"2-yr %+.1f"%(100*(c[i]/pp[i]-1)),"| other class chg TWh %+.2f"%(c[1-i]-p[1-i]),"| C+I yoy %+.1f"%(100*(sum(c)/sum(p)-1)))
    print("OR IND 2025 -> months", [(m,round(d["OR","IND",m]/1e3),round(d["OR","COM",m]/1e3)) for m in reversed(w("2026-10",34))])
    u=pl.scan_csv(O+"eia861_utility_sales.csv",comment_prefix="#",infer_schema_length=0)
    print(u.collect_schema().names())
    print(u.select(pl.col("ts_utc").max()).collect())
    q=u.filter((pl.col("x_state")=="OR")&pl.col("ts_utc").str.slice(0,4).is_in(["2023","2024","2025"])&pl.col("variable").is_in(["industrial_sales","commercial_sales"])).collect()
    print(q.head(3))
    g=q.group_by("node","variable",pl.col("ts_utc").str.slice(0,4).alias("y")).agg(pl.col("value").cast(pl.Float64).sum()/1e3).pivot(on="y",index=["node","variable"],values="value").fill_null(0)
    pl.Config.set_tbl_rows(30); print(g.sort("2024",descending=True).head(16))


def country():
    """Years, days, cells and blanks of Tennessee and the Carolinas from the authorities' hours."""
    import polars as pl, json, statistics as st
    from datetime import datetime, timedelta, timezone
    from zoneinfo import ZoneInfo
    r=hours().filter(pl.col("variable")=="demand_mw")
    B={"TEN":(["TVA"],"America/Chicago"),"CAR":(["CPLE","CPLW","DUK","SC","SCEG"],"America/New_York")}
    D={}
    for e,ts,v in r.select("entity","ts_utc","value").iter_rows():
        if v not in (None,""): D.setdefault(e[7:],{})[ts]=float(v)
    U=timezone.utc
    for reg,(bas,tz) in B.items():
        Z=ZoneInfo(tz); f=json.load(open(f"site/data/regions/demand/{reg.lower()}.json"))
        ser={}; ks=set().union(*[D[b] for b in bas])
        for k in ks:
            if all(k in D[b] for b in bas): ser[datetime.fromisoformat(k.replace("Z","+00:00"))]=sum(D[b][k] for b in bas)
        med=st.median(ser.values()); use={}; jumps=[]
        for t,v in ser.items():
            if v<=0: continue
            near=[ser[t+timedelta(hours=h)] for h in (-2,-1,1,2) if t+timedelta(hours=h) in ser]
            if near and abs(v/st.median(near)-1)>.25 or not med/3<=v<=3*med: jumps.append((t,v)); continue
            use[t]=v
        print("==",reg,"hours",len(ser),"median",med,"screened",len(jumps),[(str(t)[:16],v) for t,v in sorted(jumps)[:12]])
        loc={t:t.astimezone(Z) for t in use}
        Y={}
        for t,v in use.items(): Y.setdefault(loc[t].year,[]).append((v,t))
        for y in range(2019,2027):
            lim=[x for x in Y[y] if y<2026 or loc[x[1]].month<=11]
            avg=sum(v for v,_ in lim)/len(lim); pk=max(lim)
            if y==2019: b=avg; bp=pk[0]
            ref=b if y<2026 else st.mean(v for v,t in Y[2019] if loc[t].month<=11)
            print(y,round(avg,1),"%+.2f"%(100*(avg/ref-1)),"peak",pk[0],str(loc[pk[1]])[:16],"%+.2f"%(100*(pk[0]/bp-1)),len(lim))
            if y==2026: print("   2026 on Jan-Nov 2025 %+.2f"%(100*(avg/st.mean(v for v,t in Y[2025] if loc[t].month<=11)-1)))
        days={}
        for t,v in use.items(): days.setdefault(loc[t].date(),[]).append(v)
        whole={}
        def mid(d): return datetime(d.year,d.month,d.day,tzinfo=Z).astimezone(U)
        for d,x in days.items():
            if len(x)==round((mid(d+timedelta(days=1))-mid(d)).total_seconds()/3600): whole[d]=sum(x)
        fd=f["daily"]; mism=0
        W=[(v,str(d)) for d,v in whole.items() if fd["days"][0]<=str(d)<=fd["days"][-1]]
        print("whole days",len(W),"of",len(fd["days"]),"max",max(W),"min",min(W))
        for i,d in enumerate(fd["days"]):
            mine=whole.get(datetime.fromisoformat(d).date()); th=fd["demand_mwh"][i]
            if (mine is None)!=(th is None) or (mine and abs(mine-th)>1):
                mism+=1
                if mism<4: print("  daily differs",d,th,mine)
            if d>="2026-12-17": print("  ",d,th,mine,fd["peak_mw"][i],fd["peak_at"][i])
        print("daily rows",len(fd["days"]),"differ",mism)
        c={}
        for y in (2019,2025):
            for v,t in Y[y]: c.setdefault((loc[t].month,loc[t].hour,y),[]).append(v)
        ch=sorted((100*(st.mean(c[m,h,2025])/st.mean(c[m,h,2019])-1),m,h,st.mean(c[m,h,2025])-st.mean(c[m,h,2019])) for m in range(1,13) for h in range(24))
        print("low",ch[0],"high",ch[-1])
        for y in (2025,2026):
            t=datetime(y,1,1,tzinfo=Z).astimezone(U); e=datetime(2026,1,1,tzinfo=Z).astimezone(U) if y<2026 else datetime(2026,12,1,tzinfo=Z).astimezone(U); m={}; n=0
            while t<e:
                if t not in ser:
                    n+=1
                    for q in bas:
                        if t.strftime("%Y-%m-%dT%H:%M:%SZ") not in D[q]: k=(q,t.astimezone(Z).strftime("%Y-%m")); m[k]=m.get(k,0)+1
                t+=timedelta(hours=1)
            print(y,"blank",n,m)


def forecast():
    """The day-ahead forecast against demand: whole record, seasons, hours, events; the TVA hour of 21 April 2020."""
    import polars as pl, json, glob, statistics as st
    from datetime import datetime, timedelta, timezone
    from zoneinfo import ZoneInfo
    O="C:/Users/Shared/Documents/erw/warehouse/output/"
    f=json.load(open("site/data/regions/forecast/ten.json")); print(f.keys()); print(json.dumps(f.get("events"))[:1500])
    r=pl.scan_csv(O+"eia930_forecast_error_hourly.csv",comment_prefix="#",infer_schema_length=0).filter(pl.col("entity").is_in(["eia930:TEN","eia930:CAR"])).select("entity","ts_utc","x_forecast_mw","x_demand_mw","x_screened").collect()
    E={"covid":("2020-03-01","2020-05-31"),"uri":("2021-02-07","2021-02-24"),"elliott":("2022-12-19","2022-12-29"),"jan25":("2025-01-17","2025-01-26"),"jun25":("2025-06-20","2025-06-28"),"jan26":("2026-01-23","2026-02-02"),"aug20":("2020-08-10","2020-08-24"),"sum23":("2023-08-01","2023-09-10"),"sep22":("2022-08-31","2022-09-09")}
    for reg,tz in (("TEN","America/Chicago"),("CAR","America/New_York")):
        Z=ZoneInfo(tz); H=[]
        for e,ts,a,b,s in r.filter(pl.col("entity")=="eia930:"+reg).iter_rows():
            t=datetime.fromisoformat(ts.replace("Z","+00:00"))
            if ts<="2026-12-24T05:00:00Z": H.append((t.astimezone(Z),float(a),float(b),s))
        X=[h for h in H if h[3]=="0"]
        def m(q):
            n=len(q); return n,round(st.mean(100*abs(a-b)/b for _,a,b,_ in q),2),round(100*sum(abs(a-b) for _,a,b,_ in q)/sum(b for *_,b,_ in q),2),round(100*sum(a-b for _,a,b,_ in q)/sum(b for *_,b,_ in q),2),round(st.mean(abs(a-b) for _,a,b,_ in q)),round(st.mean(a-b for _,a,b,_ in q))
        print(reg,m(X),"screened",len(H)-len(X),X[0][0])
        for n,ms in (("DJF",(12,1,2)),("MAM",(3,4,5)),("JJA",(6,7,8)),("SON",(9,10,11))): print("  ",n,m([h for h in X if h[0].month in ms]))
        print("  by hour",[m([h for h in X if h[0].hour==k])[1] for k in range(24)])
        for k,(a,b) in E.items():
            q=[h for h in X if a<=str(h[0].date())<=b]
            if not q: print("  ",k,"none"); continue
            pf=max(h[1] for h in q); pd=max((h[2],str(h[0])[:16]) for h in q); print("  ",k,m(q),"peak f",pf,"peak d",pd,"%+.2f"%(100*(pf/pd[0]-1)),"2nd demand",sorted((h[2] for h in q),reverse=True)[1:3])
        if reg=="TEN": print("  around spike",[(str(h[0])[:16],h[1],h[2]) for h in X if "2020-04-21 05"<=str(h[0])[:13]<="2020-04-21 14"])
    for p in sorted(glob.glob("site/data/regions/forecast/*.json")+glob.glob("site/data/regions/forecast/ba/*.json")):
        j=json.load(open(p)); ev=j.get("events"); 
        ev=ev.items() if isinstance(ev,dict) else enumerate(ev or [])
        for k,e in ev:
            pm=e.get("peak_miss_pct"); 
            if pm is not None and abs(pm)>30: print(p.split("forecast/")[-1].replace("\\","/"),k,e.get("name") or e.get("id"),pm,e.get("peak_forecast_mw"),e.get("peak_demand_mw"))


def coldest():
    """The coldest days from the stations themselves, days the region's record drops included."""
    import polars as pl, statistics as st
    from datetime import datetime
    from zoneinfo import ZoneInfo
    O="C:/Users/Shared/Documents/erw/warehouse/output/"
    r=hours().filter((pl.col("variable")=="demand_forecast_mw")&pl.col("entity").is_in(["eia930:CPLE","eia930:CPLW"])&(pl.col("ts_utc")>="2026-01-17T05")&(pl.col("ts_utc")<"2026-02-11T04"))
    print(r.group_by("entity").agg((pl.col("value").cast(pl.Float64)==0).sum().alias("zeros"),pl.len()))
    s=pl.read_csv(O+"noaa_region_stations.csv",comment_prefix="#",infer_schema_length=0); print(s.columns)
    rc=[c for c in s.columns if s.filter(pl.col(c)=="CAR").height or s.filter(pl.col(c).cast(pl.Utf8).str.contains("eia930:CAR",literal=True)).height]; sc=[c for c in s.columns if s[c].str.contains(r"\d{6}-\d{5}").any()]; print(rc,sc)
    nm="x_station_name"
    want={"TEN":("America/Chicago",["2022-12-23","2022-12-24","2024-01-16","2024-01-20","2026-01-26","2024-01-17"]),"CAR":("America/New_York",["2022-12-24","2025-01-21","2024-01-21","2026-01-27","2026-01-31","2026-02-01"])}
    for reg,(tz,days) in want.items():
        m=s.filter(pl.col(rc[0]).str.contains(reg)); W={}; N={}
        for a in m.iter_rows(named=True):
            k=a[sc[0]].replace("noaa:",""); W[k]=W.get(k,0)+float(a["value"]); N[k]=a[nm]
        Z=ZoneInfo(tz)
        for d in days:
            y=d[:4]; lo=d+"T00"; q=pl.scan_csv(O+f"noaa_region_station_hourly_{y}.csv",comment_prefix="#",infer_schema_length=0).filter(pl.col("entity").is_in(["noaa:"+k for k in W])&(pl.col("variable")=="temperature_f")&(pl.col("ts_utc")>=lo)).select("entity","ts_utc","value").collect()
            T={}
            for e,ts,v in q.iter_rows():
                if ts[:10]>d and ts[8:10]!=d[8:10] and ts[:10]>str(datetime.fromisoformat(d).date().replace())[:8]+"%02d"%(int(d[8:])+1): continue
                if str(datetime.fromisoformat(ts.replace("Z","+00:00")).astimezone(Z).date())==d: T.setdefault(e[5:],[]).append(float(v))
            g={k:st.mean(v) for k,v in T.items() if len(v)>=22}; tw=sum(W[k] for k in g)
            print(reg,d,"stations",len(g),"of",len(W),"weight held %.2f"%(tw/sum(W.values())),"mean %.1f"%(sum(W[k]*g[k] for k in g)/tw) if g else None,"short:",[(N[k][:18],len(T.get(k,[]))) for k in W if k not in g])


if __name__ == "__main__":
    globals()[sys.argv[1]]()
