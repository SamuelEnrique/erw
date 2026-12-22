"""Chain 970: the steps of a run's jobs with their minutes. ghsteps.py <run id>. Reads only."""
import json,os,sys,urllib.request,datetime as dt
from dotenv import load_dotenv; load_dotenv(".env")
r=urllib.request.Request(f"https://api.github.com/repos/SamuelEnrique/erw/actions/runs/{sys.argv[1]}/jobs",headers={"Authorization":"Bearer "+os.environ["GH_TOKEN"],"Accept":"application/vnd.github+json"})
t=lambda x: dt.datetime.fromisoformat(x.replace("Z","+00:00")) if x else None
for j in json.load(urllib.request.urlopen(r,timeout=60))["jobs"]:
    print(j["name"],j["status"],j["conclusion"])
    for s in j["steps"]:
        a,b=t(s.get("started_at")),t(s.get("completed_at")) or dt.datetime.now(dt.timezone.utc)
        if a and (b-a).seconds>20: print("  ",s["name"],s["status"],s["conclusion"],a.strftime("%H:%M:%S"),round((b-a).seconds/60,1),"min")
