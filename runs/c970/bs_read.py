import json,glob,collections,sys
R=[r for f in sorted(glob.glob(sys.argv[1])) for r in json.load(open(f,encoding="utf-8"))]; print(len(R),"pages")
G=collections.OrderedDict()
for r in R:
    for k in("error","empty","bare","words","bad","img","console","thrown"):
        for x in ([r[k]] if isinstance(r.get(k),str) else r.get(k) or []): G.setdefault((k,x[:200]),[]).append(r["page"])
for (k,x),p in sorted(G.items()): print(f"{k} x{len(p)} {x} :: {p[0][:80]}")
