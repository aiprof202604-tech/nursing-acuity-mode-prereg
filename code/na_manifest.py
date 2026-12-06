"""Manifest of Bed Function Report open-data files (all years) from MHLW pages. Reads HTML only."""
import re, html, json, urllib.request, sys
BASE="https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/"
PAGES={"H28":"open_data.html","H29":"open_data_00002.html","H30":"open_data_00005.html","R1":"open_data_00006.html",
"R2":"open_data_00007.html","R3":"open_data_00008.html","R4":"open_data_00011.html","R5":"open_data_00016.html","R6":"open_data_00018.html","R7":"open_data_00020.html"}
out={}
for y,p in PAGES.items():
    t=html.unescape(urllib.request.urlopen(urllib.request.Request(BASE+p,headers={"User-Agent":"na-manifest/1.0"}),timeout=120).read().decode("utf-8"))
    items=[]; sec=""
    for m in re.finditer(r'<h[2-5][^>]*>(.*?)</h[2-5]>|href="([^"]+\.(?:xlsx|xls|zip|csv))"[^>]*>(.*?)</a>',t,re.S):
        if m.group(1): sec=re.sub(r'<[^>]+>|\s+',' ',m.group(1)).strip()
        else: items.append({"section":sec,"label":re.sub(r'<[^>]+>|\s+',' ',m.group(3)).strip(),"url":"https://www.mhlw.go.jp"+m.group(2)})
    out[y]=items
json.dump(out,open(sys.argv[1],"w"),ensure_ascii=False,indent=1)
for y,v in out.items(): print(y,len(v),sorted(set(i["section"][:30] for i in v)))
