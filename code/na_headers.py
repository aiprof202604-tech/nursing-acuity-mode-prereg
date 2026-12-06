"""Read ONLY the first 8 rows of every sheet (column headers); never data rows beyond. Parallel, resumable."""
import openpyxl, glob, json, os, sys, concurrent.futures as cf
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT=os.path.join(ROOT,"cache","headers.json")
done=json.load(open(OUT)) if os.path.exists(OUT) else {}
def hdr(f):
    wb=openpyxl.load_workbook(f,read_only=True); res={}
    for ws in wb.worksheets:
        rows=[list(r) for r in ws.iter_rows(min_row=1,max_row=8,values_only=True)]
        res[ws.title]={"max_row":ws.max_row,"max_col":ws.max_column,"rows":[[str(c).replace("\n","") if c is not None else "" for c in r] for r in rows]}
    return f,res
fs=[f for f in sorted(glob.glob(os.path.join(ROOT,"raw","*","*.xlsx"))+glob.glob(os.path.join(ROOT,"raw","R2x","*.xlsx"))) if f not in done]
with cf.ProcessPoolExecutor(6) as ex:
    for k,(f,r) in enumerate(ex.map(hdr,fs),1):
        done[f]=r; print(f"[{k}/{len(fs)}] {os.path.relpath(f,ROOT)}",flush=True)
        json.dump(done,open(OUT,"w"),ensure_ascii=False)
