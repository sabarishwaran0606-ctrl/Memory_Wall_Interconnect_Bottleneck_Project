from pathlib import Path
import sys, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent))
from model import TECHNOLOGIES, evaluate

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results"
OUT.mkdir(exist_ok=True)

rows=[]
for tech in TECHNOLOGIES:
    for size in [4*1024,16*1024,64*1024,256*1024,1024*1024]:
        for rate in [100,300,1000,3000,10000]:
            r=evaluate(tech,size,5e6,rate,10)
            r["transfer_kb"]=size/1024
            r["compute_rate_gops"]=rate
            rows.append(r)

df=pd.DataFrame(rows)
df.to_csv(OUT/"technology_comparison.csv",index=False)

summary=pd.DataFrame([evaluate(t) for t in TECHNOLOGIES])
summary.to_csv(OUT/"summary.csv",index=False)
print(summary.round(2).to_string(index=False))
