from pathlib import Path
import sys,streamlit as st,pandas as pd
sys.path.insert(0,str(Path(__file__).resolve().parent))
from model import TECHNOLOGIES,evaluate

st.set_page_config(page_title="Memory Wall Analyzer",layout="wide")
st.title("Memory Wall & Interconnect Bottleneck Analyzer")
st.caption("Educational architecture simulation; values are illustrative.")

name=st.sidebar.selectbox("Technology",[t.name for t in TECHNOLOGIES])
tech=next(t for t in TECHNOLOGIES if t.name==name)
kb=st.sidebar.slider("Transfer size (KiB)",1,2048,64)
gops=st.sidebar.slider("Compute rate (GOPS)",50,10000,1000,step=50)
queue=st.sidebar.slider("Queue/interconnect delay (ns)",0,100,10)

r=evaluate(tech,kb*1024,5e6,gops,queue)
a,b,c,d=st.columns(4)
a.metric("Bandwidth",f"{r['bandwidth_gbps']:.0f} Gb/s")
b.metric("Memory time",f"{r['memory_time_ns']:.2f} ns")
c.metric("Bottleneck",f"{r['memory_bottleneck_percent']:.1f}%")
d.metric("Transfer energy",f"{r['transfer_energy_nj']:.2f} nJ")

st.subheader("Technology assumptions")
st.dataframe(pd.DataFrame([{
"Technology":t.name,"Bandwidth (Gb/s)":t.bandwidth_gbps,
"Latency (ns)":t.base_latency_ns,"Energy (pJ/bit)":t.energy_pj_per_bit,
"Distance (mm)":t.interconnect_distance_mm,
"Signal integrity":t.signal_integrity_factor,
"Security exposure":t.security_exposure} for t in TECHNOLOGIES]),use_container_width=True)

st.info("HBM/3D stacking primarily reduce distance and increase memory bandwidth. Silicon photonics targets very-high-bandwidth interconnect scaling. All require advanced packaging, thermal and security design.")
