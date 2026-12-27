from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"results"
df=pd.read_csv(OUT/"technology_comparison.csv")
s=pd.read_csv(OUT/"summary.csv")

plt.figure(figsize=(9,5))
for name,g in df.groupby("technology"):
    g=g.groupby("compute_rate_gops",as_index=False)["memory_bottleneck_percent"].mean()
    plt.plot(g["compute_rate_gops"],g["memory_bottleneck_percent"],marker="o",label=name)
plt.xscale("log"); plt.xlabel("Compute rate (GOPS)")
plt.ylabel("Memory time as % of total time")
plt.title("Memory Wall: Bottleneck vs Compute Capability")
plt.grid(True,alpha=.3); plt.legend(); plt.tight_layout()
plt.savefig(OUT/"latency_vs_intensity.png",dpi=180); plt.close()

for column,title,ylabel,file in [
    ("bandwidth_gbps","Illustrative Bandwidth","Bandwidth (Gb/s)","bandwidth_comparison.png"),
    ("transfer_energy_nj","Illustrative Data-Movement Energy","Energy for 64 KiB transfer (nJ)","energy_comparison.png"),
    ("memory_bottleneck_percent","Memory Bottleneck at Default Workload","Bottleneck (%)","bottleneck_score.png")]:
    plt.figure(figsize=(9,5))
    plt.bar(s["technology"],s[column])
    plt.ylabel(ylabel); plt.title(title)
    plt.xticks(rotation=18,ha="right"); plt.grid(axis="y",alpha=.3)
    plt.tight_layout(); plt.savefig(OUT/file,dpi=180); plt.close()
print("Charts generated.")
