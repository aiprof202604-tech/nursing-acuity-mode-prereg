"""Download manifest files for selected years (resumable, parallel, progress)."""
import json, os, sys, subprocess, concurrent.futures as cf
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
man=json.load(open(os.path.join(ROOT,"LEDGERS","manifest.json")))
years=sys.argv[1].split(",")
jobs=[(y,i,it) for y in years for i,it in enumerate(man[y])]
def get(j):
    y,i,it=j; d=os.path.join(ROOT,"raw",y); os.makedirs(d,exist_ok=True)
    f=os.path.join(d,f"{i:02d}_"+it["url"].rsplit("/",1)[1])
    if os.path.exists(f) and os.path.getsize(f)>0: return f
    subprocess.run(["curl","-s","-f","-m","1200","-o",f+".part",it["url"]],check=True); os.replace(f+".part",f); return f
with cf.ThreadPoolExecutor(4) as ex:
    fs={ex.submit(get,j):j for j in jobs}
    for k,f in enumerate(cf.as_completed(fs),1): print(f"[{k}/{len(jobs)}]",os.path.basename(f.result()),flush=True)
